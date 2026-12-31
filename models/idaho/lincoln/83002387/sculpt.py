#!/usr/bin/env python3
"""Ritter, William M., House (83002387), NE of Shoshone, Shoshone, Idaho.
Evidence read/viewed: NPS nomination Section 7 text + Photos PDF (cached tranche2-15).
Approx. 32-foot-square house, composition-shingled hipped roof, high centered red brick chimney, close eaves with exposed rafters, centered shed dormer on right exposure, one truncated corner forming corner entrance with triangular stoop and roof overporch, 12-foot walls, double-hung windows, shed-roofed frame rear addition (back porch/garage). Photo from southwest.
MATCH: Point-in-footprint; 13.2x9.3m outline includes rear addition, so 9.7m-square main house is modelled at documented scale with addition demoted at the +u end; too-big.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 177.5deg, model 9.7x9.7m offset (-1.4,0) from anchor.
No procedural generator; explicit dimensions from evidence above. Plain sash helper only (no fan-triangulated panes)."""
import math, sys
from pathlib import Path
REF="83002387"; NAME='Ritter, William M., House'; GERS="0800df04-59fc-425a-97c1-6d0515545426"
ANG=177.5; EAVE=3.7; TOTAL=7.4; W=9.7; D=9.7; CU=-1.4; CV=0
U0=CU-W/2; U1=CU+W/2; V0=CV-D/2; V1=CV+D/2
WALL=[0.48, 0.44, 0.39, 1]; ROOF=[0.44, 0.31, 0.25, 1]; ACCENT=[0.10,0.14,0.18,1]; TEXTURE="stone"
ANCHOR=(-114.3545443,43.01949486666666)
FOOTPRINTS=[
 {'gersId': '0800df04-59fc-425a-97c1-6d0515545426', 'version': 4, 'outline': [[-114.354478, 43.0195025], [-114.3545129, 43.0195037], [-114.3545112, 43.0195311], [-114.3546386, 43.0195351], [-114.3546437, 43.019451], [-114.3544814, 43.0194458], [-114.354478, 43.0195025]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000b2497ec4af965cc05ad8d30e7f824540a6e0df56b0965cc054d3e4187f8245403584be4fb0965cc0a1e0bdfe7f8245408d391966b2965cc0e2cf4b2080824540e04e7d7bb2965cc0ef6fd05e7d8245409402c1d2af965cc0b48531337d824540b2497ec4af965cc05ad8d30e7f824540",-114.3545443,43.01949486666666)
T,_th=uv_transform(ANG)
def sash(s,u,v,w,h0,h1,face='S',bar=True):
    # plain rectangular sash: trim frame + dark glazing + optional meeting rail
    if face in 'SN':
        s.box(u-w/2-0.09,u+w/2+0.09,v-0.055,v+0.055,h0-0.09,h1+0.09,mat='trim')
        s.box(u-w/2,u+w/2,v-0.085,v+0.085,h0,h1,mat='accent')
        if bar: s.box(u-w/2,u+w/2,v-0.095,v+0.095,(h0+h1)/2-0.035,(h0+h1)/2+0.035,mat='trim')
    else:
        s.box(u-0.055,u+0.055,v-w/2-0.09,v+w/2+0.09,h0-0.09,h1+0.09,mat='trim')
        s.box(u-0.085,u+0.085,v-w/2,v+w/2,h0,h1,mat='accent')
        if bar: s.box(u-0.095,u+0.095,v-w/2,v+w/2,(h0+h1)/2-0.035,(h0+h1)/2+0.035,mat='trim')
def door(s,u,v,w,h0,h1,face='S'):
    if face in 'SN':
        s.box(u-w/2-0.09,u+w/2+0.09,v-0.06,v+0.06,h0,h1+0.09,mat='trim')
        s.box(u-w/2,u+w/2,v-0.09,v+0.09,h0,h1,mat='accent')
    else:
        s.box(u-0.06,u+0.06,v-w/2-0.09,v+w/2+0.09,h0,h1+0.09,mat='trim')
        s.box(u-0.09,u+0.09,v-w/2,v+w/2,h0,h1,mat='accent')
def massing():
    s=UVSculptor(PTS,T,_th)
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_hip(U0,U1,V0,V1,EAVE,TOTAL,2.4,over=0.25)  # steep hip, close eaves
    s.walls(U1,U1+2.8,V0+1.6,V1-1.6,0,2.3,mat='wall')  # demoted frame rear addition, shrunk
    s.roof_shed_u(U1,U1+2.8,V0+1.6,V1-1.6,2.3,2.85,over=0.12)
    return s
def openings(s):
    door(s,U0+0.7,V0,1.0,0.15,2.4)  # corner entrance
    for du in (3.6,6.8): sash(s,U0+du,V0,1.15,1.0,2.7)
    for dv in (-2.4,2.4): sash(s,U0,CV+dv,1.0,1.0,2.7,face='W')
    sash(s,CU,V1,1.0,1.0,2.7)
    return s
def features(s):
    s.chimney(CU,CV,EAVE,TOTAL+0.8,w=0.85,mat='roof')  # red brick (roof mat now red-brown)  # high centered brick chimney (roof mat = red-brown)
    s.box(U0-0.2,U0+1.6,V0-1.1,V0,0,0.35,mat='trim')  # triangular stoop approximated
    s.box(CU-2.1,CU+2.1,V0+0.25,V0+2.9,4.35,6.15,mat='wall')  # large centered shed dormer per photo
    s.roof_shed_v(CU-2.1,CU+2.1,V0+0.15,V0+3.0,5.55,6.45,over=0.15)
    for du in (-1.05,1.05): sash(s,CU+du,V0+0.2,1.15,4.65,5.95)
    return s
def build():
    return features(openings(massing()))
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.7m/total 7.4m from nomination stories/dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
