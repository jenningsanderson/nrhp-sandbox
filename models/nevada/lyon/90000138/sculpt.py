#!/usr/bin/env python3
"""US Post Office--Yerington Main (90000138), Yerington, Nevada.
Evidence: 1939-41 Colonial Revival post office, 1-story red brick on raised basement, 5-bay symmetrical west facade, centred round-arched entry with fluted pilasters/entablature/eagle, 12/12 double-hung windows flat arches, sandstone water table/sills/lintels, wood frieze/dentil cornice UNITED STATES POST OFFICE, ribbed copper hip roof front + flat rear, granite steps + iron balustrades/lamps. Photo 1.
Match: REASSIGNMENT: top cand0 Rex Drugs 1655 m2 rejected by name/size (neighbouring drugstore block); cand1 144 m2 (14.5x10.3 m, score 16, 24 m) chosen by size/address convergence for 5-bay PO. Facade west (-u), width modelled 13 m N-S slightly wider than footprint 10.3 - flagged assumptive, anchor unverified.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0 deg.
No procedural generator; explicit dimensions from evidence above.
Stage-5 fix (2026-12-30, HELD judge): red-brick walls/sandstone trim, copper hip front + flat rear, plan resized to footprint 14.5x10.3 m, symmetric 5-bay facade, round-arch entry with pilasters/entablature/eagle disc/frieze lettering band."""
import math, sys
from pathlib import Path
REF="90000138"; NAME='US Post Office--Yerington Main'; GERS="8067c2a4-eeee-4305-b267-fdaffe74b56e"
ANG=0; EAVE=5.4; TOTAL=7.8
WALL=[0.54,0.27,0.2,1]; ROOF=[0.36,0.47,0.4,1]; ACCENT=[0.16,0.17,0.19,1]; TEXTURE="brick"
ANCHOR=(-119.16273675,38.988270400000005)
FOOTPRINTS=[
 {'gersId': '8067c2a4-eeee-4305-b267-fdaffe74b56e', 'version': 4, 'outline': [[-119.1628182, 38.9882239], [-119.1626532, 38.9882262], [-119.1626553, 38.9883169], [-119.1628203, 38.9883146], [-119.1628182, 38.9882239]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000640c079d6bca5dc013d0e91e7e7e4340bea5f7e868ca5dc0720635327e7e43405981c6f168ca5dc0c4ca0d2b817e4340ffe7d5a56bca5dc06594c217817e4340640c079d6bca5dc013d0e91e7e7e4340",-119.16273675,38.988270400000005)
T,_th=uv_transform(ANG)

def massing(s):
    # Footprint-sized plan 14.5 deep x 10.3 wide (was 11x13, too wide).
    s.walls(-7.25,7.25,-5.15,5.15,0,5.4)
    s.roof_hip(-7.25,-1.0,-5.15,5.15,5.4,7.8,inset=3.0,over=0.45)  # copper hip, front
    s.box(-1.0,7.25,-5.15,5.15,5.4,5.8,mat='accent')                 # flat rear roof
    s.box(-7.45,7.45,-5.35,5.35,0,0.85,mat='wall')
def openings(s):
    for v in (-4.0,-2.1,2.1,4.0): s.win(((-7.25,-5.15),(-7.25,5.15)),(v+5.15)/10.3,1.15,1.7,4.3)
    s.win(((-7.25,-5.15),(-7.25,5.15)),0.5,1.7,0.85,4.6,'arch')
    for u in (-4.5,-1.5,1.5,4.5):
     s.win(((7.25,5.15),(-7.25,5.15)),(7.25-u)/14.5,1.1,1.7,4.3)
     s.win(((-7.25,-5.15),(7.25,-5.15)),(u+7.25)/14.5,1.1,1.7,4.3)
    for v in (-3,0,3): s.win(((7.25,-5.15),(7.25,5.15)),(v+5.15)/10.3,1.1,1.7,4.3)
def refine(s):
    s.band(-7.25,7.25,-5.15,5.15,4.9,5.4,mat='trim',off=0.1)
    s.band(-7.25,7.25,-5.15,5.15,0.85,1.12,mat='trim',off=0.08)
    s.box(-7.5,-7.3,-3.6,3.6,5.02,5.32,mat='accent')
    for i in range(11): s.box(-7.62,-7.5,-3.3+i*0.66,-3.02+i*0.66,5.1,5.26,mat='trim')
    for v in (-1.55,1.55): s.column(-7.5,v,0.85,4.7,0.3)
    s.box(-7.75,-7.2,-2.1,2.1,4.7,5.0,mat='trim')
    s.win(((-7.25,-5.15),(-7.25,5.15)),0.5,0.85,5.05,5.55,'disc')
    s.box(-7.55,-7.35,-1.5,1.5,5.22,5.38,mat='accent')
    s.steps(((-7.25,-5.15),(-7.25,5.15)),0.5,w=3.0,top=0.85,n=5)
    s.rail(((-8.6,-1.7),(-7.4,-1.7)),0.85,1.75,n=5); s.rail(((-7.4,1.7),(-8.6,1.7)),0.85,1.75,n=5)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 5.4/ridge 7.6 m: 1-story raised-basement PO, Photo 1 proportions.',photo_credit='NRHP nomination Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
