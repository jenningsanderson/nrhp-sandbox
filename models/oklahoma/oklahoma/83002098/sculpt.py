#!/usr/bin/env python3
"""Case, J. I., Plow Works Building (83002098), 2 E. California Ave., Oklahoma City.
Evidence read/viewed: NPS nomination Section 7 text + Photos PDF first photo viewed (cache-ok7-6). Three-story red-brick J.I. Case/Red Ball, south front three pilaster sections, little ornament except corbelled roofline bands, large casement windows, altered door/sign, other sides unfaced brick few windows.
MATCH: chosen GERS 8182a1de-f154-4b0a-9937-8e75c49b21ba v1 score 55.9 dist 5.5 m area 604.5 m2 name='J I Case Plow Works Building'. Rejected point-in Zios footprint east; chose named J I Case footprint 5.5 m west, score 55.9.
Frame: u at -180 deg, front facade at +v (-90 deg math), modelled 17.2 x 37.0 m within footprint extents, centre offset (-1.6,3.7) m from anchor. Anchor = footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="83002098"; NAME="Case, J. I., Plow Works Building"; GERS="8182a1de-f154-4b0a-9937-8e75c49b21ba"
ANG=-180; EAVE=12; TOTAL=12.8; W=17.19; D=37.00; UC=-1.58; VC=3.70
U0=UC-W/2; U1=UC+W/2; V0=VC-D/2; V1=VC+D/2
WALL=[0.48, 0.22, 0.17, 1]; ROOF=[0.35, 0.35, 0.36, 1]; ACCENT=[0.16, 0.18, 0.22, 1]; TEXTURE="brick"
ANCHOR=(-97.51191358,35.46507742)
FOOTPRINTS=[
 {'gersId': '8182a1de-f154-4b0a-9937-8e75c49b21ba', 'version': 1, 'outline': [[-97.5119831, 35.4652113], [-97.511991, 35.4648795], [-97.5118093, 35.4648766], [-97.5118014, 35.4652084], [-97.5119831, 35.4652113]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000b3a6c354c46058c0659d3b0b8cbb41402a36e675c46058c0598ae42b81bb41407952cb7bc16058c07cd6901381bb414002c3a85ac16058c089e9e7f28bbb4140b3a6c354c46058c0659d3b0b8cbb4140",-97.51191358,35.46507742)
T,_th=uv_transform(ANG)
_thd=math.radians(ANG); UVPTS=[(x*math.cos(_thd)+y*math.sin(_thd),-x*math.sin(_thd)+y*math.cos(_thd)) for x,y in PTS]
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint-rooted massing 17.2 x 37.0 m, eave 12 m
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.box(U0,U1,V0,V1,EAVE,TOTAL,mat='roof')
    # Stage 2: openings / bay rhythm from nomination + photo
    for i in range(3):
        t=(i+0.5)/3
        if abs(t-0.5)>0.01 or 3>2: s.win(F,t,1.5,0.35,3.40,'rect')
        for fl in range(1,3): s.win(F,t,1.23,fl*4.00+0.55,fl*4.00+3.55,'rect')
    for i in range(7):
        t=(i+0.5)/7
        for fl in range(3): s.win(Lf,t,1.20,fl*4.00+0.55,fl*4.00+3.55,'rect'); s.win(Rt,t,1.20,fl*4.00+0.55,fl*4.00+3.55,'rect')
    for i in range(2): s.win(Bk,(i+0.5)/2,1.20,4.00+0.55,4.00+3.55,'rect')
    s.win(F,0.5,1.9,0.05,2.9,'door')
    s.win(F,0.5,4.2,0.05,3.8,'door')
    # Stage 3: materials/refinement - documented identity features
    s.band(U0,U1,V0,V1,EAVE-0.55,EAVE-0.05,mat='trim',off=0.14)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 12 m/total 12.8 m from 3 documented floor(s)/photo proportion; Overture height not relied on.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
