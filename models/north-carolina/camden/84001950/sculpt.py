#!/usr/bin/env python3
"""Camden County Jail (84001950), NC 343, Camden.
Evidence: 1910 former Camden County Jail: two-story nearly-square brick building approx 29x24 ft, high slate hip roof, segmentally arched 4/4 windows, corbelled brick cornice, concrete foundation, interior end chimney on each side elevation with corbelled cap, front three bays, sides two bays, rear four bays first story / single central bay second, single entrance.
MATCH: Chosen candidate 0: score 31.8, dist 8.2 m, area 79.9 m2, footprint 10.2x8.1 m vs nomination 8.8x7.3 m (29x24 ft) - size convergence; nearest <=25 m assumptive rule, identity_held flagged. Rejected candidate 1 (376 m2, 12.5 m, far too large) and named Sheriff/Courthouse complex footprints north. Wiki list coords 36.329167,-76.174583 sit ~11 m from footprint centroid.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -71.7deg from east, computed from footprint outline axes.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="84001950"; NAME="Camden County Jail"; GERS="9f86f43a-e146-4e57-8e0e-8a59a85e42f9"
ANG=-71.7; EAVE=7.0; TOTAL=10.0
WALL=[0.55, 0.3, 0.24, 1]; ROOF=[0.3, 0.32, 0.36, 1]; ACCENT=[0.18, 0.2, 0.24, 1]; TEXTURE="brick"
ANCHOR=(-76.17458875,36.32907190)
FOOTPRINTS=[
 {"gersId": "9f86f43a-e146-4e57-8e0e-8a59a85e42f9", "version": 1, "outline": [[-76.1745279, 36.3290394], [-76.1745623, 36.3291236], [-76.1746483, 36.3291044], [-76.1746165, 36.3290202], [-76.1745279, 36.3290394]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000055af11772b0b53c0380c8bf61d2a424055675a072c0b53c0c02bddb8202a4240543310702d0b53c01f7ccd17202a4240e335afea2c0b53c0985c7b551d2a424055af11772b0b53c0380c8bf61d2a4240",-76.17458875,36.32907190)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: massing, footprint 10.2 (u, NW-SE frontage) x 8.1 m (v, front +v NE to NC 343)
    s.walls(-5.1,5.1,-4.05,4.05,0,EAVE)
    s.roof_hip(-5.1,5.1,-4.05,4.05,EAVE,TOTAL,inset=3.4,over=0.35)
    # STAGE2
    F=((-5.1,4.05),(5.1,4.05)); Bk=((5.1,-4.05),(-5.1,-4.05))
    Lf=((-5.1,-4.05),(-5.1,4.05)); Rt=((5.1,4.05),(5.1,-4.05))
    for t in (0.22,0.78):
        s.win(F,t,0.95,1.0,2.9,'arch'); s.win(F,t,0.95,4.1,6.0,'arch')
    s.win(F,0.5,1.15,0.15,2.7,'door'); s.win(F,0.5,0.95,4.1,6.0,'arch')
    for t in (0.3,0.7):
        s.win(Lf,t,0.9,1.0,2.9,'arch'); s.win(Lf,t,0.9,4.1,6.0,'arch')
        s.win(Rt,t,0.9,1.0,2.9,'arch'); s.win(Rt,t,0.9,4.1,6.0,'arch')
    for t in (0.16,0.38,0.62,0.84):
        s.win(Bk,t,0.85,1.0,2.9,'arch')
    s.win(Bk,0.5,0.9,4.1,6.0,'arch')
    # STAGE3
    s.band(-5.1,5.1,-4.05,4.05,6.65,7.0,mat='accent',off=0.12)  # corbelled cornice
    s.band(-5.1,5.1,-4.05,4.05,0,0.55,mat='trim',off=0.08)  # concrete foundation
    s.band(-5.1,5.1,-4.05,4.05,3.45,3.62,mat='trim',off=0.05)
    for u in (-4.75,4.75):  # interior end chimneys, side elevations
        s.chimney(u,0,7.4,10.35,0.8,mat='accent')
    s.steps(F,0.5,w=1.8,top=0.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.0m/total 10.0m from storey count + photo/nomination proportion; Overture ML height None noted in README.",photo_credit="NRHP nomination (not digitized at NPS; NC HPO extract)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
