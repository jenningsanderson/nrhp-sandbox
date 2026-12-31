#!/usr/bin/env python3
"""Texarkana Union Station (78000611), State Line and Front St., Texarkana.
Evidence: 1928-30 Renaissance Revival three-story brick/terra-cotta union station, symmetrical five-bay plan, central bay projecting with three tall Roman arches between coupled pilasters, stone frieze inscribed Union Station, dentil cornice, clock centered in parapet, side wings stepping down/back, 1/1 windows with transoms, stone story line at first level, entrance canopy. Section 7 read; photo sheet in Text PDF viewed (Photos PDF placeholder).
MATCH: score 115.0 point-in-footprint dist 0.0m area 2137.9m2 name-sim 1.00 'Texarkana Union Station', margin 100 over Bi-State Justice Center; identity high. Wedge/long footprint modelled as stepped central block + wings within outline extents.
Frame: u width 119.1m at 25deg, v depth 25.3m, front facade at +v (U0..U1 x V0..V1 extents from footprint outline in metres, offset from vertex-mean anchor).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="78000611"; NAME="Texarkana Union Station"; GERS="a8e3f48f-86e4-48e6-858a-3e8c0ef09139"
ANG=25; EAVE=13.0; TOTAL=14.2; W=119.1; D=25.3
U0=-50.4; U1=68.7; V0=-15.6; V1=9.7
WALL=[0.58, 0.42, 0.34, 1]; ROOF=[0.4, 0.38, 0.36, 1]; ACCENT=[0.85, 0.82, 0.76, 1]; TEXTURE="brick"
ANCHOR=(-94.04292155,33.41999325)
FOOTPRINTS=[
 {'gersId': 'a8e3f48f-86e4-48e6-858a-3e8c0ef09139', 'version': 3, 'outline': [[-94.0428895, 33.4200283], [-94.0429255, 33.420088], [-94.0431827, 33.41998], [-94.0431485, 33.4199232], [-94.0434177, 33.4198101], [-94.0433367, 33.4196757], [-94.0421963, 33.4201546], [-94.0422755, 33.4202861], [-94.0428895, 33.4200283]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000e0f599b3be8257c07ef2c17cc3b5404086aa984abf8257c095b88e71c5b5404031105f81c38257c0af7c96e7c1b54040c617edf1c28257c0746a1d0bc0b540405364085bc78257c0e7035d56bcb54040dc4d4b07c68257c08436efeeb7b54040c8201c58b38257c0c9213da0c7b54040037b4ca4b48257c0503b57efcbb54040e0f599b3be8257c07ef2c17cc3b54040",-94.04292155,33.41999325)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); B=((U1,V0),(U0,V0)); L=((U0,V0),(U0,V1)); R=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)

    s.walls(-16,16,-13,9.7,0,13.0)  # central projecting bay block
    s.walls(-38,-16,-14,7.5,0,10.5); s.walls(16,38,-14,7.5,0,10.5)
    s.walls(-50,-38,-14,5.5,0,8.0); s.walls(38,62,-14,5.5,0,8.0)
    for a,b,h in ((-16,16,13.0),(-38,-16,10.5),(16,38,10.5),(-50,-38,8.0),(38,62,8.0)):
        s.box(a,b,-14,9.7,h,h+0.35,mat='roof')
# STAGE2
    for u in (-9,0,9): s.win(F,(u-U0)/(U1-U0),5.2,4.6,11.6,'arch')
    for u in (-9,0,9): s.win(F,(u-U0)/(U1-U0),3.4,0.2,4.2,'door')
    for seg in (L,R):
        for t in (0.25,0.5,0.75):
            s.win(seg,t,1.4,1.2,3.8); s.win(seg,t,1.4,5.0,7.4)
    for u in (-44,-32,-26,-20,20,26,32,44,54):
        t=(u-U0)/(U1-U0); s.win(F,t,1.5,1.2,3.9); s.win(F,t,1.5,5.2,7.8)
        if abs(u)<38: s.win(F,t,1.4,8.6,10.1)
    for t in (0.15,0.3,0.45,0.6,0.75,0.9):
        s.win(B,t,1.6,1.2,3.9); s.win(B,t,1.6,5.2,7.8); s.win(B,t,1.5,9.0,11.4)
# STAGE3
    s.band(-16,16,-13,9.7,12.2,13.05,mat='trim',off=0.18)  # frieze/cornice
    s.box(-15,15,9.7,9.95,11.3,12.15,mat='trim')  # inscription frieze, lettering not modelled
    s.win(F,0.5,2.2,12.9,14.9,'disc')  # parapet clock
    s.box(-2.2,2.2,9.55,9.9,12.7,14.4,mat='wall')
    for u in (-14.5,-4.5,4.5,14.5): s.box(u-0.45,u+0.45,9.7,10.15,4.4,12.2,mat='trim')  # coupled pilasters
    s.band(U0+8,U1-8,V0,V1-2,4.25,4.6,mat='trim',off=0.12)  # stone story line
    s.box(-16,16,9.7,12.6,4.35,4.6,mat='accent')  # entrance canopy
    for u in (-14,-7,0,7,14): s.column(u,12.3,0,4.35,0.09,mat='accent')
    s.steps(F,0.5,w=10,top=0.4,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 13.0m/total 14.2m from nomination form, storey count and photo proportion; Overture height 6.60m.",photo_credit="NRHP nomination Text PDF photo sheets / Section 7")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
