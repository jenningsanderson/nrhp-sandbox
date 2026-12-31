#!/usr/bin/env python3
"""Campbell, Harry and Fern, House (100003175), 101 E 4th St., Troy, Idaho.
Evidence read/viewed: NPS/Idaho SHPO nomination Section 7 text + nomination photos (cache-tranche2-19). 1927 one-and-one-half-story Tudor Revival stucco, steep cross-gabled roof, faux half-timbering in gable, decorative bargeboard/knee brackets/exposed rafter tails, prominent brick chimney, three-over-one sash, primary SW elevation to Main St, small front porch/entry, sunroom, integrated single-car garage extending SW to sidewalk with concrete facade, stone/concrete terraces (not modelled). Bulk 34x46ft plus 22ft garage wing. Photos 1-8.
MATCH: Point-in-footprint score90, 161m2 diamond rotated to Main St grid; house modelled dominant, garage wing demoted SW within footprint (garage extension beyond outline not chased). Candidate 0d9637ef-6eff-4c05-8b1e-b040adde7647 v2 score 90.0 dist 0.0m area 161.3m2 (Overture 2026-12-16.0, idaho-matches.json).
Anchor = footprint ring vertex-mean [-116.768359675, 46.736116625], never NRHP point. Frame u at -52deg.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="100003175"; NAME="Campbell, Harry and Fern, House"; GERS="0d9637ef-6eff-4c05-8b1e-b040adde7647"
ANG=-52; EAVE=3.9; TOTAL=8.3
WALL=[0.9, 0.86, 0.78, 1]; ROOF=[0.32, 0.24, 0.2, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="stucco"
ANCHOR=(-116.768359675,46.736116625)
FOOTPRINTS=[{'gersId': '0d9637ef-6eff-4c05-8b1e-b040adde7647', 'version': 2, 'outline': [[-116.7682432, 46.7360979], [-116.7683589, 46.7361986], [-116.7684761, 46.7361354], [-116.7683605, 46.7360346], [-116.7682432, 46.7360979]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000005000000f6d786e52a315dc0bf93bb74385e4740cbc5ceca2c315dc0352e77c13b5e47407d5061b62e315dc0c5364eaf395e474072c284d12c315dc0bbdcbb61365e4740f6d786e52a315dc0bf93bb74385e4740",-116.768359675,46.736116625)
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
    s.walls(-7.0,3.2,-3.8,4.6,0,3.9)
    s.roof_gable(-7.0,3.2,-3.8,4.6,3.9,8.3,axis="u",over=0.45)
    s.walls(-0.8,3.2,-5.6,0.4,0,3.9)
    s.roof_gable(-0.8,3.2,-5.6,0.4,3.9,7.7,axis="v",over=0.4)
    s.walls(-6.8,-2.2,-6.6,-3.8,0,2.55,mat="trim")
    s.box(-6.95,-2.05,-6.75,-3.65,2.55,2.85,mat="roof")
    wf(s,'S',1.2,-5.6,1.15,0.45,2.75,'door')
    for u in (-5.6,-3.4): wf(s,'S',u,-3.8,1.15,1.25,2.9)
    wf(s,'S',1.2,-5.6,1.5,4.7,6.2)
    wf(s,'E',-2.6,3.2,1.5,1.2,2.9)
    wf(s,'E',1.8,3.2,1.05,1.25,2.9)
    for u in (-5.2,-1.8,1.4): wf(s,'N',u,4.6,1.05,1.25,2.9)
    wf(s,'W',0.4,-7.0,1.05,1.25,2.9)
    wf(s,'W',0.4,-7.0,0.95,4.8,6.1)
    wf(s,'S',-4.5,-6.6,2.7,0.25,2.25)
    # entry porch
    s.box(0.1,2.5,-6.9,-5.6,0,0.45,mat="trim")
    for u in (0.35,2.25): s.column(u,-6.65,0.45,2.85,r=0.13)
    s.roof_shed_v(0.0,2.6,-7.0,-5.5,2.85,3.35,over=0.12)
    s.steps(((0.1,-6.9),(2.5,-6.9)),0.5,w=1.8,top=0.45,n=3)
    s.band(-7.0,3.2,-3.8,4.6,0,0.55,mat="trim",off=0.08)
    s.chimney(2.9,2.8,5.2,9.2,w=0.95,mat="roof")
    # faux half-timbering on front gable
    for u in (0.35,1.2,2.05): s.box(u-0.09,u+0.09,-5.72,-5.58,3.9,6.7,mat="roof")
    s.box(-0.7,3.1,-5.72,-5.58,5.15,5.35,mat="roof")
    s.brackets(((-7.0,-4.0),(3.2,-4.0)),3.85,n=8)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.9m/total 8.3m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF / Idaho SHPO form")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=3,texture_from_stage=3,wall_color_from_stage=3,wall_color=WALL))
if __name__=="__main__":
    main()
