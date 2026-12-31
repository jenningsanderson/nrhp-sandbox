#!/usr/bin/env python3
"""Ritchie Grocery Building (90000900), Jct. of Front and Olive Sts., Texarkana.
Evidence: 1905 two-story Romanesque Revival brick grocery/warehouse, roughly square plan, flat built-up roof behind brick parapet, dentillated metal cornice, east front central projecting bay with double-leaf cargo door + arched transom and three arched upper windows, paired arched windows symmetrically around it, south elevation four arched cargo entries + eleven arched upper windows, north compound arched windows, west blank, metal awning/loading dock south+east, three concrete chimneys, elevator penthouse. Section 7 read; photo sheets viewed are interior (exterior from text).
MATCH: score 39.0 dist 1.0m area 1164.8m2, margin 25.3; identity high. Footprint extents larger than square plan (awning/dock merged) - main block inset, flagged merged.
Frame: u width 38.7m at -60deg, v depth 31.0m, front facade at +v (U0..U1 x V0..V1 extents from footprint outline in metres, offset from vertex-mean anchor).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="90000900"; NAME="Ritchie Grocery Building"; GERS="2e49e6ce-995e-4a5d-a85e-7548c2d7f02b"
ANG=-60; EAVE=9.0; TOTAL=9.8; W=38.7; D=31.0
U0=-15.5; U1=23.2; V0=-12.8; V1=18.2
WALL=[0.55, 0.34, 0.27, 1]; ROOF=[0.34, 0.33, 0.32, 1]; ACCENT=[0.88, 0.84, 0.76, 1]; TEXTURE="brick"
ANCHOR=(-94.04173518,33.42112406)
FOOTPRINTS=[
 {'gersId': '2e49e6ce-995e-4a5d-a85e-7548c2d7f02b', 'version': 3, 'outline': [[-94.0414446, 33.4210233], [-94.0416461, 33.4213236], [-94.0419198, 33.4211957], [-94.0419332, 33.4211888], [-94.0417322, 33.4208889], [-94.0414446, 33.4210233]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000600000022664007a78257c0502d6c17e4b5404061606754aa8257c0398485eeedb54040838362d0ae8257c0a05b9ebde9b5404077a79608af8257c083b8bc83e9b540402b8c88bdab8257c0ed5ffeafdfb5404022664007a78257c0502d6c17e4b54040",-94.04173518,33.42112406)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); B=((U1,V0),(U0,V0)); L=((U0,V0),(U0,V1)); R=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)

    s.walls(-13,15,-12,13,0,9.0)
    s.box(-13,15,-12,13,9.0,9.35,mat='roof')
    s.walls(-3,5,13,15.2,0,9.0)  # central projecting front bay
    s.box(-3,5,13,15.2,9.0,9.35,mat='roof')
# STAGE2
    s.win(F,0.52,3.2,0.2,4.6,'arch')
    for u in (-1.5,1.0,3.5): s.win((( -3,15.2),(5,15.2)),(u+3)/8,1.5,5.6,8.4,'arch')
    for u in (-11,-8.5,-6,8,10.5,13):
        t=(u-U0)/(U1-U0); s.win(F,t,1.6,5.6,8.4,'arch')
    for u in (-10.5,-6.5,9.5): s.win(F,(u-U0)/(U1-U0),2.4,0.2,4.4,'arch')
    for u in (-8,11.5): s.win(F,(u-U0)/(U1-U0),1.5,1.4,4.4,'arch')
    for t in (0.12,0.3,0.48,0.66,0.84):  # south side (R)
        s.win(R,t,2.2,0.2,4.4,'arch'); s.win(R,t,1.5,5.6,8.4,'arch')
    for t in (0.2,0.38,0.56,0.74,0.9): s.win(R,t,1.3,5.6,8.4,'arch')
    for t in (0.18,0.38,0.58,0.78):  # north side (L)
        s.win(L,t,1.8,1.2,4.6,'arch'); s.win(L,t,1.5,5.6,8.4,'arch')
    # west (B) blank per nomination
# STAGE3
    s.band(-13,15,-12,13,8.55,9.15,mat='trim',off=0.16)  # dentillated cornice/parapet
    s.box(-13,15,13,16.8,3.9,4.15,mat='accent')  # east metal awning
    s.box(15,17.8,-12,13,3.9,4.15,mat='accent')  # south awning (frame R side)
    s.box(-13,15,13,16.5,0,0.9,mat='trim')  # loading dock
    for u in (-12,-6,0,6,12): s.column(u,16.5,0.9,3.9,0.09,mat='accent')
    s.box(-4.5,6.5,15.2,15.55,4.7,5.5,mat='trim')  # cargo-entry pediment band
    for v in (-8,-2,5): s.chimney(12.5,v,9.0,10.6,0.8)
    s.walls(6,11,-11,-6,9.0,11.2); s.roof_gable(6,11,-11,-6,11.2,12.4,axis='u',over=0.25)  # elevator penthouse
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 9.0m/total 9.8m from nomination form, storey count and photo proportion; Overture height 6.67m.",photo_credit="NRHP nomination Text PDF photo sheets / Section 7")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
