#!/usr/bin/env python3
"""Las Vegas Mormon Fort (900 Las Vegas Blvd., N., Las Vegas).
Evidence: Las Vegas Mormon Fort (1855 adobe fort, 900 Las Vegas Blvd N). NPS Text + Photos (east side, south end) viewed: fort originally 150-190 ft square, 14 ft adobe walls 2 ft thick at base tapering to 1 ft; only ~75 ft of original structure remains, protected by canopy/temporary protective roof on posts, ten later windows, three doors, museum use in part. Modelled as surviving long adobe block under flat canopy, NOT the full fort square or later visitor complex.
MATCH: REASSIGNED assumptive: top f1cb5321 (3288 m2) is Las Vegas Natural History Museum, rejected; chosen 930e589b, 192 m2, 17.6x10.8 m, 17.4 m from NRHP point (<=25 m), long block convergent with ~75 ft surviving adobe structure. Adjacent 3a54c096 to north treated as later complex, not modelled. Duplicate: 78003379 boundary increase is same building/GERS - grouped, no second model. Anchor unverified.
Frame u at 0 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="72000764"; NAME='Las Vegas Mormon Fort'; GERS="930e589b-b992-463a-b295-e219ddc1cad2"
ANG=0; EAVE=3.6; TOTAL=4.4
WALL=[0.76, 0.66, 0.52, 1]; ROOF=[0.55, 0.5, 0.44, 1]; ACCENT=[0.35, 0.28, 0.2, 1]; TEXTURE="stone"
ANCHOR=(-115.1330871, 36.1804579)
FOOTPRINTS=[
 {'gersId': '930e589b-b992-463a-b295-e219ddc1cad2', 'version': 1, 'outline': [[-115.1329941, 36.1804014], [-115.1329932, 36.1804992], [-115.133043, 36.1804996], [-115.1331557, 36.1805003], [-115.1331894, 36.1805005], [-115.1331903, 36.1804026], [-115.133044, 36.1804017], [-115.1329941, 36.1804014]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000008000000e783aff982c85cc08993a06417174240c925e9f582c85cc0227a08991a1742408d7dc9c683c85cc07578639c1a174240aa317c9f85c85cc087b542a21a174240214bd52c86c85cc0b134f0a31a1742403ea99b3086c85cc0838eb16e17174240753bfbca83c85cc047d2246717174240e783aff982c85cc08993a06417174240",-115.1330871,36.1804579)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,kind="rect",mat="accent"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind,mat)
    s.box(-8.6,9.4,-4.8,6.4,0,0.35,mat='trim')
    s.walls(-8.2,9.0,-2.8,3.2,0.35,3.6)  # surviving adobe block
    s.box(-9.2,10.0,-4.4,4.8,4.05,4.4,mat='roof')  # protective canopy
    s.walls(-8.2,9.0,-2.8,3.2,3.6,3.85,sides='NESW')  # parapet remnant
    W((-8.2,-2.8),(9.0,-2.8),[0.16,0.38,0.62,0.85],0.85,1.2,2.7)
    W((-8.2,-2.8),(9.0,-2.8),[0.5],1.0,0.35,2.6,'door')
    W((9.0,-2.8),(9.0,3.2),[0.5],0.9,0.35,2.6,'door')  # south-end door in photo
    W((-8.2,3.2),(9.0,3.2),[0.2,0.45,0.7,0.9],0.85,1.2,2.7)
    W((-8.2,3.2),(-8.2,-2.8),[0.5],0.85,1.2,2.7)
    for u in (-8.6,-3.0,2.6,9.4):
        s.column(u,-4.1,0,4.05,0.13); s.column(u,4.5,0,4.05,0.13)  # canopy posts
    s.band(-8.2,9.0,-2.8,3.2,0.35,0.8,mat='accent',off=0.05)  # stone foundation band

    # Stage-5 fix: documented ten windows / three doors, tapered adobe walls,
    # canopy posts/beams. Battered base skirt + course bands read as taper;
    # identity of the chosen block vs the later complex remains unverified.
    s.box(-8.45,9.25,-3.05,3.45,0.35,1.15,mat='wall')  # battered adobe base
    s.band(-8.2,9.0,-2.8,3.2,1.12,1.28,mat='accent',off=0.14)
    s.band(-8.2,9.0,-2.8,3.2,2.72,2.86,mat='trim',off=0.06)  # lintel course
    W((-8.2,3.2),(9.0,3.2),[0.83],0.85,1.2,2.7)  # tenth window (later openings)
    W((-8.2,3.2),(-8.2,-2.8),[0.82],0.95,0.35,2.6,'door')  # third door, west end
    for u in (-8.6,-5.8,-3.0,-0.2,2.6,5.4,9.4):
        s.column(u,-4.1,0,4.05,0.12); s.column(u,4.5,0,4.05,0.12)
    s.box(-9.1,9.9,-4.28,-3.92,3.78,4.06,mat='accent')  # canopy beams
    s.box(-9.1,9.9,4.32,4.68,3.78,4.06,mat='accent')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Adobe wall eave 3.6 m, canopy top 4.4 m from photos (single-story remnant under protective roof); original 14 ft walls noted, not current remnant height. Overture height 5.39 m rejected.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
