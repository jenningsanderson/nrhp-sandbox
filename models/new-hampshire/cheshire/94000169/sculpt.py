#!/usr/bin/env python3
"""Golden Rod Grange No. 114 (94000169), Swanzey (record: Swanzy), W side NH 302.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (photos 1 and 3 viewed:
east facade/south gable, west rear/north gable). 1915-16 rectangular two-story
balloon-frame hall, about 60x32 ft, brick-on-fieldstone foundation, clapboard
walls, low-pitched asphalt gable roof, ogee crown cornice over flat frieze.
East facade: central double door, shed hood, concrete steps, sign above, two
closely spaced 2/2 windows each side, kitchen window at south end, single
stairhall door at north end; five second-floor windows, flagpole at central one.
North end two windows/floor toward rear; south end central door flanked by
windows, three boarded/clapboarded former windows above. West rear: five
first-floor windows clustered centrally, five wider-spaced above (southernmost
to steel fire escape), 2x11 ft shed-roof privy projection at north end with two
small two-light windows. Single-flue brick kitchen chimney near south end.
MATCH: candidate 27d86236 score 30.8, dist 9.2 m, area 176.0 m2 vs nomination
60x32 ft = 178 m2; nearest by far (next 236 m), east facade to road. Nearest
<=25 m with size/address convergence: assumptive, identity_held flagged.
Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u along 16.8 m length at 83 deg (south -u to north +u), v across 10.6 m
(east facade -v, west rear +v). No procedural generator; explicit dimensions."""
import math, sys
from pathlib import Path
REF="94000169"; NAME="Golden Rod Grange No. 114"; GERS="27d86236-0d99-49ca-8b8d-b4040701f38b"
ANG=83.0; EAVE=6.7; TOTAL=8.4; W=16.8; D=10.6
WALL=[0.93,0.92,0.88,1]; ROOF=[0.35,0.34,0.33,1]; ACCENT=[0.25,0.28,0.30,1]; TEXTURE="clapboard"
ANCHOR=(-72.281796,42.8724645)
FOOTPRINTS=[
 {'gersId':'27d86236-0d99-49ca-8b8d-b4040701f38b','version':4,'outline':[[-72.281873,42.872395],[-72.281744,42.872383],[-72.281719,42.872534],[-72.281848,42.872546],[-72.281873,42.872395]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000007280d350a1252c0d218ada3aa6f45400876fc17081252c00e4b033faa6f45405bea20af071252c0f452b131af6f45405a9c31cc091252c0b8205b96af6f454007280d350a1252c0d218ada3aa6f4540",-72.281796,42.8724645)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=-8.4,8.4,-5.3,5.3
EAST=((U0,V0),(U1,V0)); WEST=((U1,V1),(U0,V1)); NORTH=((U1,V0),(U1,V1)); SOUTH=((U0,V1),(U0,V0))
def t_of(u): return (u-U0)/W
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis="u",over=0.35)
    s.walls(4.9,8.25,V1,6.05,0,3.0)  # privy projection, north end of west rear
    s.roof_shed_v(4.9,8.25,V1,6.05,3.35,3.05,over=0.15)
    # East facade: central double door, paired windows, end window/door; 5 above
    s.win(EAST,t_of(0),1.7,0.55,2.75,'door')
    for u in (-3.6,-2.3,2.3,3.6,-7.0): s.win(EAST,t_of(u),0.9,1.15,3.05)
    s.win(EAST,t_of(7.1),1.0,0.55,2.75,'door')
    for u in (-6.2,-3.1,0,3.1,6.2): s.win(EAST,t_of(u),0.9,4.15,6.05)
    # West rear: 5 clustered below, 5 wider above, southernmost upper is door
    for u in (-3.2,-1.6,0,1.6,3.2): s.win(WEST,1-t_of(u),0.9,1.15,3.05)
    for u in (-3.1,0,3.1,6.2): s.win(WEST,1-t_of(u),0.9,4.15,6.05)
    s.win(WEST,1-t_of(-6.2),0.95,4.05,6.05,'door')
    s.win(((4.9,6.05),(8.25,6.05)),0.28,0.55,1.7,2.35)
    s.win(((4.9,6.05),(8.25,6.05)),0.72,0.55,1.7,2.35)
    # North end: two windows/floor toward rear (+v); south end door+flanks, boarded above
    for v in (1.6,3.6):
        s.win(NORTH,(v-V0)/D,0.9,1.15,3.05); s.win(NORTH,(v-V0)/D,0.9,4.15,6.05)
    s.win(SOUTH,0.5,1.05,0.55,2.75,'door')
    for v in (-3.1,3.1): s.win(SOUTH,(V1-v)/D,0.9,1.15,3.05)
    for v in (-3.1,0,3.1): s.box(-8.48,-8.38,v-0.5,v+0.5,4.1,6.1,mat='trim')  # boarded casings
    s.band(U0,U1,V0,V1,0,0.55,mat='accent',off=0.07)       # brick foundation
    s.band(U0,U1,V0,V1,6.35,6.7,mat='trim',off=0.12)       # frieze + ogee crown
    s.box(-1.9,1.9,V0-0.12,V0-0.02,3.35,3.85,mat='accent') # GOLDEN ROD GRANGE sign board
    s.box(-1.25,1.25,V0-0.95,V0,2.9,3.05,mat='roof')       # shed hood, central door
    s.box(6.45,7.75,V0-0.8,V0,2.9,3.03,mat='roof')         # shed hood, north door
    s.steps(EAST,t_of(0),w=2.2,top=0.55,n=3)
    s.steps(EAST,t_of(7.1),w=1.4,top=0.55,n=3)
    s.box(-0.035,0.035,-7.3,V0,5.75,5.82,mat='trim')       # flagpole at central window
    s.chimney(-6.4,1.4,6.5,9.1,w=0.75,mat='accent')        # brick kitchen chimney
    # Steel fire escape: landing at southernmost upper rear door, stair south
    s.box(-7.1,-5.3,V1,6.25,4.0,4.12,mat='accent')
    for i in range(9):  # treads descend northward along rear wall
        s.box(-5.3+i*0.48,-4.82+i*0.48,5.75,6.2,3.7-i*0.42,3.82-i*0.42,mat='accent')
    s.rail(((-7.1,6.25),(-5.3,6.25)),4.12,5.05,n=7)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.7m/total 8.4m from two-story form, tall 2/2 sash and low-pitched gable in Section 7/photos; Overture ML height 3.6m rejected as implausible.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
