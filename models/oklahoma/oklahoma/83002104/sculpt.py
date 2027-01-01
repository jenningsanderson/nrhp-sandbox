#!/usr/bin/env python3
"""Miller-Jackson Building (83002104), 121 E. California Ave., Oklahoma City.
Evidence read/viewed: NPS nomination Section 7 text + Photos PDF first photo viewed (cache-ok7-6). Three-story red-brick Miller-Jackson in three sections, asymmetrical south facade, central five bays plus east/west additions, ground basement vents/large casements/central door, pilasters ground to roof, floors 2-3 two double-sash per bay, large MILLER JACKSON graphic sign between floors, corbelled/dentil roofline.
MATCH: chosen GERS 3a5c8b5a-523a-4132-81e9-16112666c629 v2 score 54.2 dist 10.8 m area 833.2 m2 name='Miller Jackson Building'. Rejected point-in Hooters segment east; chose named Miller Jackson footprint 10.8 m west, score 54.2.
Frame: u at -180 deg, front facade at +v (-90 deg math), modelled 23.7 x 37.0 m within footprint extents, centre offset (-2.3,-3.7) m from anchor. Anchor = footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="83002104"; NAME="Miller-Jackson Building"; GERS="3a5c8b5a-523a-4132-81e9-16112666c629"
ANG=-180; EAVE=12; TOTAL=12.8; W=23.69; D=36.95; UC=-2.31; VC=-3.68
U0=UC-W/2; U1=UC+W/2; V0=VC-D/2; V1=VC+D/2
WALL=[0.48, 0.22, 0.17, 1]; ROOF=[0.35, 0.35, 0.36, 1]; ACCENT=[0.88, 0.85, 0.78, 1]; TEXTURE="brick"
ANCHOR=(-97.51001918,35.46561616)
FOOTPRINTS=[
 {'gersId': '3a5c8b5a-523a-4132-81e9-16112666c629', 'version': 2, 'outline': [[-97.5101243, 35.4654829], [-97.5098737, 35.4654823], [-97.509863, 35.4658166], [-97.5101106, 35.4658161], [-97.5101243, 35.4654829]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000465964e0a56058c0722c94f194bb4140cba54cc5a16058c0f5ae8bec94bb4140309c6b98a16058c08a77dbe09fbb4140f315eea6a56058c0a2b9a9dc9fbb4140465964e0a56058c0722c94f194bb4140",-97.51001918,35.46561616)
T,_th=uv_transform(ANG)
_thd=math.radians(ANG); UVPTS=[(x*math.cos(_thd)+y*math.sin(_thd),-x*math.sin(_thd)+y*math.cos(_thd)) for x,y in PTS]
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint-rooted massing 23.7 x 37.0 m, eave 12 m
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.box(U0,U1,V0,V1,EAVE,TOTAL,mat='roof')
    # Stage 2: openings / bay rhythm from nomination + photo
    for i in range(10):
        t=(i+0.5)/10
        if abs(t-0.5)>0.01 or 3>2: s.win(F,t,1.0,0.35,3.40,'rect')
        for fl in range(1,3): s.win(F,t,0.82,fl*4.00+0.55,fl*4.00+3.55,'rect')
    for i in range(7):
        t=(i+0.5)/7
        for fl in range(3): s.win(Lf,t,0.80,fl*4.00+0.55,fl*4.00+3.55,'rect'); s.win(Rt,t,0.80,fl*4.00+0.55,fl*4.00+3.55,'rect')
    for i in range(5): s.win(Bk,(i+0.5)/5,0.80,4.00+0.55,4.00+3.55,'rect')
    s.win(F,0.5,1.9,0.05,2.9,'door')
    # Stage 3: materials/refinement - documented identity features
    s.band(U0,U1,V0,V1,EAVE-0.55,EAVE-0.05,mat='trim',off=0.14)
    s.box(U0+W*0.12,U1-W*0.12,V1,V1+0.18,10.4,11.5,mat='accent')  # documented sign band, lettering not modelled
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 12 m/total 12.8 m from 3 documented floor(s)/photo proportion; Overture height not relied on.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
