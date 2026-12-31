#!/usr/bin/env python3
"""High Tops School (84000519), Reynolds and River Rds., Westmoreland.
Evidence read/seen: NPS nomination Text (Section 7/inventory description) + Photos PDF viewed. 1846-remodelled 1.5-story rectangular framed school about 25x29ft on split granite, asphalt gable roof, east gable facade as tetrastyle temple: four broad pilasters, recessed central porch, single 6/6 window each side, deep entablature/projecting cornice, closed pediment clapboard tympanum; low gable-roofed woodshed/privy wing attached south; north 3 large 6/6, west 3 windows + exterior brick chimney, south 2 windows. Photo 1 viewed: dark red walls, white pilasters/trim, flag at porch, wing left.
MATCH: ASSUMPTIVE identity_held: top candidate 5cced236 133.8m2 dist8.9m score31.1 elongated footprint = school+attached wing; next 35.9m rejected as neighbour. No name/address in Overture; identity_held flagged.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 15deg, front/facade as coded.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="84000519"; NAME="High Tops School"; GERS="5cced236-1c84-4f93-bcd4-80c2b360a473"
ANG=15; EAVE=3.6; TOTAL=6.4
WALL=[0.42, 0.2, 0.16, 1]; ROOF=[0.3, 0.29, 0.28, 1]; ACCENT=[0.94, 0.93, 0.9, 1]; TEXTURE="clapboard"
ANCHOR=(-72.487580775, 42.96258055)
FOOTPRINTS=[{'gersId': '5cced236-1c84-4f93-bcd4-80c2b360a473', 'version': 4, 'outline': [[-72.4874431, 42.962578], [-72.4874631, 42.962633], [-72.4877185, 42.9625831], [-72.4876984, 42.9625281], [-72.4874431, 42.962578]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000050000004b4a8b44321f52c0afec82c1357b45406f206e98321f52c07286e28e377b4540dec9a7c7361f52c056174bec357b4540f0935973361f52c0927deb1e347b45404b4a8b44321f52c0afec82c1357b4540",-72.487580775,42.96258055)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage-5: school at documented ~25x29ft (9.0m long in footprint width);
    # woodshed wing shortened from 11.8m to 7.0m so it no longer dominates.
    s.walls(1.8,10.8,-3.2,3.2,0,3.6)  # main school block, east facade +u
    s.roof_gable(1.8,10.8,-3.2,3.2,3.6,6.4,axis='u',over=0.35)
    s.walls(-5.2,1.8,-3.2,0.4,0,2.4)  # low woodshed/privy wing, shortened
    s.roof_gable(-5.2,1.8,-3.2,0.4,2.4,3.8,axis='u',over=0.3)
    E=((10.8,-3.2),(10.8,3.2))
    for t in (0.18,0.82): s.win(E,t,1.0,1.0,3.0)  # flanking 6/6, regular
    # Recessed central porch: dark recess panel set back behind pilaster plane,
    # door on the recessed plane between the inner pilasters.
    s.box(10.15,10.45,-1.05,1.05,0,3.1,mat='roof')
    s.win(((10.45,-1.05),(10.45,1.05)),0.5,1.3,0.1,2.9,'door')
    for t in (0.22,0.5,0.78):
        s.win(((1.8,3.2),(10.8,3.2)),t,1.05,1.1,3.0)  # north 3x 6/6
        s.win(((1.8,-3.2),(1.8,3.2)),t,1.0,1.1,3.0)  # west 3
    for t in (0.3,0.75): s.win(((10.8,-3.2),(1.8,-3.2)),t,1.0,1.1,3.0)  # south 2
    s.win(((-5.2,-3.2),(1.8,-3.2)),0.18,1.0,0.1,2.1,'door')
    s.win(((-5.2,-3.2),(1.8,-3.2)),0.62,0.7,1.2,2.0)
    for v in (-3.0,-1.05,1.05,3.0): s.box(10.75,11.05,v-0.28,v+0.28,0,3.6,mat='trim')  # four pilasters
    s.box(10.7,11.1,-3.5,3.5,3.35,3.75,mat='trim')  # entablature/cornice
    # Closed pediment tympanum, proud of the gable triangle, clapboard wall mat
    s.B.g.triangle('wall', P(s.T(10.86,-3.15),3.72), P(s.T(10.86,3.15),3.72), P(s.T(10.86,0),6.32))
    s.band(1.8,10.8,-3.2,3.2,3.3,3.6,mat='trim',off=0.07)
    s.band(1.8,10.8,-3.2,3.2,0,0.45,mat='roof',off=0.06)  # split granite
    s.chimney(1.45,0,0,7.0,w=0.75,mat='wall')  # exterior west brick chimney (red wall mat)
    s.box(-5.2,1.8,-3.35,-3.05,2.2,2.45,mat='trim')
    s.steps(E,0.5,w=1.8,top=0.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 6.4m from nomination description/photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
