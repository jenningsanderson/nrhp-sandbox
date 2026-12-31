#!/usr/bin/env python3
"""Purdum Livery Stable (83002393), 113 N. Rail St., E., Shoshone, Idaho.
Evidence read/viewed: NPS nomination Section 7 text + Photos PDF (cached tranche2-15).
One-story livery stable approx. 43 by 120 feet, facade on narrower dimension, composition roof behind false wooden front, shallow gable with rounded ridge, recessed centered double panelled doors, dressed-stone columns flanking entrance and at facade corners, double display windows flanking entrance, mezzanine windows of many small panes above, decorative metal siding and cornice above, no openings on right wall, rear double door. Photo shows false front, display windows and long side wall.
MATCH: Candidate named Valley Country Store 6.6m from point, area 426m2 close to documented 480m2 but 23.9x18.0m vs documented 36.6x13.1m, so plan is wrong-shape; modelled as long block within footprint extents, not overscaled to 36m.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 63.5deg, model 23.0x13.0m offset (0,0) from anchor.
No procedural generator; explicit dimensions from evidence above. Plain sash helper only (no fan-triangulated panes)."""
import math, sys
from pathlib import Path
REF="83002393"; NAME='Purdum Livery Stable'; GERS="fb3920e8-2501-48d5-af79-51ddc819f220"
ANG=63.5; EAVE=4.3; TOTAL=6.7; W=23.8; D=11.6; CU=0; CV=0
U0=CU-W/2; U1=CU+W/2; V0=CV-D/2; V1=CV+D/2
WALL=[0.52, 0.49, 0.44, 1]; ROOF=[0.55, 0.53, 0.5, 1]; ACCENT=[0.10,0.14,0.18,1]; TEXTURE="stone"
ANCHOR=(-114.40545046,42.935924719999996)
FOOTPRINTS=[
 {'gersId': 'fb3920e8-2501-48d5-af79-51ddc819f220', 'version': 2, 'outline': [[-114.4052603, 42.9359949], [-114.4054584, 42.9360667], [-114.4055755, 42.9358937], [-114.4055674, 42.9358662], [-114.4053907, 42.9358021], [-114.4052603, 42.9359949]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000060000007fb7e5c8ef995cc0845c4eaece774540ddf8c907f3995cc0f4af9b08d1774540c423f1f2f4995cc02704615dcb774540b8d4f7d0f4995cc04537b176ca77454090a6d5ebf1995cc09983fb5cc87745407fb7e5c8ef995cc0845c4eaece774540",-114.40545046,42.935924719999996)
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
    s.roof_gable(U0,U1,V0,V1,EAVE,TOTAL-1.3,axis='u',over=0.2)  # shallow gable behind false front
    s.box(U0-0.35,U0+0.05,V0,V1,0,TOTAL,mat='trim')  # false front, metal siding
    return s
def openings(s):
    door(s,U0-0.4,CV,1.9,0.1,2.9,face='W')
    for dv in (-3.55,3.55):  # double display windows: paired tall panes, not strips
     for off in (-0.78,0.78): sash(s,U0-0.4,CV+dv+off,1.35,0.65,3.05,face='W')
     for off in (-1.15,-0.4,0.4,1.15): sash(s,U0-0.4,CV+dv+off,0.6,3.35,4.25,face='W',bar=False)  # mezzanine small panes
    door(s,CU+4,V1,1.0,0.1,2.4)  # left-wall door (documented single door)
    door(s,U1,CV,1.8,0.1,2.7,face='E')  # rear double door
    return s
def features(s):
    for dv in (-5.5,-1.55,1.55,5.5): s.box(U0-0.55,U0-0.2,CV+dv-0.3,CV+dv+0.3,0,4.45,mat='wall')  # dressed stone columns to mezzanine
    for dv in (-4.6,-3.55,-2.5,2.5,3.55,4.6): s.box(U0-0.42,U0-0.34,CV+dv-0.06,CV+dv+0.06,4.45,6.25,mat='roof')  # decorative metal siding ribs
    s.box(U0-0.55,U0-0.15,V0,V1,TOTAL-0.45,TOTAL-0.1,mat='roof')  # cornice
    s.band(U0,U1,V0,V1,0,0.9,mat='trim',off=0.05)  # stone facade base level
    return s
def build():
    return features(openings(massing()))
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.3m/total 6.7m from nomination stories/dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
