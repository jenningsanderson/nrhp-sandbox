#!/usr/bin/env python3
"""Prescott, Benjamin Franklin, House (87002069), Prescott Rd., Epping.
Evidence read/viewed: NPS nomination Section 7 text + Photos PDF (text+photos). 1875 Second Empire, main block 2.5-story ~40x30ft 3x2 bays, connected ell 20x30ft 1.5-story centered rear north, granite/brick foundations slope exposed basement north/east, bellcast mansard asphalt both sections, 3 brick stove chimneys corbelled caps, south facade 3 bays center emphasized central gable dormer + porch bellcast roof, paneled corner boards/cornice/soffits, diagonal siting Prescott Rd; carriage barn secondary contributing. Photo south+west viewed (bay window west, porch columns, arched dormers, shutters).
MATCH: REJECTED top 12997e23 59.6m2 dist2.4 - ell/carriage-barn sized rectangle, too small for 40x30 main+ell. Reassigned 0c0227d9 222m2 dist18.5m score21.5: outline main 13.1x11.7m + centered north ell 8.3x8.6m exactly matches 40x30 + 20x30ft plan; rejected 99cd2ff7/8ddc7b5a north barn complexes (noncontributing replacements). Assumptive identity_held.
Frame: u width 13m at 2.2deg, v depth 20m. Anchor = footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="87002069"; NAME="Prescott, Benjamin Franklin, House"; GERS="0c0227d9-4222-4022-a3ab-a70e2dca6260"
ANG=2.2; EAVE=7; TOTAL=10.5; W=13; D=20
WALL=[0.9, 0.88, 0.8, 1]; ROOF=[0.3, 0.3, 0.32, 1]; ACCENT=[0.18, 0.2, 0.18, 1]; TEXTURE="clapboard"
ANCHOR=(-71.097788463, 43.050670675)
FOOTPRINTS=[{'gersId': '0c0227d9-4222-4022-a3ab-a70e2dca6260', 'version': 4, 'outline': [[-71.0978397, 43.0507545], [-71.0978357, 43.0506762], [-71.0978732, 43.0506752], [-71.0978677, 43.0505695], [-71.097707, 43.050574], [-71.0977125, 43.0506796], [-71.0977339, 43.0506791], [-71.097738, 43.0507573], [-71.0978397, 43.0507545]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000900000007f0710143c651c0facf9a1f7f86454067f8aaf042c651c0c0d7c68e7c864540e949f48d43c651c0f05b63867c8645406cb5e27643c651c06956b60f79864540c765dcd440c651c0920376357986454044faedeb40c651c085494cab7c864540790db04541c651c09d8b1aa77c864540e564e25641c651c042c417377f86454007f0710143c651c0facf9a1f7f864540",-71.097788463,43.050670675)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-6.9,6.2,-10.9,0.8,0,EAVE); s.roof_hip(-6.9,6.2,-10.9,0.8,EAVE,9.6,2.6,over=0.45)
    s.box(-4.6,3.9,-8.6,-1.5,9.55,TOTAL,mat='roof')
    s.walls(-3.8,4.5,0.8,9.4,0,5.6); s.roof_hip(-3.8,4.5,0.8,9.4,5.6,8.2,2.2,over=0.4); s.box(-2.2,2.9,2.6,7.6,8.15,8.6,mat='roof')
    for u in (-4.6,4.2):
     s.win(((-6.9,-10.9),(6.2,-10.9)),(u+6.9)/13.1,1.1,1.25,4.0,'rect'); s.win(((-6.9,-10.9),(6.2,-10.9)),(u+6.9)/13.1,1.1,4.6,6.7,'rect')
    s.win(((-6.9,-10.9),(6.2,-10.9)),0.5,1.25,0.8,3.8,'door'); s.win(((-6.9,-10.9),(6.2,-10.9)),0.5,1.0,4.6,6.7,'rect')
    s.dormer(-0.35,-10.2,'S',6.9,w=1.6,h=2.2,depth=1.5); s.dormer(-4.6,-10.2,'S',6.9,w=1.2,h=1.8,depth=1.3); s.dormer(4.2,-10.2,'S',6.9,w=1.2,h=1.8,depth=1.3)
    for v in (-8,-5,-2):
     s.win(((-6.9,-10.9),(-6.9,0.8)),(v+10.9)/11.7,1.05,1.25,4.0,'rect'); s.win(((-6.9,-10.9),(-6.9,0.8)),(v+10.9)/11.7,1.05,4.6,6.7,'rect')
     s.win(((6.2,0.8),(6.2,-10.9)),(0.8-v)/11.7,1.05,1.25,4.0,'rect')
    s.band(-6.9,6.2,-10.9,0.8,6.6,7.0,mat='trim',off=0.12); s.brackets(((-6.9,-11.3),(6.2,-11.3)),6.6,n=12)
    s.box(-2.4,1.7,-12.6,-10.9,3.95,4.25,mat='roof'); s.column(-2.1,-12.35,0.8,3.95,0.14); s.column(1.4,-12.35,0.8,3.95,0.14)
    s.steps(((-6.9,-10.9),(6.2,-10.9)),0.5,w=2.2,top=0.8,n=4)
    s.chimney(-3.5,-5,9.8,11.3,0.8); s.chimney(3,-5,9.8,11.3,0.8); s.chimney(0.3,5,8.3,9.7,0.75)
    s.walls(-8.1,-6.9,-8.5,-4.5,0.7,4.0)  # west bay window
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7m/total 10.5m from nomination form, photo proportion and footprint scale.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
