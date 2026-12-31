#!/usr/bin/env python3
"""Old Town Hall (512 Market St., Wilmington).
Evidence: Section 7: 'large two-story brick building in late-Georgian, early-Federal style'; 'roof is surmounted by a large octagonal cupola; a wooden Balustrade runs the entire width of the rooftop'; 'pediment which sets off the middle three bays ... has a large clock face set into it'; 'first and second stories are separated on the facade by a thin band of marble belting'; 'Windows mark each of the five bays of the facade. Those on the first floor are enclosed in arched openings; and those on the second floor are rectangular'; 'back of the building has a half-octagonal bow extending outward'; 'gently sloping roof ends in a slightly bowed flat on which sits the cupola'; 'small brick room added to the southeast corner' (not in footprint, not modelled). Photo p.1 viewed: five-bay brick front, clock pediment, rooftop balustrade, arched cupola openings under dome.
MATCH: Top candidate chosen: exact Overture name 'Old Town Hall', score 41.5 (>=34), dist 23.5 m, area 250.8 m2, 2 floors. Nearer candidates rejected by name/use: 'The Quoin Hotel' (8.2 m, 651 m2, 4 floors) and 'Cook-Simms House' (11.9 m, 66 m2) are neighbours, not the five-bay town hall; the chosen footprint's half-octagonal bow matches Section 7 exactly. Identity confident.
Frame u at -117.6 deg from east, v 90 deg CCW; anchor = footprint ring vertex-mean, never the NRHP point. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="74000605"; NAME="Old Town Hall"; GERS="0155765c-7f10-4213-969c-edc88d4e51ef"
ANG=-117.6; EAVE=8.2; TOTAL=14.4
WALL=[0.52, 0.3, 0.24, 1]; ROOF=[0.3, 0.3, 0.32, 1]; ACCENT=[0.14, 0.18, 0.24, 1]; TEXTURE="brick"
ANCHOR=(-75.55013022222222, 39.741563633333335)
FOOTPRINTS=[
 {'gersId': '0155765c-7f10-4213-969c-edc88d4e51ef', 'version': 1, 'outline': [[-75.5500668, 39.7416092], [-75.5502129, 39.7416701], [-75.5503014, 39.7415391], [-75.5501539, 39.7414814], [-75.5501338, 39.7415092], [-75.5500828, 39.7415247], [-75.5500708, 39.7415494], [-75.5500828, 39.7415804], [-75.5500668, 39.7416092]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000090000006227614b34e352c0d434de0cedde434097d52ab036e352c0e5f5bb0befde43405afc5c2338e352c0469ad3c0eade43401411b4b835e352c0d0cbcddce8de434026db656435e352c071d701c6e9de4340e5057d8e34e352c08ed60748eade4340031f285c34e352c028af3a17ebde4340e5057d8e34e352c063ad461becde43406227614b34e352c0d434de0cedde4340",-75.55013022222222,39.741563633333335)
T,_th=uv_transform(ANG)

def massing(s):
    s.box(-7.4,9.4,-11.9,2.7,0,0.35,mat='trim')
    s.walls(-7.2,9.2,-11.7,2.5,0,8.2)
    s.prism([(-3.5,2.5),(5.5,2.5),(1.9,5.6),(-1.0,5.2),(-3.5,2.7)],0,8.2,mat='wall')
    s.roof_hip(-7.2,9.2,-11.7,2.5,8.2,10.2,inset=4.2,over=0.35)
    s.cyl(1.0,-4.6,1.95,9.9,12.55,mat='wall',seg=8)
    s.cone(1.0,-4.6,2.25,12.55,14.05,mat='roof',seg=8)

def openings(s):
    for u in (-5.6,-2.3,4.3,7.6): s.win(((u-1,-11.7),(u+1,-11.7)),0.5,1.25,0.9,3.6,"arch")
    s.win(((0.0,-11.7),(2.0,-11.7)),0.5,1.7,0.15,3.6,"door")
    for u in (-5.6,-2.3,1.0,4.3,7.6): s.win(((u-1,-11.7),(u+1,-11.7)),0.5,1.2,4.7,7.5)
    for v in (-8.0,-4.0,0.0):
        s.win(((-7.2,v-1),(-7.2,v+1)),0.5,1.1,1.0,3.4,"arch"); s.win(((-7.2,v-1),(-7.2,v+1)),0.5,1.1,4.7,7.4)
        s.win(((9.2,v+1),(9.2,v-1)),0.5,1.1,1.0,3.4,"arch"); s.win(((9.2,v+1),(9.2,v-1)),0.5,1.1,4.7,7.4)
    for u in (-1.6,1.0,3.6): s.win(((u-0.9,5.35),(u+0.9,5.35)),0.5,1.1,1.0,3.5,"arch")
    for du,dv in ((0,-1.95),(-1.4,-1.4),(1.4,-1.4),(-1.95,0),(1.95,0)):
        s.win(((1.0+du-0.45,-4.6+dv),(1.0+du+0.45,-4.6+dv)),0.5,0.75,10.35,12.25,"arch")

def refine(s):
    s.band(-7.2,9.2,-11.7,2.5,4.05,4.3,mat='trim',off=0.08)
    s.band(-7.2,9.2,-11.7,2.5,7.85,8.2,mat='trim',off=0.12)
    # clock pediment over middle three bays (front face)
    s.B.g.triangle('wall',P(s.T(-3.9,-11.9),8.2),P(s.T(5.9,-11.9),8.2),P(s.T(1.0,-11.9),10.05))
    s.win(((-0.2,-11.95),(2.2,-11.95)),0.5,1.5,8.55,9.95,"disc")
    s.rail(((-7.0,-10.7),(-4.2,-10.7)),8.55,9.35,n=9); s.rail(((6.2,-10.7),(9.0,-10.7)),8.55,9.35,n=9)
    s.chimney(-6.6,-7.5,8.6,10.6,w=0.9); s.chimney(8.6,-7.5,8.6,10.6,w=0.9)
    s.cyl(1.0,-4.6,0.09,14.0,14.4,mat='trim',seg=8)
    s.steps(((0.0,-11.7),(2.0,-11.7)),0.5,w=2.4,top=0.35,n=2)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Two-story eave 8.2 m, low roof to 10.2 m, octagonal cupola dome/finial to 14.4 m from Photo p.1 proportions; Overture height null.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
