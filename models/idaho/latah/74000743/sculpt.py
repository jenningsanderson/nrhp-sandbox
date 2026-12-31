#!/usr/bin/env python3
"""McConnell, W. J., House (74000743), 110 S. Adams St., Moscow, Idaho.
Evidence read/viewed: NPS/Idaho SHPO nomination Section 7 text + nomination photos (cache-tranche2-19). 1886 Eastlake two-story clapboard, tall narrow series of two-story bays topped with sharp gables, tall windows/doors, profuse band-sawn decoration in gables/front porch/window surrounds, elaborate curled brackets supporting wide eaves, entry roofs and bay midpoint ledges, corner lot, front porch with arched openings (photo looking NE). Now historical museum.
MATCH: Nearest candidate 268m2 rectangle N of point; rejected 1912 Center (926m2, named former high school S) and 156m2 house E as neighbours. Candidate 5c4aa8c5-076a-425f-93e2-80b3eb1aa444 v2 score 22.9 dist 17.1m area 268.0m2 (Overture 2026-12-16.0, idaho-matches.json).
Anchor = footprint ring vertex-mean [-116.996797, 46.733256], never NRHP point. Frame u at 0deg.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="74000743"; NAME="McConnell, W. J., House"; GERS="5c4aa8c5-076a-425f-93e2-80b3eb1aa444"
ANG=0; EAVE=6.5; TOTAL=10.3
WALL=[0.9, 0.88, 0.82, 1]; ROOF=[0.3, 0.28, 0.27, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="clapboard"
ANCHOR=(-116.996797,46.733256)
FOOTPRINTS=[{'gersId': '5c4aa8c5-076a-425f-93e2-80b3eb1aa444', 'version': 2, 'outline': [[-116.996892, 46.733172], [-116.996704, 46.733171], [-116.996702, 46.73334], [-116.99689, 46.733341], [-116.996892, 46.733172]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000500000038691a14cd3f5dc0e52b8194d85d4740b6f292ffc93f5dc014b01d8cd85d4740e6762ff7c93f5dc0a06cca15de5d474067edb60bcd3f5dc071e82d1ede5d474038691a14cd3f5dc0e52b8194d85d4740",-116.996797,46.733256)
T,_th=uv_transform(ANG)


def op(s,face,c,fix,w,h0,h1,kind="rect"):
    # seated proud opening: trim surround + dark glazing box (no fan/X muntins)
    sgn=-1 if face in "SW" else 1
    def seg(half,d0,d1,hh0,hh1,mat):
        b0,b1=fix+sgn*d0,fix+sgn*d1
        if face in "SN": s.box(c-half,c+half,min(b0,b1),max(b0,b1),hh0,hh1,mat=mat)
        else: s.box(min(b0,b1),max(b0,b1),c-half,c+half,hh0,hh1,mat=mat)
    seg(w/2+0.09,-0.03,0.07,h0-0.07,h1+0.07,"trim")
    if kind=="arch":
        seg(w/2,-0.02,0.13,h0,h1-w*0.28,"accent")
        seg(w*0.36,-0.02,0.13,h1-w*0.28,h1-w*0.10,"accent")
        seg(w*0.20,-0.02,0.13,h1-w*0.10,h1,"accent")
    elif kind=="gothic":
        seg(w/2,-0.02,0.13,h0,h1-w*0.42,"accent")
        seg(w*0.34,-0.02,0.13,h1-w*0.42,h1-w*0.18,"accent")
        seg(w*0.16,-0.02,0.13,h1-w*0.18,h1,"accent")
        seg(0.035,-0.02,0.16,h0,h1-w*0.3,"trim")
    elif kind=="door":
        seg(w/2,-0.02,0.13,h0,h1,"accent")
        seg(w/2,-0.02,0.16,h1-0.55,h1-0.48,"trim")
    else:
        seg(w/2,-0.02,0.13,h0,h1,"accent")
        seg(w/2,-0.02,0.16,(h0+h1)/2-0.035,(h0+h1)/2+0.035,"trim")
        if w>1.25: seg(0.035,-0.02,0.16,h0,h1,"trim")
def dorm(s,u,v,face,base,w=1.9,h=1.9,depth=1.8):
    if face in "SN":
        v1=v+depth if face=="S" else v-depth
        s.walls(u-w/2,u+w/2,min(v,v1),max(v,v1),base,base+h,sides="EW"+face)
        s.roof_gable(u-w/2,u+w/2,min(v,v1),max(v,v1),base+h,base+h+w*0.55,axis="v",over=0.14)
        op(s,face,u,v,w*0.58,base+0.3,base+h-0.2)
    else:
        u1=u+depth if face=="W" else u-depth
        s.walls(min(u,u1),max(u,u1),v-w/2,v+w/2,base,base+h,sides="NS"+face)
        s.roof_gable(min(u,u1),max(u,u1),v-w/2,v+w/2,base+h,base+h+w*0.55,axis="u",over=0.14)
        op(s,face,v,u,w*0.58,base+0.3,base+h-0.2)

def build():
    s=UVSculptor(PTS,T,_th); s.B.c=s.T(0,0)
    # identity remains unsure-match (judge); form per nomination, footprint kept.
    # main block inset, series of two-story bays with sharp gables proud
    s.walls(-5.8,6.4,-7.2,8.6,0,6.5)
    s.roof_gable(-5.8,6.4,-7.2,8.6,6.5,9.6,axis="v",over=0.5)
    for v0,v1 in ((-6.2,-2.8),(1.8,5.2)):
        s.walls(-7.6,-5.4,v0,v1,0,6.5)
        s.roof_gable(-7.6,-5.4,v0,v1,6.5,9.9,axis="u",over=0.4)
        vc=(v0+v1)/2
        op(s,'W',vc,-7.6,1.15,1.1,3.4); op(s,'W',vc,-7.6,1.15,4.1,6.2)
        op(s,'S',-6.5,v0,0.8,1.1,3.4); op(s,'N',-6.5,v1,0.8,4.1,6.2)
        s.band(-7.6,-5.4,v0,v1,3.55,3.85,mat="trim",off=0.12)
        s.brackets(((-7.7,v0),(-7.7,v1)),6.45,n=4)
        s.box(-7.78,-7.6,vc-0.1,vc+0.1,7.1,8.7,mat="trim")
        s.box(-7.78,-7.6,vc-0.42,vc+0.42,7.75,7.98,mat="trim")
    s.walls(-0.2,3.2,-9.2,-6.8,0,6.5)
    s.roof_gable(-0.2,3.2,-9.2,-6.8,6.5,9.9,axis="v",over=0.4)
    op(s,'S',1.5,-9.2,1.15,1.1,3.4); op(s,'S',1.5,-9.2,1.15,4.1,6.2)
    op(s,'W',-8.0,-0.2,0.8,1.1,3.4); op(s,'E',-8.0,3.2,0.8,4.1,6.2)
    s.band(-0.2,3.2,-9.2,-6.8,3.55,3.85,mat="trim",off=0.12)
    s.box(1.4,1.6,-9.38,-9.2,7.1,8.7,mat="trim")
    s.box(1.08,1.92,-9.38,-9.2,7.75,7.98,mat="trim")
    # wraparound SW porch, arched frieze drops between columns
    s.box(-7.9,-5.2,-9.7,-2.6,0,0.5,mat="trim")
    s.box(-5.2,-0.2,-9.7,-7.0,0,0.5,mat="trim")
    for u,v in ((-7.6,-9.4),(-7.6,-6.0),(-7.6,-3.0),(-5.0,-9.4),(-2.6,-9.4),(-0.5,-9.4)):
        s.column(u,v,0.5,3.3,r=0.13)
    s.roof_hip(-8.0,-5.1,-9.8,-2.5,3.3,4.45,1.2,over=0.12)
    s.roof_hip(-5.3,0.0,-9.8,-6.9,3.3,4.45,1.1,over=0.12)
    s.box(-7.95,-7.55,-9.7,-2.6,2.9,3.32,mat="trim")
    s.box(-7.9,-0.2,-9.75,-9.35,2.9,3.32,mat="trim")
    for v in (-7.7,-4.5): s.box(-7.95,-7.55,v-0.28,v+0.28,2.45,2.92,mat="trim")
    for u in (-3.8,-1.55): s.box(u-0.28,u+0.28,-9.75,-9.35,2.45,2.92,mat="trim")
    op(s,'W',-0.6,-5.8,1.15,0.5,3.25,'door'); op(s,'W',-0.6,-5.8,1.0,4.2,6.2)
    op(s,'W',7.0,-5.8,1.0,1.2,3.4); op(s,'W',7.0,-5.8,1.0,4.2,6.2)
    op(s,'S',-3.6,-7.2,1.0,1.2,3.4); op(s,'S',5.0,-7.2,1.0,4.2,6.2)
    for v in (-3.0,3.0):
        op(s,'E',v,6.4,1.0,1.2,3.4); op(s,'E',v,6.4,1.0,4.2,6.2)
    for u in (-3.5,2.5):
        op(s,'N',u,8.6,1.0,1.2,3.4); op(s,'N',u,8.6,1.0,4.2,6.2)
    s.band(-5.8,6.4,-7.2,8.6,0,0.55,mat="trim",off=0.08)
    s.band(-5.8,6.4,-7.2,8.6,6.18,6.52,mat="trim",off=0.12)
    s.brackets(((-5.9,-7.2),(-5.9,8.6)),6.45,n=12)
    s.chimney(4.5,5.5,8.2,10.3,w=0.8,mat="roof")
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.5m/total 9.8m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF / Idaho SHPO form")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
