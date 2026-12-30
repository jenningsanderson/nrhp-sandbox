#!/usr/bin/env python3
"""Gardnerville Elementary School (1290 Toler Ave., Gardnerville).
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache tranche2-1).
1928 Neoclassical U-shaped 1-story+basement red-brick elementary, concrete foundation raised 2.5ft, 6/6 sash brick lintels, front portico gabled pediment circular vent on 4 Doric columns, fanlight double doors, entablature/frieze/cornice, low-pitch red sheet-metal roof (description in 08000034 PDF; NPS continuation sheets cross-swapped). Modern campus buildings not modelled.
MATCH: score 77.1 name-sim 0.87 polygon-overlap 0.85 BUT merged campus footprint 6448m2; historic U modelled at N portion near NRHP point, footprint fit low. Chosen GERS 12951393-ef9c-495b-8c57-85b18e30f429 v2, 6448.4 m2,
dist 10.1 m, score 77.1, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['dist 10.1m', 'polygon-overlap 0.85 of footprint', "name-sim 0.87 'Gardnerville Elementary'"].
Anchor = footprint ring vertex-mean (-119.74306145333334, 38.94038516), never NRHP point.
Frame u at 90 deg (footprint long axis), front -v. Heights eave 5.0 /
total 6.2 m from text/photos/Overture height 3.9188716411590576.
No procedural generator; explicit dimensions from evidence above. Unseen
elevations follow documented bay rhythm; sign lettering not modelled."""
import math, sys
from pathlib import Path
REF="08000033"; NAME="Gardnerville Elementary School"; GERS="12951393-ef9c-495b-8c57-85b18e30f429"
ANG=90; EAVE=5.0; TOTAL=6.2
WALL=[0.66, 0.34, 0.26, 1]; ROOF=[0.52,0.27,0.20,1]; ACCENT=[0.94, 0.92, 0.86, 1]; TEXTURE="brick"
ANCHOR=(-119.74306145333334, 38.94038516)
FOOTPRINTS=[
 {'gersId': '12951393-ef9c-495b-8c57-85b18e30f429', 'version': 2, 'outline': [[-119.7433166, 38.9400262], [-119.743314, 38.9397675], [-119.7426649, 38.9397714], [-119.7426647, 38.9397477], [-119.7424685, 38.9397486], [-119.742477, 38.9408802], [-119.7432378, 38.9408767], [-119.7432381, 38.9409185], [-119.7434394, 38.9409177], [-119.7434389, 38.940832], [-119.7436065, 38.9408314], [-119.7436055, 38.9406579], [-119.7427827, 38.9406605], [-119.7427799, 38.9401123], [-119.7428873, 38.9400288], [-119.7433166, 38.9400262]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000010000000bbe4c97f92ef5dc00b314dc7527843402c2ae27492ef5dc0fe2b2b4d4a784340c6585cd287ef5dc0aa5be26d4a784340329985d187ef5dc0e0fe12a749784340da73999a84ef5dc01cbb9fae497843400f4240be84ef5dc01b3a2cc36e784340aa09473591ef5dc0c108d0a56e7843400929893691ef5dc0c7d9740470784340b463d98294ef5dc020ddbefd6f784340c084c08094ef5dc0e083d72e6d784340f4a5b73f97ef5dc06306cf296d7843400ce8853b97ef5dc0ad9c627a67784340372273c089ef5dc0cb1132906778434013a8b4b489ef5dc09f888f995578434048872c778bef5dc029a61cdd52784340bbe4c97f92ef5dc00b314dc752784340",-119.74306145333334,38.94038516)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage5: readable portico. FOOTPRINT PROBLEM retained: merged 6,448 m2
    # campus footprint, historic U placed within it, anchor unverified.
    s.box(24.33,62.83,45.02,69.52,0,0.80,mat='trim')  # raised basement 2.5 ft
    s.walls(24.58,62.58,45.27,69.27,0.80,5.00)
    s.roof_hip(24.58,62.58,45.27,69.27,5.00,5.90,8.5,over=0.45)  # low-pitch red metal, toned
    for a,b in [(24.58,32.94),(54.22,62.58)]:
        s.walls(a,b,69.27,82.47,0.80,5.00); s.roof_hip(a,b,69.27,82.47,5.00,5.80,3.2,over=0.45)
    for t in [0.08,0.20,0.32,0.68,0.80,0.92]: s.win(((62.58,45.27),(24.58,45.27)),t,1.25,1.35,4.30,'rect')  # 6/6 sash
    s.band(24.58,62.58,45.27,69.27,4.30,4.52,mat='trim',off=0.08)  # brick-lintel/entablature line
    s.band(24.58,62.58,45.27,69.27,4.62,5.00,mat='trim',off=0.12)  # frieze/cornice
    for t in [0.25,0.75]:
        s.win(((24.58,45.27),(24.58,69.27)),t,1.2,1.35,4.30,'rect')
        s.win(((62.58,69.27),(62.58,45.27)),t,1.2,1.35,4.30,'rect')
    for t in [0.2,0.5,0.8]: s.win(((62.58,45.27),(24.58,45.27)),t,1.1,0.15,0.70,'rect')  # basement windows
    # portico: pediment, circular vent, 4 Doric columns, fanlight doors
    s.box(37.58,49.58,41.87,45.27,0.30,0.80,mat='trim')
    for u in [38.6,42.2,45.8,49.0-0.4]:
        s.column(u,42.35,0.80,4.55,0.24); s.box(u-0.34,u+0.34,42.01,42.69,4.35,4.60,mat='trim')  # capital
    s.box(37.58,49.58,41.95,45.27,4.55,4.95,mat='trim')  # entablature
    s.roof_gable(37.58,49.58,41.87,45.27,4.95,6.15,axis='v',over=0.25)  # gabled pediment
    s.win(((37.58,42.05),(49.58,42.05)),0.5,0.85,5.05,5.90,'disc')  # circular vent
    s.win(((49.58,45.27),(37.58,45.27)),0.5,2.6,0.80,4.15,'arch')  # fanlight double doors
    s.steps(((62.58,45.27),(24.58,45.27)),0.5,w=4.0,top=0.80,n=4)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.0/total 6.2 m from Section 7/photos; Overture height 3.9188716411590576. Match: score 77.1 name-sim 0.87 polygon-overlap 0.85 BUT merged campus footprint 6448m2; historic U modelled at N portion near NRHP point, footprint fit low",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
