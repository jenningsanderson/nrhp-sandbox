#!/usr/bin/env python3
"""Lawrence, Russell, Farmstead (11000862), 5471 ID 8, Deary, Idaho.
Evidence read/viewed: NPS/Idaho SHPO nomination Section 7 text + nomination photos (cache-tranche2-19). Farmstead of five contributing buildings: Barn #1 c.1900 24x40ft tall narrow Norwegian barn, steep front-gabled metal roof, red board-and-batten, raised boulder foundation, sliding door, large double hay door in gable, louvered front-gabled cupola, no side windows; Barn #2 gambrel 32x40, Barn #3 monitor-roof dairy 30x34 attached to Barn #1, hog house 10x40, poultry house. Photos 1-14 (SHPO form).
MATCH: NRHP point ~230m N of farmstead cluster. Chosen footprint 94m2/11.2x8.3m matches Barn #1 documented 12.2x7.3m/89m2 by dimension; other candidates are the remaining barns/hog/poultry houses and merged rows, not modelled. One-of-several: Barn #1 only. Candidate 748c11fb-67d7-4262-9287-cdf859779fa9 v4 score 0.0 dist 260.1m area 93.5m2 (Overture 2026-12-16.0, idaho-matches.json).
Anchor = footprint ring vertex-mean [-116.491005675, 46.799307075], never NRHP point. Frame u at 0deg.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="11000862"; NAME="Lawrence, Russell, Farmstead"; GERS="748c11fb-67d7-4262-9287-cdf859779fa9"
ANG=0; EAVE=4.3; TOTAL=8.9
WALL=[0.55, 0.16, 0.12, 1]; ROOF=[0.58, 0.6, 0.62, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="clapboard"
ANCHOR=(-116.491005675,46.799307075)
FOOTPRINTS=[{'gersId': '748c11fb-67d7-4262-9287-cdf859779fa9', 'version': 4, 'outline': [[-116.4910805, 46.7993437], [-116.4910783, 46.7992685], [-116.4909309, 46.7992704], [-116.490933, 46.7993457], [-116.4910805, 46.7993437]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000500000003cde7dc6d1f5dc0bfe1f4e4506647409e91add36d1f5dc08a1c226e4e664740220670696b1f5dc09654127e4e664740bde13e726b1f5dc060d9bbf55066474003cde7dc6d1f5dc0bfe1f4e450664740",-116.491005675,46.799307075)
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
    s.B.c=s.T(0,0)
    s.walls(-3.65,3.65,-6.1,6.1,0.55,4.85)
    s.roof_gable(-3.65,3.65,-6.1,6.1,4.85,8.9,axis="v",over=0.4)
    wf(s,'S',0,-6.1,2.7,0.65,3.55)
    wf(s,'S',0,-6.1,2.3,5.15,7.35)
    wf(s,'N',0,6.1,2.3,0.65,3.3)
    wf(s,'N',0,6.1,1.1,6.2,7.3)
    s.box(-0.75,0.75,-0.75,0.75,8.65,9.75,mat="wall")
    s.roof_gable(-0.75,0.75,-0.75,0.75,9.75,10.55,axis="v",over=0.18)
    for v in (-0.77,0.77): wf(s,'S' if v<0 else 'N',0,v,0.95,8.95,9.55)
    s.band(-3.65,3.65,-6.1,6.1,0,0.6,mat="trim",off=0.10)
    s.band(-3.65,3.65,-6.1,6.1,4.6,4.9,mat="trim",off=0.09)
    for u in (-3.68,3.68):
        s.box(u-0.09,u+0.09,-6.2,-5.95,0.55,4.85,mat="trim")
        s.box(u-0.09,u+0.09,5.95,6.2,0.55,4.85,mat="trim")
    s.box(-1.45,1.45,-6.28,-6.08,3.55,3.8,mat="trim")
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.3m/total 8.9m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF / Idaho SHPO form")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=3,texture_from_stage=3,wall_color_from_stage=3,wall_color=WALL))
if __name__=="__main__":
    main()
