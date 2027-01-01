#!/usr/bin/env python3
"""Ralls, Joe, House (80003254), 303 S. Pennsylvania St., Atoka.
Evidence: Section 7 read; Photos PDF viewed (front facing west, tower detail). Joe Ralls House single-storey midwestern Victorian cottage approx 30x35ft, native stone foundation, pine/asbestos shingle siding, multi-gables with fish-scale shingles, front porch carpenter-gothic trim, two-storey Queen Anne tower with pyramidal roof, stained-glass upper lights first-storey and tower windows, concrete porch east front, screened back porch SW.
MATCH: nearest score 12.2 dist 27.8m area 143m2 9.9x14.4m vs documented 9.1x10.7m+porch/tower; size convergence, identity_held (fails 25m rule, flagged). West 63m2 candidate rejected too small. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at -16deg, u -5.0..5.0m, v -7.2..7.2m (F=+v face, Bk=-v, Lf=-u, Rt=+u).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="80003254"; NAME='Ralls, Joe, House'; GERS="0a650cc7-fea1-4a39-ab5d-6781be75a6ad"
ANG=-16; EAVE=4.2; TOTAL=7.4
U0=-5.0; U1=5.0; V0=-7.2; V1=7.2
WALL=[0.88, 0.84, 0.76, 1]; ROOF=[0.4, 0.36, 0.32, 1]; ACCENT=[0.15, 0.19, 0.24, 1]; TEXTURE="clapboard"
ANCHOR=(-96.12566665,34.38324305)
FOOTPRINTS=[{'gersId': '0a650cc7-fea1-4a39-ab5d-6781be75a6ad', 'version': 4, 'outline': [[-96.1257273, 34.3833039], [-96.1257572, 34.383218], [-96.125606, 34.3831822], [-96.1255761, 34.3832681], [-96.1257273, 34.3833039]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000b86d84ea0b0858c0f276291a10314140234fed670c0858c0889e94490d3141409c8bbfed090858c065b4441d0c31414031aa5670090858c0cf8cd9ed0e314140b86d84ea0b0858c0f276291a10314140",-96.12566665,34.38324305)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis='u',over=0.35)
    s.cyl(3.6,5.6,2.1,0,7.0,mat='wall'); s.cone(3.6,5.6,2.5,7.0,9.6)  # Queen Anne tower NE + pyramid roof
    s.roof_shed_v(U0,U1,7.2,9.8,3.9,3.1,over=0.3)
    # Stage 2: openings/features
    # Stage 5 fix: cottage windows + stained upper lights, tower windows, gable trim, open porch
    for seg in (F,Bk):
        for t in (0.2,0.5,0.8):
            s.win(seg,t,1.05,1.0,2.85); s.win(seg,t,1.05,2.92,3.45,'arch')  # stained upper light
    for seg in (Lf,Rt):
        for t in (0.22,0.5,0.78):
            s.win(seg,t,1.05,1.0,2.85); s.win(seg,t,1.05,2.92,3.45,'arch')
    s.win(F,0.5,1.35,0.15,2.9,'door')
    s.win(((5.7,3.6),(5.7,7.6)),0.5,0.9,4.7,6.5,'arch')  # tower upper stained window
    s.win(((1.5,7.7),(5.7,7.7)),0.5,0.9,4.7,6.5,'arch')
    for u in (-3.4,0,3.4): s.box(u-0.85,u+0.85,V1,V1+0.16,4.25,5.5,mat='trim')  # fish-scale gable panels
    s.brackets(((U0,9.55),(U1,9.55)),2.85,n=9)  # carpenter-gothic porch trim
    # Stage 3: materials/refinement
    s.dormer(-2.5,V1-1.6,'N',4.4,w=1.5,h=1.6); s.dormer(0,V0+1.6,'S',4.4,w=1.5,h=1.6)  # fish-scale gable dormers
    for u in (-4.6,-2.3,0,2.3,4.6): s.column(u,9.45,0,3.1,0.09)  # porch posts, carpenter trim approx
    s.rail(((U0,9.55),(U1,9.55)),0.35,1.15,n=11)
    s.band(U0,U1,V0,V1,0,0.55,mat='trim',off=0.07)  # stone foundation
    s.win(F,0.86,1.0,4.6,6.4,'arch')  # tower stained window
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.2m/total 7.4m from nomination form + photo proportion.",photo_credit="NRHP nomination Text/Photos PDF (cache-ok4-3)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
