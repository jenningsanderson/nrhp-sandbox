#!/usr/bin/env python3
"""Cox Barn (09001281), 1290 American Ridge Rd., Kendrick, Idaho.
Evidence read/viewed: NPS/Idaho SHPO nomination Section 7 text + nomination photos (cache-tranche2-19). c.1920 dairy barn 38x93ft facing north, gambrel standing-seam metal roof, two louvered gabled cupolas, lower third rusticated concrete block, upper horizontal weatherboard (white in photos), shallow shed wrap west/south/east, north double door + six-pane transom, flanking six-pane windows, loading door, hayloft double door in gable under hay hook flanked by four-over-four windows, east milk-room extension with gabled roof, rows of six-pane hopper windows on long sides, south wide door + eight-pane gable window. Photos 1-7.
MATCH: NRHP point is ~200m N of farmstead cluster. Chosen 684m2 merged barn+shed-wrap outline (34x21m) over nearer fragments; documented 11.6x28.3m barn inset dominant, shed wraps/milk room shrunk. Rejected 184/253m2 fragments as outbuildings/partial roofs. Candidate 7f6c862f-98bf-4844-8ad6-39150f33de61 v4 score 0.0 dist 199.5m area 684.2m2 (Overture 2026-12-16.0, idaho-matches.json).
Anchor = footprint ring vertex-mean [-116.71433409999999, 46.60627783333334], never NRHP point. Frame u at 90deg.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="09001281"; NAME="Cox Barn"; GERS="7f6c862f-98bf-4844-8ad6-39150f33de61"
ANG=90; EAVE=4.3; TOTAL=9.6
WALL=[0.9, 0.88, 0.84, 1]; ROOF=[0.62, 0.64, 0.66, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="clapboard"
ANCHOR=(-116.71433409999999,46.60627783333334)
FOOTPRINTS=[{'gersId': '7f6c862f-98bf-4844-8ad6-39150f33de61', 'version': 4, 'outline': [[-116.7143048, 46.6064079], [-116.714524, 46.6063861], [-116.7144597, 46.6060811], [-116.714188, 46.6061081], [-116.7142378, 46.6063445], [-116.7142903, 46.6063393], [-116.7143048, 46.6064079]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000070000000dd87a2bb72d5dc09d4429c69e4d4740410ddfc2ba2d5dc0df1f4a0f9e4d4740d7732db5b92d5dc0a29cc310944d474085cc9541b52d5dc09cab41f3944d47404a247612b62d5dc003ce52b29c4d47406796a9eeb62d5dc0c8e3b3869c4d47400dd87a2bb72d5dc09d4429c69e4d4740",-116.71433409999999,46.60627783333334)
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
    s.walls(-14.0,14.3,-5.8,5.8,0,4.3)
    gambrel(s,-14.0,14.3,-5.8,5.8,4.3,7.4,9.6,axis="u")
    for v0,v1 in ((5.8,8.4),(-8.4,-5.8)):
        s.walls(-13.5,13.8,v0,v1,0,2.9)
        s.roof_shed_v(-13.5,13.8,v0,v1,2.9 if v0>0 else 3.6,3.6 if v0>0 else 2.9,over=0.2)
    s.walls(8.0,14.0,-9.2,-5.8,0,3.1,mat="trim")
    s.roof_gable(8.0,14.0,-9.2,-5.8,3.1,4.5,axis="u",over=0.25)
    wf(s,'E',0,14.3,3.4,0.1,3.3)
    wf(s,'E',0,14.3,1.8,3.55,4.05)
    for v in (-3.9,3.9): wf(s,'E',v,14.3,1.15,1.5,2.7)
    wf(s,'E',2.9,14.3,1.15,3.6,4.8)
    wf(s,'E',0,14.3,2.5,5.6,8.0)
    for v in (-3.6,3.6): wf(s,'E',v,14.3,1.0,5.9,7.4)
    wf(s,'W',0,-14.0,3.2,0.1,3.2)
    wf(s,'W',0,-14.0,1.5,7.6,8.6)
    for u in range(-11,13,3):
        wf(s,'N',u,8.4,1.25,1.55,2.55); wf(s,'S',u,-8.4,1.25,1.55,2.55)
    wf(s,'S',11.0,-9.2,1.05,1.2,2.5)
    wf(s,'E',-7.5,14.0,1.0,0.3,2.5,'door')
    for u in (-7.0,7.0):
        s.box(u-0.85,u+0.85,-0.85,0.85,9.35,10.55,mat="trim")
        s.roof_gable(u-0.85,u+0.85,-0.85,0.85,10.55,11.35,axis="u",over=0.18)
        for v in (-0.86,0.86): wf(s,'S' if v<0 else 'N',u,v,1.1,9.65,10.35)
    s.band(-14.0,14.3,-5.8,5.8,0,1.45,mat="trim",off=0.09)
    s.band(-14.0,14.3,-5.8,5.8,4.05,4.35,mat="trim",off=0.09)
    s.box(14.25,14.85,-0.14,0.14,8.0,9.15,mat="roof")
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.3m/total 9.6m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF / Idaho SHPO form")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=3,texture_from_stage=3,wall_color_from_stage=3,wall_color=WALL))
if __name__=="__main__":
    main()
