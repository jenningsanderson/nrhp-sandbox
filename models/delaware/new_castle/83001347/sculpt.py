#!/usr/bin/env python3
"""Deer Park Farm (48 W. Park Pl., Newark).
Evidence: Text pp.23-25: 'three-story, brick, Greek Revival dwelling...center-hall, double-pile'; 'two-story wing on the west endwall...small one-story on the east endwall'; 'facade of the flat-roofed main block has a symmetrical five-bay arrangement and a full length, one-story porch'; 'Six fluted Doric columns'; windows 6/6 first, 6/12 eight-foot second (balcony access), 3/3 third; 'wide belt-course between second and third stories'; stuccoed, whitewashed. Photos pp.1,3 (view from west): columned porch, tall second-floor windows, 1-story east wing.
MATCH: Top candidate accepted provisionally: score 38.1, dist 1.9 m, but area 590 m2 is oversize/merged (main+wings+rear additions in one polygon, diagonal NE edge); no Overture name. Next candidates >230 m away, so no reassignment. Model fills main block, porch strip (south v-10.9..-6), east 1-story library and lower rear/west volumes inside the polygon; rear split inferred.
Frame ANG=-9 deg: u along footprint long axis/facade, v across; anchor = footprint ring vertex-mean, never the NRHP point. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="83001347"; NAME='Deer Park Farm'; GERS="c1d464fb-b2b5-46ac-a7d9-8e9c7e09e95c"
ANG=-9; EAVE=10.2; TOTAL=11.0
WALL=[0.9, 0.87, 0.8, 1]; ROOF=[0.35, 0.36, 0.38, 1]; ACCENT=[0.15, 0.18, 0.2, 1]; TEXTURE="stucco"
ANCHOR=(-75.75547507142858, 39.674889071428574)
FOOTPRINTS=[
 {'gersId': 'c1d464fb-b2b5-46ac-a7d9-8e9c7e09e95c', 'version': 2, 'outline': [[-75.755444, 39.674978], [-75.75543, 39.675048], [-75.7556, 39.675069], [-75.755643, 39.674854], [-75.755638, 39.674846], [-75.755645, 39.67481], [-75.755491, 39.674791], [-75.755481, 39.674841], [-75.755457, 39.674808], [-75.755399, 39.674834], [-75.755357, 39.674829], [-75.75535, 39.674863], [-75.755314, 39.674879], [-75.755402, 39.674997], [-75.755444, 39.674978]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000f000000677dca3159f052c07fc2d9ad65d64340b51a12f758f052c0779d0df967d64340e3361ac05bf052c08fc536a968d64340e31c75745cf052c093c9a99d61d643405a677c5f5cf052c010eb8d5a61d64340b398d87c5cf052c0c381902c60d64340085becf659f052c04c512e8d5fd64340f6effacc59f052c0fe7f9c3061d643403222516859f052c0228ac91b60d64340971b0c7558f052c04b1de4f560d6434080f3e2c457f052c03ab2f2cb60d6434027c286a757f052c0e62329e961d64340800d881057f052c0ebe0606f62d643405055a18158f052c0f5f23b4d66d64340677dca3159f052c07fc2d9ad65d64340",-75.75547507142858,39.674889071428574)
T,_th=uv_transform(ANG)

def massing(s):
    s.box(-13.2,0.2,-10.8,-5.8,0,0.35,mat='trim')  # porch deck strip in footprint
    s.walls(-13.0,0.0,-6.0,6.0,0,10.2)  # 3-story main block, 5 bays south
    s.box(-13.3,0.3,-6.3,6.3,10.2,10.75,mat='roof')  # flat roof slab/cornice
    # stage-5: documented scale only inside the merged footprint -- the
    # 2-story west wing is the NW lobe behind the west endwall (dining/
    # kitchen + 4 rooms); the invented flat rear volume filling the
    # diagonal NE lobe is deleted and that footprint area left unfilled.
    s.walls(-13.0,-5.5,6.0,17.6,0,6.6)  # 2-story west wing, NW lobe
    s.box(-13.2,-5.3,5.8,17.8,6.6,7.0,mat='roof')
    # small 1-story east library wing at photo scale (~5.4x6.5 m, front
    # recessed just behind the main facade line), not the 10x9 m block
    s.walls(0.6,6.0,-5.6,0.9,0,3.9)
    s.box(0.3,6.3,-5.9,1.2,3.9,4.25,mat='roof')
def openings(s):
    for t in (0.12,0.31,0.69,0.88):
        s.win(((-13,-6),(0,-6)),t,1.05,0.9,3.3); s.win(((-13,-6),(0,-6)),t,1.0,4.0,7.6); s.win(((-13,-6),(0,-6)),t,0.9,8.2,9.8)
    s.win(((-13,-6),(0,-6)),0.5,1.7,0.15,3.4,"door"); s.win(((-13,-6),(0,-6)),0.5,1.0,4.0,7.6); s.win(((-13,-6),(0,-6)),0.5,0.9,8.2,9.8)
    for v in (-3.5,0,3.5):
        s.win(((-13,v-1.5),(-13,v+1.5)),0.5,1.0,0.9,3.2); s.win(((-13,v-1.5),(-13,v+1.5)),0.5,1.0,4.2,7.2); s.win(((-13,v-1.5),(-13,v+1.5)),0.5,0.85,8.2,9.8)
    s.win(((0.6,-5.6),(6.0,-5.6)),0.30,1.0,0.8,3.1)  # library front window (photo)
    s.win(((0.6,-5.6),(6.0,-5.6)),0.72,1.0,0.15,3.1,"door")  # library front door (photo)
    s.win(((6.0,-5.6),(6.0,0.9)),0.5,1.0,0.8,3.1)  # library east window
    for v in (9.5,14.0):  # west wing west wall, regular 6/6 sash (text side elevations)
        s.win(((-13,v-1.5),(-13,v+1.5)),0.5,1.0,1.0,3.2); s.win(((-13,v-1.5),(-13,v+1.5)),0.5,1.0,4.0,6.1)
    for t in (0.25,0.6): s.win(((-13,17.6),(-5.5,17.6)),t,1.0,1.0,3.0); s.win(((-13,17.6),(-5.5,17.6)),t,1.0,3.9,6.0)
def refine(s):
    for u in (-12.4,-9.9,-7.4,-4.9,-2.4,0.0-0.4): s.column(u,-10.3,0.35,3.85,0.19)  # six fluted Doric columns
    s.box(-13.2,0.2,-10.8,-5.8,3.85,4.35,mat='trim')  # porch entablature/flat roof, balcony above
    s.rail(((-13,-10.6),(0,-10.6)),4.35,5.15,n=16)
    s.band(-13,0,-6,6,7.75,8.05,mat='trim',off=0.09)  # wide belt course 2nd/3rd
    s.band(-13,0,-6,6,9.85,10.2,mat='trim',off=0.1)
    s.steps(((-13,-10.8),(0,-10.8)),0.5,w=2.4,top=0.35,n=2)
    # stage-5: undocumented chimneys removed (none in photo roofline)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Three stories, 12-ft first-floor ceilings (Text p.24): eave 10.2 m, shallow/flat roof to 11.0 m; Overture height 5.85 m rejected as partial.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
