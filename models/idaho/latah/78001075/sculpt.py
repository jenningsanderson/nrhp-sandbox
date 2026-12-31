#!/usr/bin/env python3
"""Lieuallen, Almon Asbury, House (78001075), 101 S. Almon St., Moscow, Idaho.
Evidence read/viewed: NPS/Idaho SHPO nomination Section 7 text + nomination photos (cache-tranche2-19). 1884 two-and-one-half-story Mansard-roofed frame house, symmetrical facade two-story angular bays flanking centered entry, Mansard porch (1885) full facade width wooden Doric columns porch roof as second-story deck, bracketed porch/house roofs, slender peaked dormers, new siding. Photo front from east: three dormers, full porch, tall chimney.
MATCH: Point-in-footprint score90 but 309m2/27m-long outline too big for house+porch; house inset at east/front portion, west tail treated as merged fabric not modelled. Candidate 048f7f11-2f90-4e71-9660-85e761f37227 v2 score 90.0 dist 0.0m area 309.3m2 (Overture 2026-12-16.0, idaho-matches.json).
Anchor = footprint ring vertex-mean [-117.0044388, 46.733443], never NRHP point. Frame u at 0deg.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="78001075"; NAME="Lieuallen, Almon Asbury, House"; GERS="048f7f11-2f90-4e71-9660-85e761f37227"
ANG=0; EAVE=6.9; TOTAL=10.1
WALL=[0.92, 0.9, 0.86, 1]; ROOF=[0.36, 0.34, 0.33, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="clapboard"
ANCHOR=(-117.0044388,46.733443)
FOOTPRINTS=[{'gersId': '048f7f11-2f90-4e71-9660-85e761f37227', 'version': 2, 'outline': [[-117.0046168, 46.7334945], [-117.0046168, 46.7333915], [-117.0042608, 46.7333915], [-117.0042608, 46.7334945], [-117.0046168, 46.7334945]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000005000000c74043a44b405dc0dfa5d425e35d4740c74043a44b405dc00bd5cdc5df5d4740e82917cf45405dc00bd5cdc5df5d4740e82917cf45405dc0dfa5d425e35d4740c74043a44b405dc0dfa5d425e35d4740",-117.0044388,46.733443)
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
    s.B.c=s.T(5,0)
    s.walls(-2.0,11.0,-5.5,5.5,0,6.9)
    gambrel(s,-2.0,11.0,-5.5,5.5,6.9,9.0,10.1,axis="u")
    s.walls(9.2,11.6,-5.5,-2.2,0,6.9)
    s.walls(9.2,11.6,2.2,5.5,0,6.9)
    wf(s,'E',0,11.0,1.25,0.55,3.15,'door')
    for v in (-3.85,3.85):
        wf(s,'E',v,11.6,1.35,1.2,3.3); wf(s,'E',v,11.6,1.35,4.35,6.3)
    wf(s,'E',0,11.0,1.15,4.35,6.3)
    for u in (0.5,4.5,8.0):
        wf(s,'S',u,-5.5,1.05,1.2,3.3); wf(s,'S',u,-5.5,1.05,4.35,6.3)
        wf(s,'N',u,5.5,1.05,1.2,3.3); wf(s,'N',u,5.5,1.05,4.35,6.3)
    wf(s,'W',0,-2.0,1.1,0.5,3.0,'door')
    for v in (-3.2,3.2): wf(s,'W',v,-2.0,1.0,4.35,6.3)
    for u in (0.8,4.5,8.2):
        s.dormer(u,-5.35,'S',6.85,w=1.25,h=1.85,depth=1.35)
        s.dormer(u,5.35,'N',6.85,w=1.25,h=1.85,depth=1.35)
    # full-width porch, Doric columns, deck roof
    s.box(11.0,13.9,-5.9,5.9,0,0.55,mat="trim")
    for v in (-5.45,-2.75,0,2.75,5.45): s.column(13.55,v,0.55,3.55,r=0.17)
    s.roof_shed_u(10.9,14.15,-6.15,6.15,4.35,3.7,over=0.12)
    s.rail(((13.75,-5.7),(13.75,5.7)),3.95,4.75,n=15)
    s.steps(((11.0,-1.3),(11.0,1.3)),0.5,w=2.4,top=0.55,n=3)
    s.band(-2.0,11.0,-5.5,5.5,0,0.55,mat="trim",off=0.08)
    s.band(-2.0,11.0,-5.5,5.5,6.55,6.95,mat="trim",off=0.14)
    s.brackets(((-2.0,-5.85),(11.0,-5.85)),6.8,n=9)
    s.brackets(((-2.0,5.85),(11.0,5.85)),6.8,n=9)
    s.chimney(1.5,0,9.6,11.6,w=0.85,mat="roof")
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.9m/total 10.1m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF / Idaho SHPO form")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=3,texture_from_stage=3,wall_color_from_stage=3,wall_color=WALL))
if __name__=="__main__":
    main()
