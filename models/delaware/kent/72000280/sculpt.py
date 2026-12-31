#!/usr/bin/env python3
"""Town Point (Kitts Hummock Rd., Dover). Evidence: NPS Text Sec.7 + Photos pp.1-8 viewed. Sec.7: built in three phases - two-room central-hall main portion, one-room kitchen, frame second story covering both; first portion three-bay brick with basement, stepped water tables, brick gables covered by second-story clapboards; one-story kitchen added to east end extending it by two bays; five-bay frame second story built early 19th c. with frame stoop on main north doorway and 6-over-6 sash; outside bulkhead cellar stair on north wall; three chimney stacks. Photos: brick ground floor, dark weathered clapboard upper floor and gables, five bays, two front doors, arched basement windows, three chimneys.
MATCH: Only candidate, score 36.2, dist 3.8 m, area 134.5 m2, 19.7x6.8 m rectangle - size/bay rhythm fit the five-bay house (kitchen bays at the nominal-east/SE end). Front (south) facade modelled on the SW long side per Photo p.1 caption (view from southwest). Anchor unverified.
Frame u at -59 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="72000280"; NAME="Town Point"; GERS="6916ee3e-a1f3-462b-9cb5-90c950462a9a"
ANG=-59; EAVE=6.0; TOTAL=8.3
WALL=[0.5, 0.29, 0.23, 1]; ROOF=[0.44, 0.38, 0.32, 1]; ACCENT=[0.13, 0.14, 0.16, 1]; TEXTURE="brick"
ANCHOR=(-75.42857925, 39.081469575)
FOOTPRINTS=[
 {'gersId': '6916ee3e-a1f3-462b-9cb5-90c950462a9a', 'version': 1, 'outline': [[-75.4286039, 39.0815619], [-75.4286717, 39.0815307], [-75.4285546, 39.0813773], [-75.4284868, 39.0814084], [-75.4286039, 39.0815619]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000005000000095c0d3f6edb52c0c08cce9e708a4340200e6d5b6fdb52c05c0f15996f8a434039e345706ddb52c0821145926a8a43402231e6536cdb52c052cf27976b8a4340095c0d3f6edb52c0c08cce9e708a4340",-75.42857925,39.081469575)
T,_th=uv_transform(ANG)

def massing(s):
    s.box(-10.0,10.0,-3.5,3.5,0,0.4,mat='trim')        # basement plinth / water table
    s.walls(-9.9,9.9,-3.4,3.4,0,3.2)                   # brick first story (3-bay main + 2-bay kitchen, u>2)
    s.walls(-9.9,9.9,-3.4,3.4,3.2,6.0,mat='accent')    # dark clapboard frame second story + gables
    s.roof_gable(-9.9,9.9,-3.4,3.4,6.0,8.3,axis="u",over=0.3,gable="accent")
def openings(s):
    F=(( -9.9,-3.4),(9.9,-3.4)); B=((9.9,3.4),(-9.9,3.4))
    bays=[-7.9,-3.95,0.0,3.95,7.9]
    for u in bays: s.win(F,(u+9.9)/19.8,0.95,3.75,5.55)          # upper 6-over-6 sash, 5 bays
    for u in (-7.9,0.0,7.9): s.win(F,(u+9.9)/19.8,0.95,1.15,2.85)
    for u in (-3.95,3.95): s.win(F,(u+9.9)/19.8,1.1,0.35,2.6,"door")
    for u in (-7.9,0.0,7.9): s.win(F,(u+9.9)/19.8,0.8,0.08,0.75,"arch")  # arched basement windows
    for u in bays: s.win(B,(9.9-u)/19.8,0.95,3.75,5.55)
    for u in (-7.9,0.0,3.95,7.9): s.win(B,(9.9-u)/19.8,0.95,1.15,2.85)
    s.win(B,(9.9+3.95)/19.8,1.1,0.35,2.6,"door")                 # main north doorway
    W=((-9.9,3.4),(-9.9,-3.4)); E=((9.9,-3.4),(9.9,3.4))
    s.win(W,0.5,0.8,1.2,2.7); s.win(W,0.5,0.7,6.7,7.7)
    s.win(E,0.5,0.8,1.2,2.7); s.win(E,0.5,0.7,6.7,7.7)
def refine(s):
    s.band(-9.9,9.9,-3.4,3.4,3.05,3.28,mat='trim',off=0.07)      # story division / water table
    s.band(-9.9,9.9,-3.4,3.4,0.55,0.72,mat='trim',off=0.07)      # stepped water table
    for u in (-8.6,0.4,8.6): s.chimney(u,0,7.0,9.15,w=0.85)      # three stacks (photo)
    # frame stoop at north doorway + bulkhead cellar stair
    s.box(-5.1,-2.8,3.4,4.5,0,0.35,mat='trim')
    for u in (-4.9,-3.0): s.column(u,4.3,0.35,2.75,0.09)
    s.roof_shed_v(-5.1,-2.8,3.35,4.55,3.05,2.75,over=0.12)
    s.box(1.2,3.2,3.4,4.6,0,0.8,mat='roof')                      # bulkhead
    s.steps(((-9.9,-3.4),(9.9,-3.4)),0.30,w=1.8,top=0.35,n=2)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Brick first story to 3.2 m, frame second story eave 6.0 m, ridge 8.3 m from Photos pp.1,3 proportions (five-bay, 19.7 m long footprint). No Overture height.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
