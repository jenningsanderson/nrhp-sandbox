#!/usr/bin/env python3
"""Atoka Armory (88001372), Ohio and C Sts., Atoka.
Evidence: Section 7 read; Photos PDF viewed (front NW, side). 1936 WPA Atoka Armory single-storey rectangular 198x120ft rusticated/coursed native sandstone auburn+buff, 18in walls, high-ceiling central portion arched roof, flat either side, parapets all sections, pilasters at doorways, vertical friezes above casement windows, garage entrances through segmental arches, art-deco roof extensions/vertical lines.
MATCH: nearest score 28.4 dist 11.6m area 1796m2 margin 13.1; bbox 49x66m diagonal vs documented 60.4x36.6m, nearest <=25m assumptive, identity_held. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 74deg, u -30.0..30.0m, v -18.0..18.0m (F=+v face, Bk=-v, Lf=-u, Rt=+u).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="88001372"; NAME='Atoka Armory'; GERS="3636b111-f50e-4496-9e8c-a17c4f9104a6"
ANG=74; EAVE=6.8; TOTAL=9.2
U0=-30.0; U1=30.0; V0=-18.0; V1=18.0
WALL=[0.56, 0.42, 0.31, 1]; ROOF=[0.4, 0.38, 0.36, 1]; ACCENT=[0.15, 0.19, 0.24, 1]; TEXTURE="stone"
ANCHOR=(-96.12275880,34.38805235)
FOOTPRINTS=[{'gersId': '3636b111-f50e-4496-9e8c-a17c4f9104a6', 'version': 4, 'outline': [[-96.1226212, 34.3883942], [-96.1228807, 34.3884581], [-96.1230717, 34.3879296], [-96.1227999, 34.3878627], [-96.1227932, 34.387881], [-96.1227228, 34.3878636], [-96.1227139, 34.387888], [-96.1228494, 34.3879213], [-96.1228097, 34.3880311], [-96.1226176, 34.3879838], [-96.122543, 34.3881902], [-96.1226825, 34.3882246], [-96.1226212, 34.3883942]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d000000f6f29606d90758c0617ab1e6b6314140d0f30247dd0758c0e3aeb9feb83141400aa41f68e00758c03f9358ada7314140ef9c1cf4db0758c04ceb257ca5314140f58a02d8db0758c0b1dea815a63141404f1ebbb0da0758c088a7b283a5314140efd0668bda0758c063416150a631414054d5bac3dc0758c0fe75b867a73141406c48371ddc0758c05b2aca00ab3141407f7a7df7d80758c05c300274a9314140a35698bed70758c058d06a37b0314140a852b307da0758c05840fc57b1314140f6f29606d90758c0617ab1e6b6314140",-96.12275880,34.38805235)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.box(U0,U1,V0,V1,EAVE,EAVE+0.25,mat='roof')  # flat roof
    s.roof_gable(-30.0,30.0,-9.0,9.0,6.8,9.2,axis='u',over=0.2)  # arched central roof (gable approx)
    # Stage 2: openings/features
    # Stage 5 fix: casement rows + vertical friezes, entries, art-deco roof extensions
    for seg in (F,Bk):
        for i in range(9):
            t=(i+0.5)/9
            if seg is Bk and i in (1,3,6,8): continue  # garage arches already there
            s.win(seg,t,1.5,2.0,5.7)  # tall casements
            s.win(seg,t,1.1,5.85,6.75,mat='trim')  # vertical frieze above
    for seg in (Lf,Rt):
        for t in (0.2,0.4,0.6,0.8):
            s.win(seg,t,1.5,2.0,5.7); s.win(seg,t,1.1,5.85,6.75,mat='trim')
    s.win(F,0.5,1.9,0.15,4.3,'door'); s.win(Bk,0.5,1.9,0.15,4.3,'door')
    for t in (0.3,0.7): s.win(F,t,4.4,0.2,4.2,'arch')  # garage arches N
    for u in (-29.2,29.2): s.box(u-0.8,u+0.8,-4.5,4.5,6.8,8.6,mat='wall')  # deco roof extensions
    s.band(U0,U1,V0,V1,6.55,6.85,mat='trim',off=0.1)
    # Stage 3: materials/refinement
    for t in (0.18,0.42,0.68,0.90): s.win(Bk,t,4.4,0.2,4.2,'arch')  # garage segmental arches
    for u in range(-28,30,8): s.box(u-0.4,u+0.4,V0-0.3,V0,0,7.4,mat='wall'); s.box(u-0.4,u+0.4,V1,V1+0.3,0,7.4,mat='wall')  # pilasters
    s.band(U0,U1,V0,V1,6.8,7.5,mat='wall',off=0.11)  # parapets
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.8m/total 9.2m from nomination form + photo proportion.",photo_credit="NRHP nomination Text/Photos PDF (cache-ok4-3)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
