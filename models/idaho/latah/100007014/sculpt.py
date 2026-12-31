#!/usr/bin/env python3
"""Mountain Home Grange Hall (100007014), 1044 Mountain Home Rd., Potlatch, Idaho.
Evidence read/viewed: NPS/Idaho SHPO nomination Section 7 text + nomination photos (cache-tranche2-19). 1935 main hall + 1936 front anteroom + 1953 rear addition, single-story wood frame 20x65ft, three front-gabled sections, standing-seam metal roofs, open eaves/exposed rafter tails/knee braces, narrow lap siding front/sides, shiplap rear, one-over-one double-hung windows, SW facade to Mountain Home Rd, brick chimney SE of middle section, CMU chimney rear. Photos 3-12 exterior: weathered white siding, steep gables, sparse side windows.
MATCH: Point-in-footprint score90 but 384m2 irregular polygon vs documented 121m2 hall; 6.1x19.8m building inset along NE-SW axis, footprint too-big/wrong-shape. Candidate 5d6eef94-baf0-448a-98a4-02eaeb710cf5 v4 score 90.0 dist 0.0m area 383.9m2 (Overture 2026-12-16.0, idaho-matches.json).
Anchor = footprint ring vertex-mean [-116.9388613, 47.00706388333333], never NRHP point. Frame u at 45deg.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="100007014"; NAME="Mountain Home Grange Hall"; GERS="5d6eef94-baf0-448a-98a4-02eaeb710cf5"
ANG=45; EAVE=3.3; TOTAL=6.6
WALL=[0.86, 0.84, 0.8, 1]; ROOF=[0.58, 0.62, 0.64, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="clapboard"
ANCHOR=(-116.9388613,47.00706388333333)
FOOTPRINTS=[{'gersId': '5d6eef94-baf0-448a-98a4-02eaeb710cf5', 'version': 4, 'outline': [[-116.9387314, 47.0071853], [-116.9388975, 47.0071044], [-116.9388785, 47.0070862], [-116.9390569, 47.0069993], [-116.938974, 47.0069201], [-116.9386295, 47.007088], [-116.9387314, 47.0071853]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000070000009caedd2c143c5dc08841aa72eb804740f4328ae5163c5dc030d406cce8804740b91ad995163c5dc060a05a33e880474052a51c82193c5dc0254c625ae5804740d6726726183c5dc0b09701c2e2804740e5637781123c5dc0d7187442e88047409caedd2c143c5dc08841aa72eb804740",-116.9388613,47.00706388333333)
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
    s.walls(-9.9,-6.0,-3.05,3.05,0,3.1)
    s.roof_gable(-9.9,-6.0,-3.05,3.05,3.1,6.0,axis="u",over=0.4)
    s.walls(-6.0,4.0,-3.05,3.05,0,3.3)
    s.roof_gable(-6.0,4.0,-3.05,3.05,3.3,6.6,axis="u",over=0.4)
    s.walls(4.0,9.9,-3.05,3.05,0,3.2)
    s.roof_gable(4.0,9.9,-3.05,3.05,3.2,6.3,axis="u",over=0.4)
    wf(s,'W',0,-9.9,1.15,0.25,2.55,'door')
    wf(s,'W',1.7,-9.9,0.85,1.3,2.45)
    for u in (-3.5,0.5,3.0):
        wf(s,'S',u,-3.05,0.95,1.3,2.6); wf(s,'N',u,3.05,0.95,1.3,2.6)
    for u in (6.2,8.6):
        wf(s,'S',u,-3.05,0.95,1.25,2.55); wf(s,'N',u,3.05,0.95,1.25,2.55)
    wf(s,'E',0,9.9,1.05,0.25,2.5,'door')
    wf(s,'E',-1.8,9.9,0.85,1.3,2.45)
    s.box(-11.0,-9.9,-0.9,0.9,0,0.28,mat="trim")
    s.band(-9.9,9.9,-3.05,3.05,0,0.4,mat="trim",off=0.07)
    s.chimney(3.2,-2.2,4.6,7.3,w=0.7,mat="roof")
    s.chimney(8.8,1.8,4.6,7.0,w=0.65,mat="trim")
    for u in (-6.0,4.0):
        s.box(u-0.14,u+0.14,-3.25,-3.0,2.2,3.35,mat="trim")
        s.box(u-0.14,u+0.14,3.0,3.25,2.2,3.35,mat="trim")
    s.brackets(((-9.9,-3.3),(9.9,-3.3)),3.25,n=12)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.3m/total 6.6m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF / Idaho SHPO form")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=3,texture_from_stage=3,wall_color_from_stage=3,wall_color=WALL))
if __name__=="__main__":
    main()
