#!/usr/bin/env python3
"""Wynn--Price House (90001950), Price St., Garland.
Evidence: Greek Revival plantation house: central two-story gable section with full-front two-story columned pedimented portico + balustraded balcony, flanked by single-story hyphens and single-story end-gable temples with columned porticos, moved-in rear section on east hyphen (modified E plan), weatherboard, asphalt shingle gables, three red brick chimneys, double-leaf entry with entablature, 6/6 and 9/6 sash. Section 7 read; photo viewed (tree-obscured).
MATCH: score 40.0 name-sim 1.00 'Wynn-Price House' dist 82.2m area 324.8m2 - exact-name match, NRHP point offset; rejected nearer unnamed 168m2. Identity high by name, distance flagged.
Frame: u width 31.0m at 175deg, v depth 15.6m, front facade at +v (U0..U1 x V0..V1 extents from footprint outline in metres, offset from vertex-mean anchor).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="90001950"; NAME="Wynn--Price House"; GERS="22fe028a-e259-4af0-8ca8-02bfde14cabb"
ANG=175; EAVE=7.4; TOTAL=9.8; W=31.0; D=15.6
U0=-16.8; U1=14.2; V0=-7.9; V1=7.7
WALL=[0.9, 0.88, 0.82, 1]; ROOF=[0.4, 0.38, 0.36, 1]; ACCENT=[0.95, 0.94, 0.9, 1]; TEXTURE="weatherboard"
ANCHOR=(-93.72262579,33.36310319)
FOOTPRINTS=[
 {'gersId': '22fe028a-e259-4af0-8ca8-02bfde14cabb', 'version': 5, 'outline': [[-93.7224602, 33.3630431], [-93.7224395, 33.3631544], [-93.7225641, 33.3631705], [-93.7225696, 33.3631412], [-93.722644, 33.3631509], [-93.7226482, 33.3631283], [-93.722698, 33.3631348], [-93.7226951, 33.3631503], [-93.7227669, 33.3631596], [-93.7227814, 33.3630818], [-93.7226608, 33.3630662], [-93.7226655, 33.3630411], [-93.7226261, 33.363036], [-93.7225863, 33.3630308], [-93.7225811, 33.3630588], [-93.7224602, 33.3630431]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000001000000058eab4c93c6e57c0ecc4403278ae4040ab75e2723c6e57c002b3e7d77bae4040e0b07e7d3e6e57c09d2ff65e7cae40405d4590943e6e57c044ea2c697bae4040a4a99ecc3f6e57c0a9818bba7bae4040d9603cde3f6e57c04460f6fc7aae40409db81caf406e57c00e057d337bae4040afdef2a2406e57c02c0483b57bae4040678819d0416e57c03e9d86037cae40400ecaea0c426e57c0ec62e47679ae40407a861513406e57c039a407f478ae4040a41ccc26406e57c04bcd792178ae40401baf8a813f6e57c0a5a2b1f677ae404069c29bda3e6e57c069b812cb77ae40404b4dccc43e6e57c03343f4b578ae404058eab4c93c6e57c0ecc4403278ae4040",-93.72262579,33.36310319)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); B=((U1,V0),(U0,V0)); L=((U0,V0),(U0,V1)); R=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)

    s.walls(-5,5,-6.5,4.5,0,7.4)  # central two-story
    s.roof_gable(-5,5,-6.5,4.5,7.4,9.8,axis='v',over=0.45)
    s.walls(-16,-11,-5,4.5,0,4.4); s.roof_gable(-16,-11,-5,4.5,4.4,6.8,axis='v',over=0.4)
    s.walls(11,16,-5,4.5,0,4.4); s.roof_gable(11,16,-5,4.5,4.4,6.8,axis='v',over=0.4)
    s.walls(-11,-5,-4,3.5,0,3.8); s.roof_gable(-11,-5,-4,3.5,3.8,5.4,axis='u',over=0.35)
    s.walls(5,11,-4,3.5,0,3.8); s.roof_gable(5,11,-4,3.5,3.8,5.4,axis='u',over=0.35)
    s.walls(5.5,10.5,-7.8,-4,0,3.8); s.roof_gable(5.5,10.5,-7.8,-4,3.8,5.6,axis='v',over=0.35)  # moved-in rear section
# STAGE2
    s.win(F,0.5,1.9,0.3,3.4,'door'); s.win(F,0.5,1.6,4.1,6.9,'door')
    for u in (-13.5,13.5): s.win(F,(u-U0)/(U1-U0),1.4,0.3,3.2,'door')
    for u in (-9.5,-7,7,9.5): s.win(F,(u-U0)/(U1-U0),1.2,1.1,3.2)
    for seg in (L,R):
        for t in (0.3,0.55,0.8): s.win(seg,t,1.1,1.1,3.2)
    for t in (0.3,0.5,0.7): s.win(B,t,1.1,1.1,3.4); s.win(B,t,1.1,4.4,6.8)
# STAGE3
    s.roof_gable(-5.4,5.4,4.5,7.6,7.4,9.8,axis='v',over=0.2)  # central portico pediment
    for u in (-4.8,-2.4,0,2.4,4.8): s.column(u,7.2,0,7.4,0.22,mat='trim')
    s.box(-5.4,5.4,4.5,7.6,3.75,3.95,mat='trim')
    s.rail(((-5.2,7.45),(5.2,7.45)),3.95,4.85,n=14)
    for cx in (-13.5,13.5):
        s.roof_gable(cx-2.7,cx+2.7,4.5,6.9,4.4,6.8,axis='v',over=0.18)
        for du in (-2.2,-0.75,0.75,2.2): s.column(cx+du,6.6,0,4.4,0.17,mat='trim')
    s.chimney(0,-6.2,8.6,10.6,0.85); s.chimney(-13.5,-4.8,5.8,7.6,0.8); s.chimney(13.5,-3.5,5.8,7.6,0.8)
    s.steps(F,0.5,w=3.2,top=0.4,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.4m/total 9.8m from nomination form, storey count and photo proportion; Overture height 5.62m.",photo_credit="NRHP nomination Text PDF photo sheets / Section 7")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
