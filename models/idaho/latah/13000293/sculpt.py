#!/usr/bin/env python3
"""Bohman, Ole, House (13000293), 114 N. Main St., Troy, Idaho.
Evidence read/viewed: NPS/Idaho SHPO nomination Section 7 text + nomination photos (cache-tranche2-19). 1913 one-and-one-half-story house 28x45ft, front-gabled standing-seam metal roof, gray with white trim, wide clapboard first story to sill line, narrower above, shingled second story/gable, full-width inset closed-rail porch on tapered square posts, entry + cottage window flanked by narrow leaded sash, three grouped gable windows, east boxed bay under gabled dormer, NE breakfast-nook addition, rear enclosed hipped porch, west shed dormer pair, chimney SE. Photos 1-4 (SHPO form).
MATCH: Shares merged 307m2 GERS with Axel Bohman House 116 N Main (duplicate GERS grouped); Ole modelled in SE half by address order, documented 8.5x13.7m plan inset. Candidate da1600bb-dae6-4981-bb42-6615542373a5 v4 score 10.6 dist 29.4m area 307.0m2 (Overture 2026-12-16.0, idaho-matches.json).
Anchor = footprint ring vertex-mean [-116.77257224, 46.740853449999996], never NRHP point. Frame u at -35deg.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="13000293"; NAME="Bohman, Ole, House"; GERS="da1600bb-dae6-4981-bb42-6615542373a5"
ANG=-35; EAVE=3.6; TOTAL=7.6
WALL=[0.52, 0.54, 0.52, 1]; ROOF=[0.62, 0.64, 0.66, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="clapboard"
ANCHOR=(-116.77257224,46.740853449999996)
FOOTPRINTS=[{'gersId': 'da1600bb-dae6-4981-bb42-6615542373a5', 'version': 4, 'outline': [[-116.7725637, 46.7408935], [-116.7725987, 46.7409285], [-116.7728161, 46.7408266], [-116.7727336, 46.740744], [-116.7725692, 46.7408211], [-116.7725329, 46.7407847], [-116.7724113, 46.7408418], [-116.7724688, 46.7408994], [-116.7725009, 46.7408843], [-116.7725272, 46.7409106], [-116.7725637, 46.7408935]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000b000000ea6404af71315dc0d4282499d55e4740a85bd14172315dc05116bebed65e4740a0d4a8d175315dc0e180f167d35e47404d21a17774315dc0a75a0bb3d05e474067f915c671315dc0e757ce39d35e47406125d52d71315dc047f07508d25e4740e523ce2f6f315dc0404173e7d35e47408b4bfa2070315dc02250a2cad55e47405b689da770315dc0574ff74bd55e47404fd1ec1571315dc03f219628d65e4740ea6404af71315dc0d4282499d55e4740",-116.77257224,46.740853449999996)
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
    s.B.c=s.T(6,0)
    s.walls(1.8,10.3,-5.5,8.2,0,3.6)
    s.roof_gable(1.8,10.3,-5.5,8.2,3.6,7.6,axis="v",over=0.5)
    s.walls(3.2,8.9,8.2,10.6,0,2.8)
    s.roof_hip(3.2,8.9,8.2,10.6,2.8,4.2,1.6)
    # inset front porch
    s.box(1.8,10.3,-7.6,-5.5,0,0.8,mat="trim")
    for u in (2.3,4.6,7.4,9.8):
        s.box(u-0.24,u+0.24,-7.45,-6.95,0.8,3.45,mat="trim")
    s.roof_shed_v(1.6,10.5,-7.85,-5.4,3.35,4.05,over=0.15)
    s.rail(((2.0,-7.5),(10.1,-7.5)),0.85,1.65,n=13)
    wf(s,'S',3.6,-5.5,1.15,0.85,3.0,'door')
    wf(s,'S',6.6,-5.5,1.7,1.25,2.95)
    for u in (4.95,8.25): wf(s,'S',u,-5.5,0.65,1.25,2.95)
    for u in (4.9,6.05,7.2): wf(s,'S',u,-5.5,0.95,4.55,6.05)
    # east boxed bay + dormer
    s.walls(10.3,11.5,-0.6,3.4,0,2.9)
    s.roof_gable(10.3,11.5,-0.6,3.4,2.9,3.9,axis="u",over=0.2)
    wf(s,'E',1.4,11.5,1.7,1.1,2.7)
    s.dormer(10.3,1.4,'E',4.15,w=2.3,h=1.5,depth=1.7)
    for v in (-3.6,5.6,7.2): wf(s,'E',v,10.3,0.95,1.25,2.9)
    for v in (-3.4,-0.6,2.4,5.4): wf(s,'W',v,1.8,0.95,1.25,2.9)
    s.dormer(1.8,1.2,'W',4.15,w=2.3,h=1.5,depth=1.7)
    for u in (4.6,7.4): wf(s,'N',u,10.6,1.15,1.15,2.55)
    wf(s,'N',6.0,8.2,1.4,4.55,6.0)
    s.band(1.8,10.3,-5.5,8.2,0,1.05,mat="trim",off=0.06)
    s.band(1.8,10.3,-5.5,8.2,3.32,3.62,mat="trim",off=0.09)
    s.chimney(9.2,5.8,5.0,8.2,w=0.75,mat="roof")
    s.brackets(((1.8,-5.85),(10.3,-5.85)),3.55,n=7)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 7.6m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF / Idaho SHPO form")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=3,texture_from_stage=3,wall_color_from_stage=3,wall_color=WALL))
if __name__=="__main__":
    main()
