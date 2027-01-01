#!/usr/bin/env python3
"""Norton--Johnson Buick Company (98000668), 117-125 NW 13th St., Oklahoma City.
Evidence read/viewed: NPS nomination Section 7 text + Photos PDF first photo viewed (cache-ok7-6). Three-story Art Deco Norton-Johnson Buick, c.125x160 ft, buff brick with contrasting veneer/cast stone/granite, large industrial steel multipane windows with hopper panels, ground showroom/service openings, awnings, penthouse stair tower NE, one-story 1955 service wing north-west.
MATCH: chosen GERS 39ba4ca3-5388-4de8-b995-a73e7d1e405b v2 score 90.0 dist 0.0 m area 1857.6 m2 name=None. 
Frame: u at -180 deg, front facade at +v (-90 deg math), modelled 39.1 x 49.0 m within footprint extents, centre offset (-3.8,4.9) m from anchor. Anchor = footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="98000668"; NAME="Norton--Johnson Buick Company"; GERS="39ba4ca3-5388-4de8-b995-a73e7d1e405b"
ANG=-180; EAVE=13; TOTAL=14.6; W=39.12; D=48.99; UC=-3.76; VC=4.90
U0=UC-W/2; U1=UC+W/2; V0=VC-D/2; V1=VC+D/2
WALL=[0.72, 0.58, 0.42, 1]; ROOF=[0.35, 0.35, 0.36, 1]; ACCENT=[0.16, 0.18, 0.22, 1]; TEXTURE="brick"
ANCHOR=(-97.51509800,35.48277060)
FOOTPRINTS=[
 {'gersId': '39ba4ca3-5388-4de8-b995-a73e7d1e405b', 'version': 2, 'outline': [[-97.515264, 35.4829479], [-97.5152723, 35.48251], [-97.514849, 35.4825047], [-97.5148407, 35.4829425], [-97.515264, 35.4829479]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000009833db15fa6058c000169e3cd1bd41403942ab38fa6058c019ff3ee3c2bd414036583849f36058c04955c9b6c2bd414095496826f36058c09bac510fd1bd41409833db15fa6058c000169e3cd1bd4140",-97.51509800,35.48277060)
T,_th=uv_transform(ANG)
_thd=math.radians(ANG); UVPTS=[(x*math.cos(_thd)+y*math.sin(_thd),-x*math.sin(_thd)+y*math.cos(_thd)) for x,y in PTS]
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint-rooted massing 39.1 x 49.0 m, eave 13 m
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.box(U0,U1,V0,V1,EAVE,TOTAL,mat='roof')
    # Stage 2: openings / bay rhythm from nomination + photo
    for i in range(10):
        t=(i+0.5)/10
        if abs(t-0.5)>0.01 or 3>2: s.win(F,t,1.5,0.35,3.40,'rect')
        for fl in range(1,3): s.win(F,t,1.23,fl*4.33+0.55,fl*4.33+3.88,'rect')
    for i in range(8):
        t=(i+0.5)/8
        for fl in range(3): s.win(Lf,t,1.20,fl*4.33+0.55,fl*4.33+3.88,'rect'); s.win(Rt,t,1.20,fl*4.33+0.55,fl*4.33+3.88,'rect')
    for i in range(5): s.win(Bk,(i+0.5)/5,1.20,4.33+0.55,4.33+3.88,'rect')
    s.win(F,0.5,1.9,0.05,2.9,'door')
    # Stage 3: materials/refinement - documented identity features
    s.band(U0,U1,V0,V1,EAVE-0.55,EAVE-0.05,mat='trim',off=0.14)
    s.box(U0+W*0.12,U1-W*0.12,V1,V1+0.18,13.2,14.3,mat='accent')  # documented sign band, lettering not modelled
    for i in range(10): s.box(U0+W*i/10+0.3,U0+W*(i+1)/10-0.3,V1,V1+1.0,3.1,3.32,mat='accent')
    s.box(U1-7,U1-2,V0+1,V0+6,EAVE,TOTAL+1.6,mat='wall')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 13 m/total 14.6 m from 3 documented floor(s)/photo proportion; Overture height not relied on.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
