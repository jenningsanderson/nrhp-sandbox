#!/usr/bin/env python3
"""First Methodist Church (78001073), 322 E. 3rd St., Moscow, Idaho.
Evidence read/viewed: NPS/Idaho SHPO nomination Section 7 text + nomination photos (cache-tranche2-19). 1904 basalt stone church, contrasting towers: large SE corner clock/belfry tower dominant, shorter NE tower, abbreviated SW tower steep hipped roof, Romanesque massing Gothic stained glass, rough black basalt, truncated hipped roof protruding gables mock dome, granite Gothic arches/trim/buttress caps, round gable windows. Additions 1923 Sunday school north, 1959-60 education rear. Photo front from SE: spired clock tower, louvered belfry.
MATCH: Point-in-footprint named First United Methodist Church score112, but 980m2 rectangle merged with additions; historic church modelled dominant at east end, additions demoted west low. Candidate 66aa6188-a8a5-4217-97bc-7c2c1d066fa5 v2 score 111.6 dist 0.0m area 980.1m2 (Overture 2026-12-16.0, idaho-matches.json).
Anchor = footprint ring vertex-mean [-116.99768607499999, 46.732595725], never NRHP point. Frame u at 0deg.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="78001073"; NAME="First Methodist Church"; GERS="66aa6188-a8a5-4217-97bc-7c2c1d066fa5"
ANG=0; EAVE=9.0; TOTAL=25.5
WALL=[0.2, 0.19, 0.2, 1]; ROOF=[0.34, 0.33, 0.34, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="ashlar"
ANCHOR=(-116.99768607499999,46.732595725)
FOOTPRINTS=[{'gersId': '66aa6188-a8a5-4217-97bc-7c2c1d066fa5', 'version': 2, 'outline': [[-116.9973472, 46.732683], [-116.9980269, 46.7326794], [-116.998025, 46.7325084], [-116.9973452, 46.7325121], [-116.9973472, 46.732683]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000500000075b05989d43f5dc0e7aa798ec85d4740cf0138acdf3f5dc0f9b94670c85d4740c9e53fa4df3f5dc0cc05d3d5c25d4740a534f680d43f5dc04fb6dcf4c25d474075b05989d43f5dc0e7aa798ec85d4740",-116.99768607499999,46.732595725)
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
    s.B.c=s.T(13,0)
    s.walls(2.0,24.0,-9.0,9.0,0,9.0)
    s.roof_hip(2.0,24.0,-9.0,9.0,9.0,14.2,7.0,over=0.4)
    s.walls(-24.0,2.0,-7.5,8.5,0,6.0)
    s.roof_gable(-24.0,2.0,-7.5,8.5,6.0,8.6,axis="u",over=0.3)
    s.walls(18.0,24.5,-9.5,-3.0,0,17.5)
    s.walls(18.5,24.0,3.5,9.5,0,13.5)
    s.walls(1.5,7.0,-9.5,-4.0,0,11.0)
    s.roof_hip(1.5,7.0,-9.5,-4.0,11.0,14.0,2.2,over=0.3)
    wf(s,'E',0,24.0,2.4,0.3,5.6,'gothic')
    for v in (-6.2,6.2): wf(s,'E',v,24.5 if v<0 else 24.0,1.7,2.0,6.2,'gothic')
    for u in (8.0,12.0,16.0):
        wf(s,'S',u,-9.0,1.8,2.2,6.8,'gothic'); wf(s,'N',u,9.0,1.8,2.2,6.8,'gothic')
    for u in (-18.0,-11.0,-4.0):
        wf(s,'S',u,-7.5,1.5,1.8,4.6,'gothic'); wf(s,'N',u,8.5,1.5,1.8,4.6,'gothic')
    wf(s,'S',21.2,-9.5,1.8,12.6,16.2,'gothic')
    wf(s,'E',-6.2,24.5,1.8,12.6,16.2,'gothic')
    s.win(((24.52,-7.4),(24.52,-5.0)),0.5,2.2,14.0,16.2,'disc',mat="trim")
    wf(s,'S',21.2,-9.5,1.5,6.5,10.5,'gothic')
    wf(s,'N',21.2,9.5,1.5,8.5,12.0,'gothic')
    s.steps(((24.0,-2.2),(24.0,2.2)),0.5,w=3.4,top=0.6,n=4)
    # spire + NE cap
    s.pyramid(21.25,-6.25,3.55,3.55,17.5,25.5)
    s.cone(21.25,-6.25,0.28,25.5,27.0,seg=8)
    s.pyramid(21.25,6.5,3.1,3.3,13.5,17.2)
    s.cyl(13.0,0,2.6,13.6,15.4,mat="wall",seg=10)
    s.cone(13.0,0,2.9,15.4,17.4,seg=10)
    s.band(2.0,24.0,-9.0,9.0,8.55,9.05,mat="trim",off=0.13)
    s.band(18.0,24.5,-9.5,-3.0,16.9,17.6,mat="trim",off=0.16)
    for u in (5.5,10.0,14.5,18.0):
        s.box(u-0.5,u+0.5,-9.75,-8.85,0,7.6,mat="wall")
        s.box(u-0.5,u+0.5,8.85,9.75,0,7.6,mat="wall")
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 9.0m/total 25.5m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF / Idaho SHPO form")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=3,texture_from_stage=3,wall_color_from_stage=3,wall_color=WALL))
if __name__=="__main__":
    main()
