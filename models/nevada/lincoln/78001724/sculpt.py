#!/usr/bin/env python3
"""Lincoln County Courthouse (78001724), Pioche, Nevada.
Evidence: 1871-72 Million Dollar Courthouse, rectangular ~40x60 ft (12.2x18.3 m), long axis NE, brick front facade (common bond, 3 recessed bays, stone water table, brick string course, quoins) turning to rubble stone side walls, 6/6 double-hung windows with radiating brick voussoirs, semicircular fanlight over double entry, balcony over entry (Photo 1), low parapet/gable behind. Jail rear south attached by walkway - not modelled.
Match: cand0 score 53.6, 2.4 m, 255.6 m2, named Million Dollar Courthouse; cand2 unnamed 230 m2 overlapping/offset SW is a duplicate footprint of same building - flagged, not claimed. u=28deg toward front NE (+u short facade), v NW stone side.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 28 deg.
No procedural generator; explicit dimensions from evidence above.
Stage-5 fix (2026-12-30, HELD judge): brick front vs rubble-stone sides/rear, recessed 3-bay front with pilasters/quoins/string course/water table, arched voussoir windows, semicircular fanlight disc, railed entry balcony with brackets."""
import math, sys
from pathlib import Path
REF="78001724"; NAME='Lincoln County Courthouse'; GERS="589118ce-eb5f-4f08-8855-6dd2ee556a10"
ANG=28; EAVE=8.6; TOTAL=9.8
WALL=[0.56,0.33,0.26,1]; ROOF=[0.44,0.4,0.36,1]; ACCENT=[0.16,0.17,0.19,1]; TEXTURE="brick"
ANCHOR=(-114.45275755,37.931779750000004)
FOOTPRINTS=[
 {'gersId': '589118ce-eb5f-4f08-8855-6dd2ee556a10', 'version': 2, 'outline': [[-114.4526983, 37.9318705], [-114.4528947, 37.931784], [-114.4528239, 37.9316876], [-114.4526133, 37.9317769], [-114.4526983, 37.9318705]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000001b5d4a02f99c5cc0b8cd548847f7424008420d3afc9c5cc0d177b7b244f7424038561811fb9c5cc05b0b0e8a41f74240044fc69df79c5cc08a55287744f742401b5d4a02f99c5cc0b8cd548847f74240",-114.45275755,37.931779750000004)
T,_th=uv_transform(ANG)

def massing(s):
    s.walls(-9.2,9.2,-6.1,6.1,0,8.6); s.roof_gable(-9.2,9.2,-6.1,6.1,8.6,9.8,axis='u',over=0.25)
    s.walls(-9.24,9.24,-6.14,6.14,0,8.6,mat='roof',sides='NSW')  # rubble-stone sides/rear
    s.box(8.9,9.45,-6.3,6.3,8.6,9.7,mat='wall')
def openings(s):
    for v in (-3.9,0,3.9):
     s.win(((9.2,-6.1),(9.2,6.1)),(v+6.1)/12.2,1.2,5.0,7.9,'arch')
     if v!=0: s.win(((9.2,-6.1),(9.2,6.1)),(v+6.1)/12.2,1.2,1.4,4.0,'arch')
    s.win(((9.2,-6.1),(9.2,6.1)),0.5,1.8,0.15,3.3,'rect')
    s.win(((9.2,-6.1),(9.2,6.1)),0.5,1.5,3.45,4.35,'disc')
    for u in (-6,-2,2,6):
     s.win(((9.2,6.1),(-9.2,6.1)),(9.2-u)/18.4,1.1,1.6,4.2,'arch'); s.win(((9.2,6.1),(-9.2,6.1)),(9.2-u)/18.4,1.1,5.2,7.8,'arch')
     s.win(((-9.2,-6.1),(9.2,-6.1)),(u+9.2)/18.4,1.1,1.6,4.2,'arch'); s.win(((-9.2,-6.1),(9.2,-6.1)),(u+9.2)/18.4,1.1,5.2,7.8,'arch')
def refine(s):
    # Recessed 3-bay front: pilaster strips + quoins, string course, water table
    for v in (-6.0,-1.95,1.95,6.0): s.box(9.2,9.42,v-0.28,v+0.28,0.6,8.25,mat='wall')
    for v in (-6.15,6.15):
     for i in range(6): s.box(8.75,9.45,v-0.32,v+0.32,0.7+i*1.35,1.25+i*1.35,mat='trim')
    s.band(-9.2,9.2,-6.1,6.1,4.55,4.85,mat='trim',off=0.09)
    s.band(-9.2,9.2,-6.1,6.1,0.45,0.75,mat='trim',off=0.09)
    s.band(-9.2,9.2,-6.1,6.1,8.25,8.6,mat='wall',off=0.09)
    s.box(9.2,10.7,-2.0,2.0,4.35,4.58,mat='trim')
    s.rail(((10.65,-1.95),(10.65,1.95)),4.58,5.55,n=9)
    s.rail(((9.3,-1.95),(10.65,-1.95)),4.58,5.55,n=4); s.rail(((10.65,1.95),(9.3,1.95)),4.58,5.55,n=4)
    for v in (-1.6,1.6): s.box(9.2,10.3,v-0.14,v+0.14,3.9,4.35,mat='trim')
    s.steps(((9.2,-6.1),(9.2,6.1)),0.5,w=2.6,top=0.5,n=3)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 8.6/parapet 9.8 m: tall 2-story courthouse, Photo 1 proportions.',photo_credit='NRHP nomination Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
