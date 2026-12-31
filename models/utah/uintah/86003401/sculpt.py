#!/usr/bin/env python3
"""Quarry Visitor Center (US 40, Dinosaur National Monument).
Evidence: Quarry Visitor Center / Exhibit Hall (1958, Mission 66): massive concrete-block/steel/glass shed over fossil bed, rectangular footprint ~180x80 ft oriented E-W, two-story concrete-block cylinder 40 ft diameter x 24 ft high at southeast corner (lobby/offices), single-story service/lab wing behind cylinder, concrete S-curve ramp to second-story entrance, butterfly steel-frame roof, glazed curtain walls, ceiling ~38 ft south to ~70 ft north against rock wall (north).
MATCH: Score 133.8, point-in + polygon overlap 1.00, named Quarry Exhibit Hall, 1500 m2; duplicate claim by Douglass Workshop record rejected there.
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean,
never the NRHP point. No procedural generator; explicit dimensions
from evidence above. Unseen elevations follow documented bay rhythm;
gaps/inference labelled in Evidence.
Stage 5 fix round (judge HELD): see README stage-5 note."""
import math, sys
from pathlib import Path
REF="86003401"; NAME='Quarry Visitor Center'; GERS="1aa9caac-40f8-4418-8a13-712f82e0f2e8"
ANG=0; EAVE=11.6; TOTAL=19.5
WALL=[0.72, 0.68, 0.6, 1]; ROOF=[0.45, 0.47, 0.48, 1]; ACCENT=[0.42, 0.52, 0.56, 1]; TEXTURE="ashlar"
ANCHOR=(-109.30113525, 40.440522816666665)
FOOTPRINTS=[
 {'gersId': '1aa9caac-40f8-4418-8a13-712f82e0f2e8', 'version': 3, 'outline': [[-109.3008646, 40.4406004], [-109.3015872, 40.4407097], [-109.3016429, 40.4404966], [-109.3009203, 40.4403872], [-109.3009026, 40.4404548], [-109.3008939, 40.4404882], [-109.3008646, 40.4406004]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000070000008b61985d41535bc0614d0a98653844401a3966344d535bc0d643ea2c6938444085a4051e4e535bc0e67f4d3162384440f6cc374742535bc0dcc9969b5e3844400292fafc41535bc0e0aea8d26038444038047dd841535bc00fa3d6ea613844408b61985d41535bc0614d0a9865384440",-109.30113525,40.440522816666665)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)
    s.walls(-30.0,16.0,-6.0,13.0,0,11.6,mat='accent')  # glazed shed south/east/west (accent=glass palette)
    s.seg((-30.0,13.0),(16.0,13.0),0,19.0,mat='wall')  # north rock-side wall
    s.roof_shed_v(-30.0,16.0,-6.0,3.5,11.6,9.7,over=0.7)  # butterfly south plane falling to valley
    s.roof_shed_v(-30.0,16.0,3.5,13.0,9.7,19.5,over=0.7)  # butterfly north plane rising to rock wall
    s.box(-30.6,16.6,3.3,3.7,9.55,9.9,mat='trim')  # butterfly valley beam
    s.cyl(13.0,-9.0,6.1,0,7.3,seg=20)  # SE concrete-block cylinder
    s.cyl(13.0,-9.0,6.5,7.3,7.7,mat='roof',seg=20)
    s.walls(-30.0,7.0,-11.0,-6.0,0,3.6); s.box(-30.0,7.0,-11.0,-6.0,3.6,3.9,mat='roof')  # service/lab wing
    for u in range(-29,17,3): s.column(u,-6.25,0,11.6,0.17,mat='trim')  # curtain-wall vertical mullions south
    for h in (2.9,5.8,8.7): s.box(-30.0,16.0,-6.42,-6.18,h,h+0.22,mat='trim')  # curtain-wall horizontal rails (grid, not solid glass)
    for u in range(-28,17,8): s.column(u,12.8,0,18.6,0.28,mat='trim')  # north steel Y-frame columns
    W((16.0,-6.0),(16.0,13.0),[0.25,0.5,0.75],3.0,1.0,10.5)  # east glazing
    for a in (0.15,0.35,0.55,0.75): W((19.1,-13.0),(19.1,-5.0),[a],0.7,1.2,6.6)  # cylinder narrow windows approx
    s.box(-24.0,-14.0,-14.2,-11.6,0.1,0.5,mat='trim'); s.box(-14.0,-4.0,-16.2,-13.6,0.85,1.3,mat='trim'); s.box(-4.0,6.0,-15.2,-12.6,1.6,2.05,mat='trim'); s.box(6.0,13.5,-13.2,-10.8,2.35,2.85,mat='trim')  # S-curve ramp, plan-offset flights to 2nd-story entrance
    for u in (-20,-8,4): s.box(u-0.8,u+0.8,-14.6,-13.4,0,2.2,mat='trim')  # ramp piers
    s.band(-30.0,16.0,-6.0,13.0,11.2,11.65,mat='trim',off=0.15)  # roof edge beam
    for a in range(0,7):
        import math as _m; _u=13.0+6.25*_m.sin(_m.radians(-70+a*23)); _v=-9.0-6.25*_m.cos(_m.radians(-70+a*23)); s.box(_u-0.16,_u+0.16,_v-0.16,_v+0.16,0.4,7.1,mat='trim')  # cylinder vertical fins/slit rhythm (12.2 m dia x 7.3 m)
    s.rail(((-24.0,-14.2),(13.5,-13.2)),2.85,3.75,n=18)  # ramp edge rail suggestion
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'South eave 11.6 m (38 ft), north roof 19.5 m toward 70 ft ceiling; cylinder 7.3 m (24 ft). Overture height 4.0 m ML rejected.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
