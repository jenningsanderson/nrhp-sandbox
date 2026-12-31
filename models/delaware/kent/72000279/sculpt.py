#!/usr/bin/env python3
"""Governor's House (Kings Hwy., Dover). Evidence: NPS Text Sec.7 + Photos pp.1-12 viewed (exterior north facade, west gable, south facade/portico; rest interiors/captions). Sec.7: 'two full stories, attic, and high basement', north and south faces Flemish bond with belt course and moulded watertable, north principal facade cut-stone flat arches, north door semicircular fanlight, hall along west wall between north and south doorways, supplemented with rear wing, Greek-Revival portico and masonry terraces; south portico a twentieth-century addition. Photos: brick main block, shuttered sash, steep gable roof, two-story columned south portico, east rear wing with two-level porches, small west terrace portico.
MATCH: Top candidate chosen: exact Overture name 'Woodburn: Governor's House' (Woodburn is the 20th-century designation in the nomination), score 48, dist 11.5 m, area 284.4 m2. Footprint reads as main block (north/west edges) + deep south portico/terrace strip + east rear wing; main-block depth in the footprint is generous vs the west-gable photo, so the portico strip is modelled open (columns) rather than as solid mass. Anchor unverified.
Frame u at -9 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="72000279"; NAME="Governor's House"; GERS="b58f40b3-b788-4124-b394-37bd696555a8"
ANG=-9; EAVE=7.4; TOTAL=11.4
WALL=[0.52, 0.3, 0.24, 1]; ROOF=[0.3, 0.3, 0.32, 1]; ACCENT=[0.14, 0.16, 0.2, 1]; TEXTURE="brick"
ANCHOR=(-75.52307682, 39.161344830000004)
FOOTPRINTS=[
 {'gersId': 'b58f40b3-b788-4124-b394-37bd696555a8', 'version': 2, 'outline': [[-75.5230189, 39.1614348], [-75.5231658, 39.1614536], [-75.5231914, 39.1613243], [-75.5231772, 39.161321], [-75.5231815, 39.16129], [-75.5230546, 39.1612734], [-75.5230489, 39.1613099], [-75.5229562, 39.1612988], [-75.5229419, 39.1613663], [-75.5230318, 39.1613762], [-75.5230189, 39.1614348]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000b00000027ac432479e152c0d93741e5a9944340af58688c7be152c026e9f582aa9443401a23c8f77be152c069465046a6944340d30039bc7be152c03a94a12aa6944340d31742ce7be152c0ff959526a59443406e4100ba79e152c07c5b559ba49443405ded17a279e152c0b18284cda5944340630f481d78e152c028716770a5944340528d4de177e152c09896a2a6a794434027f15e5a79e152c027adaef9a794434027ac432479e152c0d93741e5a9944340",-75.52307682,39.161344830000004)
T,_th=uv_transform(ANG)

def massing(s):
    s.box(-9.5,3.4,-4.0,7.2,0,0.5,mat='trim')           # high-basement plinth, main block
    # Stage 5: shallower main block (11.0 m deep, was 14.5) anchored on the
    # south portico wall; the footprint strip north of v=7.1 is the open
    # masonry terrace, not solid mass, so the roof volume matches the
    # west-gable photo's steep pitch.
    s.walls(-9.4,3.3,-3.9,7.1,0,7.4)                   # main brick block (N facade v=7.1, W gable u=-9.4)
    s.roof_gable(-9.4,3.3,-3.9,7.1,7.4,11.4,axis="u",over=0.35)
    s.box(-9.5,3.4,7.1,10.65,0,0.45,mat='trim')         # open north masonry terrace deck
    s.walls(3.3,11.0,-3.3,4.1,0,6.1)                   # east rear wing
    s.roof_gable(3.3,11.0,-3.3,4.1,6.1,8.7,axis="u",over=0.3)
    s.box(-8.1,3.2,-7.5,-3.9,0,0.45,mat='trim')        # south portico/terrace deck (footprint strip)
def openings(s):
    N=((-9.4,7.1),(3.3,7.1)); S=((3.3,-3.9),(-9.4,-3.9)); W=((-9.4,-3.9),(-9.4,7.1)); E=((3.3,7.1),(3.3,-3.9))
    for t in (0.14,0.36,0.82): s.win(N,t,1.05,1.5,3.9); s.win(N,t,1.05,4.6,6.8)
    s.win(N,0.60,1.05,4.6,6.8); s.win(N,0.60,1.25,0.5,3.6,"arch")   # north door, semicircular fanlight
    # South bays mirror the regular north rhythm; door on the hall axis
    # aligned with the north door (u=-1.78), not crowded between windows.
    for t in (0.18,0.64,0.86): s.win(S,t,1.05,1.5,3.9)
    for t in (0.18,0.40,0.64,0.86): s.win(S,t,1.05,4.6,6.8)
    s.win(S,0.40,1.2,0.5,3.5,"door")                   # south doorway (hall axis)
    for t in (0.30,0.70): s.win(W,t,1.0,1.5,3.9); s.win(W,t,1.0,4.6,6.8)
    s.win(W,0.5,0.8,8.3,9.7)                           # west attic window
    s.win(E,0.18,0.95,1.5,3.8); s.win(E,0.18,0.95,4.6,6.7)  # exposed east wall N of wing
    WS=((11.0,-3.3),(3.3,-3.3)); WE=((11.0,-3.3),(11.0,4.1)); WN=((3.3,4.1),(11.0,4.1))
    for t in (0.22,0.52,0.82): s.win(WS,t,0.95,1.3,3.4); s.win(WS,t,0.95,3.9,5.7)
    s.win(WE,0.5,0.95,1.3,3.4); s.win(WE,0.5,0.95,3.9,5.7)
    for t in (0.3,0.7): s.win(WN,t,0.95,1.3,3.4); s.win(WN,t,0.95,3.9,5.7)
def refine(s):
    s.band(-9.4,3.3,-3.9,7.1,4.15,4.38,mat='trim',off=0.08)    # belt course
    s.band(-9.4,3.3,-3.9,7.1,0.85,1.05,mat='trim',off=0.08)    # moulded watertable
    s.band(-9.4,3.3,-3.9,7.1,7.05,7.4,mat='trim',off=0.09)     # cornice
    # small north entrance porch on the terrace (north-facade photo)
    for u in (-2.7,-0.9): s.column(u,8.6,0.45,3.9,0.11)
    s.box(-3.1,-0.5,7.0,8.9,3.9,4.12,mat='trim'); s.box(-3.2,-0.4,6.95,9.0,4.12,4.28,mat='roof')
    # two-story Greek-Revival south portico: tall columns, entablature, flat roof
    for u in (-7.6,-4.6,-1.6,1.4,2.9): s.column(u,-7.15,0.45,6.9,0.17)
    s.box(-8.1,3.2,-7.5,-3.85,6.9,7.35,mat='trim')
    s.box(-8.25,3.35,-7.65,-3.8,7.35,7.55,mat='roof')
    s.rail(((-8.0,-7.3),(3.1,-7.3)),3.55,4.45,n=18)            # upper portico rail line (photo)
    s.box(-8.0,3.1,-7.35,-3.95,3.4,3.58,mat='trim')            # upper portico floor
    # east wing two-level south porches
    for u in (4.0,6.2,8.4,10.6): s.column(u,-4.55,0,5.9,0.11)
    s.box(3.6,10.9,-4.8,-3.25,0,0.3,mat='trim'); s.box(3.6,10.9,-4.8,-3.25,2.95,3.12,mat='trim'); s.box(3.6,10.9,-4.85,-3.2,5.9,6.12,mat='roof')
    s.rail(((3.8,-4.65),(10.7,-4.65)),3.12,3.95,n=14)
    # small west terrace portico (west-gable photo, right/south side)
    for v in (-3.2,-0.6): s.column(-10.55,v,0.4,3.1,0.12)
    s.box(-10.85,-9.35,-3.7,0.0,3.1,3.42,mat='trim'); s.box(-10.95,-9.3,-3.8,0.1,3.42,3.6,mat='roof')
    s.chimney(-5.5,1.6,9.2,12.15,w=0.95); s.chimney(0.6,1.6,9.2,12.15,w=0.95)  # on new ridge v=1.6
    s.chimney(8.6,0.4,7.2,9.5,w=0.8)
    s.steps(((-9.4,7.1),(3.3,7.1)),0.60,w=2.0,top=0.5,n=3)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Main eave 7.4/ridge 11.4 m (two full stories, attic, high basement; Photos north/west/south proportions); east wing eave 6.1/ridge 8.7 m. Overture height 6.49 m is below main ridge, not used as total.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
