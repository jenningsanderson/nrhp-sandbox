#!/usr/bin/env python3
"""Kendrick Fraternal Temple (13000108), 614 E. Main, Kendrick, Idaho.
Evidence read/viewed: NPS/Idaho SHPO nomination Section 7 text + nomination photos (cache-tranche2-19). 1905 two-part commercial block, ~100ft long facing south on E Main, yellow brick veneer red brick accents, storefront ground level angled recessed double-door entry cast-iron pilasters/lintel, clerestory, red sign band, second level single one-over-one windows under starburst transoms segmental lintels quoining, Fraternal Temple 1905 panel, checkerboard course, corbelled parapet dentils diamond panel, east wall four bays pilasters half-circle lower windows fire escape, rear third three-story plainer red brick. Photos 1-6 (SHPO form).
MATCH: NRHP point ~280m N of Main St row; ref candidates are south-row/merged blocks. Chosen GERS is the north-side Main St merged block from the same authoritative matches file (downtown district candidate list), depth ~30m matching documented 100ft; temple modelled as 12m-wide eastern segment by address/point longitude, position approximate. Rejected south-row candidates as wrong side of Main. Candidate bc2cd485-44ee-40ba-815b-5629e50b9959 v4 score 120.0 dist 0.0m area 1100.5m2 (Overture 2026-12-16.0, idaho-matches.json).
Anchor = footprint ring vertex-mean [-116.65104978, 46.613557279999995], never NRHP point. Frame u at 0deg.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="13000108"; NAME="Kendrick Fraternal Temple"; GERS="bc2cd485-44ee-40ba-815b-5629e50b9959"
ANG=0; EAVE=8.3; TOTAL=10.9
WALL=[0.78, 0.62, 0.36, 1]; ROOF=[0.52, 0.2, 0.14, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="brick"
ANCHOR=(-116.65104978,46.613557279999995)
FOOTPRINTS=[{'gersId': 'bc2cd485-44ee-40ba-815b-5629e50b9959', 'version': 4, 'outline': [[-116.6508354, 46.6135423], [-116.6508389, 46.6137652], [-116.651342, 46.6137615], [-116.6513377, 46.613487], [-116.6511216, 46.6134886], [-116.6511218, 46.6135033], [-116.6509973, 46.6135042], [-116.6509971, 46.6134895], [-116.6509526, 46.6134898], [-116.6509534, 46.6135414], [-116.6508354, 46.6135423]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000b00000010858549a7295dc0379bd88d884e4740bc9d3358a7295dc022b6aadb8f4e4740b8205b96af295dc09f05a1bc8f4e4740b8095284af295dc0b5c2f4bd864e4740076eeef9ab295dc002bc60cb864e47409c2dc5faab295dc079beb046874e4740325294f0a9295dc0b57a3d4e874e47409d92bdefa9295dc03e78edd2864e4740c10f1835a9295dc0fdb671d5864e4740150e7338a9295dc0fcde4b86884e474010858549a7295dc0379bd88d884e4740",-116.65104978,46.613557279999995)
T,_th=uv_transform(ANG)

def wf(s,face,c,fix,w,h0,h1,kind="rect"):
    # plain sash/door centred at c on an axis face; fix = face plane coord
    if face in "SN": seg=((c-w/2,fix),(c+w/2,fix))
    else: seg=((fix,c-w/2),(fix,c+w/2))
    s.win(seg,0.5,w,h0,h1,kind)
def gambrel(s,u0,u1,v0,v1,eave,mid,ridge,axis="u",mat="roof",gmat="wall"):
    # true smooth two-slope profile, single quads per slope, closed gable ends
    if axis=="u":
        vm=(v0+v1)/2; inset=(v1-v0)*0.22
        prof=[(v0-0.25,eave),(v0+inset,mid),(vm,ridge),(v1-inset,mid),(v1+0.25,eave)]
        for i in range(4):
            (va,ha),(vb,hb)=prof[i],prof[i+1]
            s.B.roof_quad(mat,(s.T(u0-0.25,va),ha),(s.T(u1+0.25,va),ha),(s.T(u1+0.25,vb),hb),(s.T(u0-0.25,vb),hb))
        for u in (u0,u1):
            pts=[(v0,eave),(v0+inset,mid),(vm,ridge),(v1-inset,mid),(v1,eave)]
            for i in range(1,4):
                s.B.g.triangle(gmat,P(s.T(u,pts[0][0]),pts[0][1]),P(s.T(u,pts[i][0]),pts[i][1]),P(s.T(u,pts[i+1][0]),pts[i+1][1]))
    else:
        um=(u0+u1)/2; inset=(u1-u0)*0.22
        prof=[(u0-0.25,eave),(u0+inset,mid),(um,ridge),(u1-inset,mid),(u1+0.25,eave)]
        for i in range(4):
            (ua,ha),(ub,hb)=prof[i],prof[i+1]
            s.B.roof_quad(mat,(s.T(ua,v1+0.25),ha),(s.T(ua,v0-0.25),ha),(s.T(ub,v0-0.25),hb),(s.T(ub,v1+0.25),hb))
        for v in (v0,v1):
            pts=[(u0,eave),(u0+inset,mid),(um,ridge),(u1-inset,mid),(u1,eave)]
            for i in range(1,4):
                s.B.g.triangle(gmat,P(s.T(pts[0][0],v),pts[0][1]),P(s.T(pts[i][0],v),pts[i][1]),P(s.T(pts[i+1][0],v),pts[i+1][1]))
def parapet(s,u0,u1,v0,v1,h0,h1,mat="wall"):
    s.band(u0,u1,v0,v1,h0,h1,mat=mat,off=0.10)
    s.box(u0-0.12,u1+0.12,v0-0.12,v1+0.12,h1-0.12,h1,mat="trim")

def build():
    s=UVSculptor(PTS,T,_th)
    s.B.c=s.T(8,6)
    s.walls(2.0,14.0,-7.8,10.0,0,8.3)
    s.box(1.85,14.15,-7.95,10.15,8.3,8.6,mat="roof")
    s.walls(2.0,14.0,10.0,20.0,0,10.4)
    s.box(1.85,14.15,9.85,20.15,10.4,10.7,mat="roof")
    wf(s,'S',8.0,-7.8,2.0,0.2,3.3,'door')
    for u in (4.2,11.8): wf(s,'S',u,-7.8,3.1,0.7,3.5)
    for u in (4.6,11.4): wf(s,'S',u,-7.8,1.15,5.15,7.35)
    for v in (-3.5,1.5,6.5):
        wf(s,'E',v,14.0,1.65,1.7,3.15,'arch')
        wf(s,'E',v,14.0,1.1,5.15,7.35)
    for v in (13.0,17.0):
        wf(s,'E',v,14.0,1.05,1.3,3.0)
        wf(s,'E',v,14.0,1.05,4.6,6.6)
        wf(s,'E',v,14.0,1.05,7.9,9.8)
    for u in (4.5,8.0,11.5):
        wf(s,'N',u,20.0,1.05,4.6,6.6); wf(s,'N',u,20.0,1.05,7.9,9.8)
    wf(s,'N',4.2,20.0,1.1,0.2,2.7,'door')
    for v in (-2.0,4.0): wf(s,'W',v,2.0,1.05,5.15,7.35)
    parapet(s,2.0,14.0,-7.8,10.0,8.3,9.15)
    parapet(s,2.0,14.0,10.0,20.0,10.4,11.05)
    s.band(2.0,14.0,-7.8,10.0,3.85,4.45,mat="roof",off=0.10)
    s.band(2.0,14.0,-7.8,10.0,7.55,7.85,mat="roof",off=0.09)
    s.box(6.7,9.3,-7.95,-7.72,5.6,6.9,mat="roof")
    for u in (2.25,13.75): s.box(u-0.32,u+0.32,-8.05,-7.65,0,8.3,mat="wall")
    # fire escape hint, east side
    s.box(14.05,15.0,-6.5,2.0,4.55,4.72,mat="roof")
    s.rail(((15.0,-6.5),(15.0,2.0)),4.72,5.55,n=11)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.3m/total 10.9m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF / Idaho SHPO form")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=3,texture_from_stage=3,wall_color_from_stage=3,wall_color=WALL))
if __name__=="__main__":
    main()
