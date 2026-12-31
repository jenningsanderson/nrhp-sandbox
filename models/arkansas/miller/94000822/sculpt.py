#!/usr/bin/env python3
"""Neif, Charles J., House (94000822), 1410 Pecan St., Texarkana.
Evidence: by-1914 one-and-half-story Craftsman bungalow, square/rectangular plan, hipped composition roof exposed rafters, four hipped dormers (front 1 window, others 2), novelty siding, stuccoed brick foundation, recessed wraparound porch front+south on eight box columns, entry with transom + three 1/1 windows front, paired 1/1 north, enclosed glass sleeping porch east/rear + sun room south. Section 7 read; photo viewed.
MATCH: score 32.2 dist 7.8m area 234.4m2 TIED with 103.5m2 house south (same score/dist); chosen larger north footprint (square plan+porch, height 5.2m fits 1.5-story; south too small, height 7.1m). Identity_held tie - judge/coordinator verify.
Frame: u width 12.9m at 90deg, v depth 19.6m, front facade at +v (U0..U1 x V0..V1 extents from footprint outline in metres, offset from vertex-mean anchor).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="94000822"; NAME="Neif, Charles J., House"; GERS="840357fa-d794-48f0-9772-2438d71a0a03"
ANG=90; EAVE=3.7; TOTAL=6.9; W=12.9; D=19.6
U0=-5.0; U1=7.9; V0=-7.1; V1=12.5
WALL=[0.82, 0.79, 0.71, 1]; ROOF=[0.4, 0.37, 0.34, 1]; ACCENT=[0.93, 0.91, 0.86, 1]; TEXTURE="weatherboard"
ANCHOR=(-94.03702925,33.43685698)
FOOTPRINTS=[
 {'gersId': '840357fa-d794-48f0-9772-2438d71a0a03', 'version': 5, 'outline': [[-94.0371599, 33.4369282], [-94.0371635, 33.4368163], [-94.0369714, 33.4368118], [-94.0369708, 33.4368314], [-94.0369565, 33.4368309], [-94.0369534, 33.4369233], [-94.0371599, 33.4369282]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000700000040ceead3608257c09ed96443edb74040b74604e3608257c00b6eb598e9b74040ca784abd5d8257c0e2c0f572e9b740400c3ac6ba5d8257c0d66e6017eab74040fab7cb7e5d8257c0edb02e13eab74040771ecb715d8257c0212e4a1aedb7404040ceead3608257c09ed96443edb74040",-94.03702925,33.43685698)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); B=((U1,V0),(U0,V0)); L=((U0,V0),(U0,V1)); R=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)

    s.walls(U0,U1,V0,9.0,0,3.7)
    s.roof_hip(U0,U1,V0,9.0,3.7,6.9,4.6,over=0.75)
    s.box(U0,U1,9.0,V1,0,0.55,mat='trim')  # front porch deck
    s.box(U0-0.0,U0+2.6,V0,9.0,0,0.55,mat='trim')  # south wrap deck (frame -U side)
# STAGE2
    s.win(F,0.62,1.3,0.55,3.1,'door')
    for t in (0.18,0.36,0.5): s.win(F,t,1.1,1.1,3.0)
    for t in (0.25,0.45,0.68): s.win(R,t,1.15,1.1,3.1)
    for t in (0.3,0.55): s.win(L,t,1.2,1.1,3.0)
    for t in (0.2,0.35,0.5,0.65,0.8): s.win(B,t,1.3,1.0,3.2)  # sleeping porch glass
    s.dormer(1.4,10.6,'S',4.1,w=1.7,h=1.25,depth=1.7)  # front dormer, 1 window
    s.dormer(6.4,1.0,'E',4.1,w=2.6,h=1.25,depth=1.7)
    s.dormer(-3.6,1.0,'W',4.1,w=2.6,h=1.25,depth=1.7)
    s.dormer(1.4,-5.6,'N',4.1,w=2.6,h=1.25,depth=1.7)
# STAGE3
    s.roof_shed_v(U0-0.4,U1+0.4,8.8,V1+0.4,4.05,3.45,over=0.15)
    for u in (-4.4,-1.2,2.0,5.2,7.4): s.box(u-0.22,u+0.22,11.7,12.15,0.55,3.45,mat='trim')
    for v in (-4,0,4,8): s.box(U0-0.1,U0+0.35,v-0.22,v+0.22,0.55,3.45,mat='trim')
    s.brackets(F,3.65,n=10)  # exposed rafter tails
    s.band(U0,U1,V0,9.0,0,0.55,mat='accent',off=0.07)
    s.chimney(4.5,-2,5.2,7.4,0.75)
    s.steps(F,0.62,w=2.2,top=0.55,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.7m/total 6.9m from nomination form, storey count and photo proportion; Overture height 5.23m.",photo_credit="NRHP nomination Text PDF photo sheets / Section 7")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
