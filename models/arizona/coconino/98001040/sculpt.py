#!/usr/bin/env python3
"""Krenz-Kerley Trading Post (98001040), E. side of Main St., Tuba City.
Evidence (text+photos): Section 7 + photo viewed: Krenz-Kerley Trading Post 1915 Colonial Revival, 1 story + full basement, semi-cut irregularly coursed limestone, rectangular 87.5x33 ft long axis N-S, hip roof medium pitch exposed rafters wood shingles, north+south ridge dormers, 2/2 double-hung windows, basement 2-light windows, west elevation symmetrical central transomed double door flanked by 4 windows each side, entry ~4 ft above grade 5 concrete steps stone balustrade, later library/laundry use, chimney in photo.
MATCH: Nearest 'Tuba City Public Library' 620.9 m2 at 16.0 m: nomination records later library use, length 27.9 m matches 87.5 ft, but width/area far exceed 33 ft plan - footprint merges historic block + later library addition. Modelled historic block on west strip + lower addition, flagged merged. Tuba Trading Post GERS at 130 m is the other trading post, rejected (duplicate-GERS trap). GERS 97d51025-2da9-4808-a1fe-3594f2c85434 v2 score 24.0 dist 16.0m area 620.9m2.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -90.84deg (footprint longest edge),
u -11.9..16.0m, v -14.3..9.0m; openings on modelled walls, not bbox.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="98001040"; NAME="Krenz-Kerley Trading Post"; GERS="97d51025-2da9-4808-a1fe-3594f2c85434"
ANG=-90.84; EAVE=4.4; TOTAL=7.2
WALL=[0.62, 0.56, 0.46, 1]; ROOF=[0.36, 0.3, 0.24, 1]; ACCENT=[0.28, 0.24, 0.2, 1]; TEXTURE="stone"
ANCHOR=(-111.23941250,36.13142250)
FOOTPRINTS=[
 {'gersId': '97d51025-2da9-4808-a1fe-3594f2c85434', 'version': 2, 'outline': [[-111.2394252, 36.1315301], [-111.23957, 36.1315284], [-111.2395745, 36.1312801], [-111.2393449, 36.1312773], [-111.2393134, 36.1313559], [-111.2393144, 36.1314561], [-111.2393451, 36.1315296], [-111.2394252, 36.1315301]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000008000000a6f512be52cf5bc045f872fad510424093c6681d55cf5bc0633f30ecd5104240289d483055cf5bc0cc0e4cc9cd104240b97d456d51cf5bc0851acfb1cd104240a79f26e950cf5bc07e512745d01042408f5d58ed50cf5bc00b2eb18dd31042404d3d1c6e51cf5bc05d3a41f6d5104240a6f512be52cf5bc045f872fad5104240",-111.23941250,36.13142250)
T,_th=uv_transform(ANG)

def stage1():
    s=UVSculptor(PTS,T,_th)
    s.walls(-11.9,16.0,-14.3,-4.2,0,4.4)        # historic 87.5x33ft limestone block
    s.roof_hip(-11.9,16.0,-14.3,-4.2,4.4,7.2,4.6,over=0.55)  # medium hip, exposed rafters
    s.walls(-8.0,12.0,-4.2,4.6,0,2.6)           # later addition: shorter, lower, subordinate
    s.roof_shed_v(-8.0,12.0,-4.2,4.6,3.0,2.6,over=0.3)
    return s
def stage2(s):
    F=((-11.9,-14.3),(16.0,-14.3))               # west symmetrical elevation
    s.win(F,0.5,1.7,1.15,3.55,'door')           # transomed double door, raised entry
    for t in (0.08,0.19,0.30,0.41,0.59,0.70,0.81,0.92):
        s.win(F,t,1.05,1.7,3.7)                 # four 2/2 windows each side
        s.win(F,t,0.8,0.35,1.05)                # basement windows
    for seg in (((16.0,-14.3),(16.0,-4.2)),((-11.9,-4.2),(-11.9,-14.3))):
        s.win(seg,0.5,1.05,1.7,3.7)
    A=((-8.0,4.6),(12.0,4.6))
    for t in (0.18,0.42,0.66,0.88): s.win(A,t,1.2,0.9,2.2)
def stage3(s):
    # Stage-5 fix: dormers centred on the LONG ridge slopes (west + east faces
    # of the hip), not at the short ends. Ridge runs along u at v=-9.25.
    s.dormer(2.0,-12.4,'S',5.15,w=1.6,h=1.5,depth=1.9)   # west long-slope dormer
    s.dormer(2.0,-6.1,'N',5.15,w=1.6,h=1.5,depth=1.9)    # east long-slope dormer
    s.chimney(-10.6,-9.25,5.6,8.0,0.8,mat='wall')        # chimney in photo
    s.steps(((-11.9,-14.3),(16.0,-14.3)),0.5,w=2.8,top=1.15,n=5)  # five concrete steps
    s.rail(((0.4,-15.6),(3.8,-15.6)),1.15,2.05,n=7)     # stone balustrade read
    s.box(1.05,3.05,-14.45,-14.2,3.6,3.9,mat='trim')    # transom band over double door
    s.brackets(((-11.9,-14.3),(16.0,-14.3)),4.3,n=18)   # exposed rafter ends

def build():
    s=stage1(); stage2(s); stage3(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Historic eave 4.4/hip total 7.2 m raised 1-story+basement + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
