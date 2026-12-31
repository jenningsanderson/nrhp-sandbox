#!/usr/bin/env python3
"""Snow, Arthur, House (09000294), 2949 Clyde Rd., Moscow, Idaho.
Evidence read/viewed: NPS/Idaho SHPO nomination Section 7 text + nomination photos (cache-tranche2-19). c.1918 one-and-one-half-story Bungalow/Craftsman, side-gabled, red brick veneer first level, yellow lapped siding upper, dark trim, east facade full-width porch under extended roof on four square piers on brick pedestals, brick porch skirt/wing walls, door north of center, nine-over-one + six-over-one windows north, ribbon of four four-over-one south, prominent front-gabled dormer with four nine-light casements, exposed rafter tails/braces, brick chimney north eaves, enclosed west porch, small rear dormer. Two-car brick garage NW (separate, not in footprint). Photos 1-7.
MATCH: No complete house footprint: nearest candidates are fragments (21m2 and this 92m2 diagonal fragment 29m W). House modelled at documented/photo scale centred on the fragment cluster; footprint too-small/wrong-shape, position approximate. Rejected 304m2 block 221m SW as neighbouring/trailer-court fabric. Candidate 10ae35ca-6485-48cf-84c9-abd550425470 v4 score 11.4 dist 28.6m area 91.7m2 (Overture 2026-12-16.0, idaho-matches.json).
Anchor = footprint ring vertex-mean [-117.01141960000001, 46.6927802], never NRHP point. Frame u at 0deg.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="09000294"; NAME="Snow, Arthur, House"; GERS="10ae35ca-6485-48cf-84c9-abd550425470"
ANG=0; EAVE=3.7; TOTAL=7.4
WALL=[0.88, 0.72, 0.34, 1]; ROOF=[0.36, 0.19, 0.13, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="clapboard"
ANCHOR=(-117.01141960000001,46.6927802)
FOOTPRINTS=[{'gersId': '10ae35ca-6485-48cf-84c9-abd550425470', 'version': 4, 'outline': [[-117.0115325, 46.6927236], [-117.0114894, 46.6926971], [-117.0113067, 46.6928368], [-117.0113498, 46.6928633], [-117.0115325, 46.6927236]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000005000000d595cff2bc405dc06d95bb2aab5847400b50093ebc405dc05b446f4caa58474072aebc3fb9405dc08fbb52e0ae5847403cf482f4b9405dc0a00c9fbeaf584740d595cff2bc405dc06d95bb2aab584740",-117.01141960000001,46.6927802)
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
    s.walls(-5.5,5.5,-6.5,6.5,0,3.7)
    s.roof_gable(-5.5,5.5,-6.5,6.5,3.7,7.4,axis="v",over=0.55)
    s.walls(-7.6,-5.5,-4.3,2.3,0,2.9)
    s.roof_shed_u(-7.6,-5.5,-4.3,2.3,2.75,3.35,over=0.2)
    # full-width east porch, open piers
    s.box(5.5,8.1,-6.5,6.5,0,0.85,mat="roof")
    for v in (-6.0,-2.0,2.0,6.0):
        s.box(7.55,8.05,v-0.32,v+0.32,0.85,1.55,mat="roof")
        s.column(7.8,v,1.55,3.35,r=0.17,mat="trim")
    s.roof_shed_u(5.3,8.35,-6.9,6.9,4.35,3.45,over=0.15)
    s.rail(((8.0,-6.2),(8.0,6.2)),0.95,1.75,n=17)
    wf(s,'E',1.6,5.5,1.15,0.9,3.0,'door')
    wf(s,'E',4.3,5.5,1.25,1.25,3.05)
    for v in (3.15,5.45): wf(s,'E',v,5.5,0.65,1.25,3.05)
    for v in (-5.2,-3.9,-2.6,-1.3): wf(s,'E',v,5.5,0.95,1.35,2.95)
    # front-gabled dormer east
    s.walls(2.6,5.6,-2.1,2.1,4.35,6.15,sides="NS")
    s.roof_gable(2.6,5.6,-2.1,2.1,6.15,7.35,axis="u",over=0.35)
    for v in (-1.45,-0.5,0.5,1.45): wf(s,'E',v,5.6,0.75,4.75,5.95)
    s.dormer(-4.4,0,'W',4.5,w=2.2,h=1.5,depth=1.6)
    for u in (-3.5,0.5,3.8):
        wf(s,'N',u,6.5,1.05,1.25,3.0); wf(s,'S',u,-6.5,1.05,1.25,3.0)
    wf(s,'W',-1.0,-7.6,1.1,0.5,2.6,'door')
    for v in (-3.2,0.8): wf(s,'W',v,-7.6,1.5,1.2,2.5)
    s.band(-5.5,5.5,-6.5,6.5,0,2.65,mat="roof",off=0.07)
    s.band(-5.5,5.5,-6.5,6.5,3.45,3.75,mat="trim",off=0.10)
    s.chimney(2.5,6.3,3.4,7.0,w=0.85,mat="roof")
    s.brackets(((5.6,-6.5),(5.6,6.5)),4.3,n=9)
    s.steps(((8.1,1.6),(8.1,1.6)),0.5,w=2.2,top=0.85,n=4)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.7m/total 7.4m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF / Idaho SHPO form")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=3,texture_from_stage=3,wall_color_from_stage=3,wall_color=WALL))
if __name__=="__main__":
    main()
