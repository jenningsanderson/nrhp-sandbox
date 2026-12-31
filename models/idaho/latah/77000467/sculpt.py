#!/usr/bin/env python3
"""Ridenbaugh Hall (77000467), University of Idaho campus, Moscow, Idaho.
Evidence read/viewed: NPS/Idaho SHPO nomination Section 7 text + nomination photos (cache-tranche2-19). 1902 three-story brick Italian Renaissance Revival, centered second-story frame loggia with Ionic columns supporting garlanded frieze and hipped roof, main entry below loggia round-arched portal flanking round windows, second-story round-arched windows connected by stone band, rusticated stone sills/bandings between floors and below third windows. Photo front/side from south: hip roof, regular arched bays, loggia right-center.
MATCH: Named Ridenbaugh Hall, 8.6m from point score56, 647m2 outline with south loggia notch; rejected FarmHouse S. Candidate 59e533ce-eb32-4ed4-b192-c72bf5064fb3 v2 score 56.4 dist 8.6m area 646.6m2 (Overture 2026-12-16.0, idaho-matches.json).
Anchor = footprint ring vertex-mean [-117.00895922222223, 46.72441434444445], never NRHP point. Frame u at 0deg.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="77000467"; NAME="Ridenbaugh Hall"; GERS="59e533ce-eb32-4ed4-b192-c72bf5064fb3"
ANG=0; EAVE=11.0; TOTAL=13.9
WALL=[0.55, 0.27, 0.2, 1]; ROOF=[0.38, 0.4, 0.42, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="brick"
ANCHOR=(-117.00895922222223,46.72441434444445)
FOOTPRINTS=[{'gersId': '59e533ce-eb32-4ed4-b192-c72bf5064fb3', 'version': 2, 'outline': [[-117.0087686, 46.7245533], [-117.0091941, 46.7245509], [-117.0091918, 46.7243566], [-117.0090183, 46.7243575], [-117.0090189, 46.7244082], [-117.0089177, 46.7244088], [-117.0089172, 46.7243642], [-117.00884, 46.7243646], [-117.0087664, 46.724365], [-117.0087686, 46.7245533]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000a000000d48e2caa8f405dc0bcda9b29be5c47403cb4d9a296405dc0c8e47915be5c47400c19349996405dc025d291b7b75c474031e47dc193405dc0618e1ebfb75c4740f02202c493405dc024fa6b68b95c4740c1768b1b92405dc0a177746db95c4740cd97721992405dc054b252f7b75c474063b9a5d590405dc0a8b0adfab75c47406f53f2a08f405dc0fbae08feb75c4740d48e2caa8f405dc0bcda9b29be5c4740",-117.00895922222223,46.72441434444445)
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
    s.B.c=s.T(-2,4)
    s.walls(-16.0,13.0,-5.0,14.0,0,11.0)
    s.roof_hip(-16.0,13.0,-5.0,14.0,11.0,13.9,6.5,over=0.45)
    wf(s,'S',-1.5,-5.0,2.1,0.25,3.6,'arch')
    for u in (-13.5,-10.0,-6.5,3.5,7.0,10.5):
        wf(s,'S',u,-5.0,1.25,1.15,3.35,'arch')
        wf(s,'S',u,-5.0,1.25,4.55,7.15,'arch')
        wf(s,'S',u,-5.0,1.1,8.35,10.25)
    for u in range(-14,13,4):
        wf(s,'N',u,14.0,1.2,1.15,3.35,'arch')
        wf(s,'N',u,14.0,1.2,4.55,7.15,'arch')
        wf(s,'N',u,14.0,1.05,8.35,10.25)
    for v in (-1.0,4.5,10.0):
        wf(s,'E',v,13.0,1.2,1.15,3.35,'arch'); wf(s,'E',v,13.0,1.2,4.55,7.15,'arch'); wf(s,'E',v,13.0,1.05,8.35,10.25)
        wf(s,'W',v,-16.0,1.2,1.15,3.35,'arch'); wf(s,'W',v,-16.0,1.2,4.55,7.15,'arch'); wf(s,'W',v,-16.0,1.05,8.35,10.25)
    # open loggia: slab, Ionic columns, frieze, hip roof
    s.box(-5.2,2.2,-7.6,-5.0,3.85,4.2,mat="trim")
    for u in (-4.7,-2.9,-1.1,0.7,1.8): s.column(u,-7.25,4.2,7.55,r=0.19)
    s.box(-5.2,2.2,-7.6,-5.0,7.55,8.05,mat="trim")
    s.roof_hip(-5.4,2.4,-7.8,-4.9,8.05,9.35,1.7,over=0.15)
    for u in (-4.0,-1.5,1.0): wf(s,'S',u,-5.0,1.25,4.55,7.15,'arch')
    s.steps(((-3.4,-5.0),(0.4,-5.0)),0.5,w=3.0,top=0.5,n=3)
    for h0,h1 in ((3.8,4.2),(7.45,7.85),(10.55,11.05)):
        s.band(-16.0,13.0,-5.0,14.0,h0,h1,mat="trim",off=0.11)
    s.chimney(-11.0,9.0,12.2,14.6,w=0.85,mat="wall")
    s.chimney(8.0,9.0,12.2,14.6,w=0.85,mat="wall")
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 11.0m/total 13.9m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF / Idaho SHPO form")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=3,texture_from_stage=3,wall_color_from_stage=3,wall_color=WALL))
if __name__=="__main__":
    main()
