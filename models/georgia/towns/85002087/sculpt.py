#!/usr/bin/env python3
"""Towns County Jail (85002087), Courthouse Square, Hiawassee.
Evidence: 1935-36 FERA two-story rock (stone) jail with raised mortar, one-story Craftsman porch across front facade with square rock columns and exposed rafter ends, end chimney + two interior chimneys, 6/6 first-floor windows, barred 4/4 second-floor windows, central hall, three entrances from porch, hipped asphalt-shingle roof, one-story concrete-block rear addition (fire truck). Photo 1 viewed (front facing south camera, stone chimneys, porch). Adjacent to 1970s courthouse.
MATCH: REJECTED nearest 1068.1m2 at 22.4m (1970s courthouse, too large), library 833.6m2 named, and 553.5m2 at 29.6m (too large for jail); chosen candidate 3: 147.7m2, 10.9x14.2m, 34.0m - only footprint fitting two-story stone jail+porch/rear addition by size/form. Score 6.0, identity_held reassignment by size convergence. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at -49deg, main rect U-5.4..5.5 x V-7.1..7.1 m about anchor.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="85002087"; NAME="Towns County Jail"; GERS="2fa577d7-e6e4-4096-b8ec-08c1ec734091"
ANG=-49; EAVE=6.3; TOTAL=8.4
U0,U1,V0,V1=-5.4,5.5,-7.1,7.1
WALL=[0.52, 0.47, 0.42, 1]; ROOF=[0.3, 0.29, 0.28, 1]; ACCENT=[0.38, 0.34, 0.3, 1]; TEXTURE="ashlar"
ANCHOR=(-83.75700395,34.94675222)
FOOTPRINTS=[
 {'gersId': '2fa577d7-e6e4-4096-b8ec-08c1ec734091', 'version': 1, 'outline': [[-83.7569836, 34.946828], [-83.7571004, 34.9467482], [-83.7570261, 34.9466757], [-83.7569057, 34.946757], [-83.7569836, 34.946828]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000ef66576b72f054c0f277efa83179414077723c5574f054c00046860b2f794140fb6d991d73f054c07eb559ab2c794140fce99a2471f054c0292158552f794140ef66576b72f054c0f277efa831794140",-83.75700395,34.94675222)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_hip(U0,U1,V0,V1,EAVE,TOTAL,4)
    # rear concrete-block addition (one story, -v)
    s.walls(-4.8,4.8,V0-3.6,V0,0,3.2)
    s.roof_shed_v(-4.8,4.8,V0-3.6,V0,3.0,3.6,over=0.2)
    # Stage 2: openings/features
    for t in (0.20,0.50,0.80): s.win(F,t,1.15,0.3,2.9,'door')  # three porch entrances
    for t in (0.35,0.65): s.win(F,t,0.95,1.2,2.9)
    for t in (0.25,0.5,0.75): s.win(F,t,0.95,4.1,6.0)  # barred 4/4 upper
    for _seg in (F,Lf,Rt):  # stage-5 jail bars on all upper windows
        for t in ((0.25,0.5,0.75) if _seg is F else (0.20,0.45,0.70,0.90)):
            _x=_seg[0][0]+t*(_seg[1][0]-_seg[0][0]); _y=_seg[0][1]+t*(_seg[1][1]-_seg[0][1])
            for _d in (-0.28,0,0.28): s.box(_x+_d-0.045,_x+_d+0.045,_y-0.16,_y+0.16,4.15,5.95,mat='accent')
    for t in (0.20,0.45,0.70,0.90):
        s.win(Lf,t,0.95,1.2,2.9); s.win(Lf,t,0.85,4.2,5.9)
        s.win(Rt,t,0.95,1.2,2.9); s.win(Rt,t,0.85,4.2,5.9)
    s.win(((-4.8,V0-3.6),(4.8,V0-3.6)),0.5,3.4,0.2,2.9,'door')  # fire-truck opening
    # Stage 3: materials/refinement
    # Craftsman front porch: square rock columns, exposed rafter ends
    s.box(U0,U1,V1,V1+2.4,0,0.4,mat='accent')
    s.roof_shed_v(U0,U1,V1,V1+2.6,3.75,3.35,over=0.3)
    for u in (-4.9,-1.7,1.7,4.9):
        s.box(u-0.32,u+0.32,V1+1.95,V1+2.6,0.4,3.4,mat='wall')
    s.brackets(((U0,V1+2.55),(U1,V1+2.55)),3.35,n=9)
    s.chimney(0,V1-0.7,7.2,9.3,1.0)       # end chimney (front gable end of hip)
    s.chimney(-2.2,-2.5,7.4,9.1,0.9)      # interior chimneys
    s.chimney(2.2,2.0,7.4,9.1,0.9)
    s.steps(((U0,V1+2.4),(U1,V1+2.4)),0.5,w=2.2,top=0.4,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.3m/total 8.4m from nomination stories/form + photo proportion; Overture height None checked.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
