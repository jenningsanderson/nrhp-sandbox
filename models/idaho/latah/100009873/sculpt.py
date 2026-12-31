#!/usr/bin/env python3
"""Deary Garage (100009873), 307 Main Street, Deary, Idaho.
Evidence read/viewed: NPS/Idaho SHPO nomination Section 7 text + nomination photos (cache-tranche2-19). 1926 one-story 7,500sqft commercial vernacular brick garage/gas station/Ford dealership, rectangular with slightly curved/angled SE entry facade at Main/2nd, flat roof low parapet metal coping, combed brick veneer, diamond brick panels above east storefronts and entry, dogtooth corner brickwork, overhead garage doors west/east elevations, large storefront windows south/east, paired sash on south. Photos 1-6: red brick, white-trim storefronts, rear west elevation plainer with sign.
MATCH: Point-in-footprint score90, named Brush Creek Creamery (current use), 617m2 vs documented 697m2; outline with SE chamfer matches angled entry. NPS PDFs not digitized (placeholder PNG); nomination read from Idaho SHPO form PDF in cache. Candidate f4811e85-5471-4975-a0c8-b85096f10661 v1 score 90.0 dist 0.0m area 617.2m2 (Overture 2026-12-16.0, idaho-matches.json).
Anchor = footprint ring vertex-mean [-116.56110274, 46.79969646], never NRHP point. Frame u at 0deg.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="100009873"; NAME="Deary Garage"; GERS="f4811e85-5471-4975-a0c8-b85096f10661"
ANG=0; EAVE=5.0; TOTAL=5.9
WALL=[0.55, 0.24, 0.17, 1]; ROOF=[0.4, 0.38, 0.36, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="brick"
ANCHOR=(-116.56110274,46.79969646)
FOOTPRINTS=[{'gersId': 'f4811e85-5471-4975-a0c8-b85096f10661', 'version': 1, 'outline': [[-116.5613228, 46.7998017], [-116.5613182, 46.7996092], [-116.5610146, 46.7996076], [-116.5609285, 46.7996627], [-116.5609296, 46.7998011], [-116.5613228, 46.7998017]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000006000000f21f77b6ec235dc08264f0e65f66474093e92ba3ec235dc055ca21985966474006e5c7a9e7235dc008d1b58a596647403db9a640e6235dc0602aec585b664740efd64345e6235dc005e7e7e15f664740f21f77b6ec235dc08264f0e65f664740",-116.56110274,46.79969646)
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
    s.B.c=s.T(-1,0)
    s.walls(-15.0,12.0,-9.0,10.0,0,5.0)
    s.box(-15.2,12.2,-9.2,10.2,5.0,5.35,mat="roof")
    # angled SE entry
    s.seg((12.0,-4.5),(8.0,-9.0),0,5.0,"wall",0.06)
    wf(s,'S',9.8,-9.0,1.7,0.2,3.1,'door')
    for u in (-11.5,-7.5,-3.5,0.5,4.5): wf(s,'S',u,-9.0,2.5,0.85,3.35)
    for v in (-1.5,2.5,6.5): wf(s,'E',v,12.0,2.5,0.85,3.35)
    wf(s,'E',-6.8,12.0,3.4,0.15,3.6)
    wf(s,'W',0.5,-15.0,3.6,0.15,3.7)
    wf(s,'W',6.5,-15.0,1.1,0.2,2.7,'door')
    for u in (-10.0,-4.0,2.0,8.0): wf(s,'N',u,10.0,1.25,1.5,3.1)
    parapet(s,-15.0,12.0,-9.0,10.0,5.0,5.9)
    s.band(-15.0,12.0,-9.0,10.0,3.65,3.95,mat="trim",off=0.09)
    for u in (-11.5,-7.5,-3.5,0.5,4.5,9.8):
        s.win(((u-0.55,-9.02),(u+0.55,-9.02)),0.5,1.05,4.15,5.2,'disc',mat="trim")
    for v in (-1.5,2.5,6.5):
        s.win(((12.02,v-0.55),(12.02,v+0.55)),0.5,1.05,4.15,5.2,'disc',mat="trim")
    for u,v in ((12.0,-9.0),(12.0,10.0),(-15.0,-9.0)):
        s.box(u-0.32,u+0.32,v-0.32,v+0.32,0,5.0,mat="wall")
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.0m/total 5.9m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF / Idaho SHPO form")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=3,texture_from_stage=3,wall_color_from_stage=3,wall_color=WALL))
if __name__=="__main__":
    main()
