#!/usr/bin/env python3
"""Bohman, Axel, House (11000523), 116 N. Main St., Troy, Idaho.
Evidence read/viewed: NPS/Idaho SHPO nomination Section 7 text + nomination photos (cache-tranche2-19). 1914 Bungalow/Craftsman, off-center entrance with gabled hood on two wood columns, cottage window with leaded header north of door, three-part leaded window south, SE sunroom with three long eight-pane windows per side, standing-seam roof broad eaves ornamental rafters/braces, substantial front-gabled dormer with ribbon of four six-pane casements, NW side paired/single one-over-one sash, rear shed dormer with three sash + small open porch. Photos 1-3 (SHPO form; NPS photos not digitized).
MATCH: Axel (116) and Ole (114) Bohman houses share one merged 307m2 GERS footprint (duplicate GERS grouped); Axel modelled in NW half by address order along Main St, Ole in SE half in its own script. NRHP points ~30m SE of footprint. Candidate da1600bb-dae6-4981-bb42-6615542373a5 v4 score 9.6 dist 30.4m area 307.0m2 (Overture 2026-12-16.0, idaho-matches.json).
Anchor = footprint ring vertex-mean [-116.77257224, 46.740853449999996], never NRHP point. Frame u at -35deg.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="11000523"; NAME="Bohman, Axel, House"; GERS="da1600bb-dae6-4981-bb42-6615542373a5"
ANG=-35; EAVE=3.7; TOTAL=7.3
WALL=[0.82, 0.78, 0.7, 1]; ROOF=[0.55, 0.3, 0.24, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="clapboard"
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
    s.B.c=s.T(-7,1)
    s.walls(-11.5,-2.5,-3.0,6.0,0,3.7)
    s.roof_gable(-11.5,-2.5,-3.0,6.0,3.7,7.3,axis="u",over=0.55)
    s.walls(-2.5,0.3,-1.2,4.2,0,2.9)
    s.roof_gable(-2.5,0.3,-1.2,4.2,2.9,4.6,axis="v",over=0.35)
    wf(s,'S',-6.2,-3.0,1.15,0.45,2.8,'door')
    wf(s,'S',-8.6,-3.0,1.15,1.2,2.85)
    wf(s,'S',-3.9,-3.0,1.9,1.2,2.85)
    # front dormer
    s.walls(-8.7,-5.3,-3.0,0.2,4.15,5.95,sides="EW")
    s.roof_gable(-8.7,-5.3,-3.0,0.2,5.95,7.05,axis="v",over=0.35)
    for u in (-8.05,-7.25,-6.45,-5.65): wf(s,'S',u,-3.0,0.62,4.55,5.65)
    for v in (0.2,1.7,3.2): wf(s,'E',v,0.3,1.05,1.15,2.65)
    for u in (-1.9,-0.9,0.1): pass
    for v in (-2.0,0.5,3.5): wf(s,'W',v,-11.5,1.0,1.2,2.85)
    wf(s,'W',1.5,-11.5,1.5,4.4,5.8)
    for u in (-9.5,-6.5,-3.8): wf(s,'N',u,6.0,1.0,1.2,2.85)
    s.dormer(-7.0,6.0,'N',4.3,w=3.0,h=1.5,depth=1.7)
    # entry hood on columns
    for u in (-7.0,-5.4): s.column(u,-4.15,0.45,2.95,r=0.12)
    s.box(-7.5,-4.9,-4.45,-3.0,0,0.45,mat="trim")
    s.roof_gable(-7.5,-4.9,-4.45,-2.9,2.95,3.8,axis="v",over=0.15)
    # rear porch
    s.box(-8.6,-5.6,6.0,7.7,0,0.4,mat="trim")
    for u in (-8.3,-5.9): s.column(u,7.45,0.4,2.7,r=0.12)
    s.roof_shed_v(-8.7,-5.5,6.0,7.85,3.25,2.75,over=0.12)
    s.band(-11.5,-2.5,-3.0,6.0,0,0.55,mat="trim",off=0.08)
    s.band(-11.5,-2.5,-3.0,6.0,3.42,3.72,mat="trim",off=0.09)
    s.chimney(-10.2,4.6,5.4,8.0,w=0.75,mat="roof")
    s.brackets(((-11.5,-3.35),(-2.5,-3.35)),3.65,n=8)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.7m/total 7.3m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF / Idaho SHPO form")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=3,texture_from_stage=3,wall_color_from_stage=3,wall_color=WALL))
if __name__=="__main__":
    main()
