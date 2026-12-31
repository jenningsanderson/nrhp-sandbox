#!/usr/bin/env python3
"""83001398 Meteer Store House (325 Paper Mill Rd., Newark).
Evidence: Text D: 'stone, one-and-a-half-story, gable-roofed building set into the side of a slight hill. Its walls are constructed of uncoursed rubble fieldstone with emphasized structural quoining. A stone marker inscribed "T.M. 1808" is set into the north gable. The building is entered at the lower grade level on the south endwall through a single door. Two sash windows light the building - one on the south and one on the east elevation. A pair of garage doors have been installed on the north elevation'. Photos: east elevation, 3/4 from west showing garage doors + small window.
MATCH: REASSIGNED from wrong NRHP point: top candidate 'Newark Opera House' (score 34.7, dist 5.3 m, area 576 m2) and all Main-St candidates rejected — nomination is 325 Paper Mill Rd between road and White Clay Creek, ~970 m north. Chosen exact-name 'Meteer Storehouse' gers 1e06ac3d v2 from Overture 2026-12-16.0 cache at 39.691955,-75.750082, area ~57.1 m2, height 3.64 m. Footprint ANG42: u-3.47..3.47 (NE-SW), v-4.12..4.13 (NW-SE ridge); north gable = +v end.
Frame u at 42 deg from east, v 90 deg CCW; anchor = footprint ring vertex-mean, never the NRHP point. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="83001398"; NAME="Meteer Store House"; GERS="1e06ac3d-0463-457d-8b94-a0295d577ea7"
ANG=42; EAVE=3.4; TOTAL=5.4
WALL=[0.55, 0.5, 0.44, 1]; ROOF=[0.3, 0.29, 0.28, 1]; ACCENT=[0.2, 0.16, 0.12, 1]; TEXTURE="stone"
ANCHOR=(-75.750088075, 39.691968349999996)
FOOTPRINTS=[
 {'gersId': '1e06ac3d-0463-457d-8b94-a0295d577ea7', 'version': 2, 'outline': [[-75.750086, 39.6919199], [-75.7500257, 39.6919616], [-75.7500901, 39.6920168], [-75.7501505, 39.6919751], [-75.750086, 39.6919199]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000005000000ffcbb56801f052c0cef9ced490d84340352acb6b00f052c03e0b9d3292d843406a23e87901f052c02b24aa0194d84340ff243e7702f052c0bb12dca392d84340ffcbb56801f052c0cef9ced490d84340",-75.750088075,39.691968349999996)
T,_th=uv_transform(ANG)

def massing(s):
    s.box(-3.6,3.6,-4.25,4.25,0,0.3,mat='trim')
    s.walls(-3.45,3.45,-4.1,4.1,0,3.4); s.roof_gable(-3.45,3.45,-4.1,4.1,3.4,5.4,axis="v",over=0.35)
def openings(s):
    s.win(((-1.5,4.1),(1.5,4.1)),0.5,2.7,0.1,2.65,"door")  # north garage doors
    s.win(((-0.45,4.1),(0.45,4.1)),0.5,0.8,3.7,4.7)  # gable window above
    s.win(((-1.9,-4.1),(-0.7,-4.1)),0.5,1.05,0.1,2.5,"door")  # south single door
    s.win(((0.7,-4.1),(1.9,-4.1)),0.5,1.0,1.2,2.7)  # south sash
    s.win(((3.45,-0.6),(3.45,0.6)),0.5,1.0,1.3,2.8)  # east sash
    s.win(((-3.45,-0.5),(-3.45,0.5)),0.5,0.85,1.5,2.8)
def refine(s):
    s.box(-0.55,0.55,4.08,4.28,4.85,5.3,mat='trim')  # T.M. 1808 datestone (lettering not modelled)
    for u,v in ((-3.45,-4.1),(3.45,-4.1),(-3.45,4.1),(3.45,4.1)):
        for h0 in (0.3,1.3,2.3): s.box(u-0.32,u+0.32,v-0.32,v+0.32,h0,h0+0.75,mat='trim')  # quoining
    s.band(-3.45,3.45,-4.1,4.1,3.22,3.42,mat='trim',off=0.07)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.4/ridge 5.4 m (1.5-story stone storehouse, Photos pp.1-2; Overture height 3.64 m ~eave).",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
