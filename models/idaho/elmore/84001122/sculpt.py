#!/usr/bin/env python3
"""Glenns Ferry School (84001122), Cleveland St., Glenns Ferry, Idaho.
Evidence read/viewed: NPS nomination Section 7 + photos (see README).
1909 Glenns Ferry School: rectangular native-stone 2.5 stories on raised basement, ten bays front (northwest), eleven rear, six each side, rusticated random-course stone, outset centered front tower above hipped main roof with two-tiered pyramidal tower roof, 1/1 sash in white frames, continuous lighter stone lintel/sill bands, Romanesque-arch double-door entry in light stone through tower, rear centered double doors, modillions, finials, tower corner piers; contributory one-story brick lavatory behind with pyramidal roof. Photo viewed from northwest.
MATCH: Top candidate score 131.3 point-in, named Glenns Ferry Historical Museum (school now museum), 504 m2 29.5x17.2 m; decisive. Second candidate 3af1e691 80 m2 south is consistent with lavatory but not separately footprinted in model; lavatory modelled generically behind main block and flagged.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -162deg.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="84001122"; NAME='Glenns Ferry School'; GERS="e4d0c702-7e9b-4ca6-9b3f-0c3761de7a6d"
ANG=-162; EAVE=9.0; TOTAL=15.4; W=29.4; D=17.2
WALL=[0.48, 0.4, 0.34, 1]; ROOF=[0.34, 0.32, 0.3, 1]; ACCENT=[0.84, 0.8, 0.72, 1]; TEXTURE="stone"
ANCHOR=(-115.3004850,42.9503323)
FOOTPRINTS=[
 {'gersId': 'e4d0c702-7e9b-4ca6-9b3f-0c3761de7a6d', 'version': 2, 'outline': [[-115.3003739, 42.9504244], [-115.3007159, 42.9503419], [-115.3006529, 42.9501947], [-115.3003082, 42.9502762], [-115.3003739, 42.9504244]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000009b44735339d35cc004a9b981a7794540c8f8e6ed3ed35cc05e42aacda4794540a53ca9e53dd35cc090aadcfa9f7945401f6ee23f38d35cc0659588a6a27945409b44735339d35cc004a9b981a7794540",-115.3004850,42.9503323)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_hip(-W2,W2,-D2,D2,EAVE,11.9,5.2,over=0.5)
    s.walls(-2.7,2.7,-D2-1.5,-D2+1.2,0,11.6)
    s.walls(4.0,10.5,D2+3.5,D2+9.0,0,3.1)
    s.pyramid(7.25,D2+6.25,3.6,3.1,3.1,5.0)
    # openings/features
    F=((-W2,-D2),(W2,-D2)); B=((W2,D2),(-W2,D2))
    s.win(((-2.7,-D2-1.5),(2.7,-D2-1.5)),0.5,2.0,0.35,3.3,'arch')
    for i in range(10):
        t=0.06+i*0.098
        if abs(t-0.5)>0.07:
            for h0 in (2.1,5.3): s.win(F,t,1.05,h0,h0+2.15,'rect')
            s.win(F,t,0.9,0.45,1.55,'rect')
    for i in range(11):
        t=0.05+i*0.09
        for h0 in (2.1,5.3): s.win(B,t,1.0,h0,h0+2.15,'rect')
    s.win(B,0.5,1.9,0.35,3.1,'door')
    for seg in (((W2,-D2),(W2,D2)),((-W2,D2),(-W2,-D2))):
        for i in range(6):
            t=0.10+i*0.16
            for h0 in (2.1,5.3): s.win(seg,t,1.0,h0,h0+2.15,'rect')
    for h0 in (4.4,7.6,9.9): s.win(((-2.7,-D2-1.5),(2.7,-D2-1.5)),0.5,1.0,h0,h0+1.7,'rect')
    # refinement
    for h0 in (1.85,4.15,5.05,7.55): s.band(-W2,W2,-D2,D2,h0,h0+0.24,mat='accent',off=0.07)
    s.pyramid(0,-D2-0.15,3.25,1.95,11.6,13.5)
    s.walls(-1.55,1.55,-D2-1.15,-D2+0.85,12.6,13.9)
    s.pyramid(0,-D2-0.15,2.0,1.35,13.9,15.4)
    for u in (-2.7,2.7):
        for v in (-D2-1.5,-D2+1.2): s.box(u-0.3,u+0.3,v-0.3,v+0.3,0,12.1,mat='wall')
    s.chimney(-6.5,2.0,10.2,12.6,0.8); s.chimney(-W2+0.6,0,7.5,11.4,0.8)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 9.0m/total 15.4m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
