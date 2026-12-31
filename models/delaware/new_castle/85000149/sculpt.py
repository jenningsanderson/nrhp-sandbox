#!/usr/bin/env python3
"""Delmarva Power and Light Building (600 N. Market St., Wilmington).
Evidence: 1932 Art Deco, 4 stories + 1954 5th-floor penthouse, L plan; Indiana limestone 1st floor, granite foundation/piers, central Market doorway with lightning-bolt transom, display windows, smaller corner windows; 6th St pilaster bands + display windows; floors 2-4 light brick, five triangular fluted limestone pilasters forming recessed central Market bay, corner piers with Deco capitals, 4/4 bronze double-hung; plain brick penthouse triple windows; flat roof parapet concrete cap; painted deep cream. Photos PDF NOT digitized - text only.
MATCH: Top candidate, point-in-footprint score 90, dist 0, 833.9 m2 vs .22ac parcel; Overture name is current occupant Delaware College of Art and Design, height 13.65/floors 4 corroborates main block. L footprint u-29.2..17.4 v-13.8..10.1 with NE notch.
Frame u at -28 deg (depth ESE from Market/Poplar), v NE along front; anchor = footprint ring vertex-mean, never NRHP point. Bespoke, explicit dims."""
import sys
from pathlib import Path
REF="85000149"; NAME='Delmarva Power and Light Building'; GERS="16d5bbba-bb69-4ff5-be4b-5d51066e1383"
ANG=-28; EAVE=13.6; TOTAL=16.4
WALL=[0.85, 0.78, 0.64, 1]; ROOF=[0.35, 0.33, 0.3, 1]; ACCENT=[0.25, 0.22, 0.18, 1]; TEXTURE="brick"
ANCHOR=(-75.54978088333333, 39.741915983333335)
FOOTPRINTS=[{'gersId': '16d5bbba-bb69-4ff5-be4b-5d51066e1383', 'version': 2, 'outline': [[-75.5500657, 39.7420629], [-75.5501569, 39.7419289], [-75.5496738, 39.7417371], [-75.549548, 39.7419237], [-75.5496057, 39.7419454], [-75.5496352, 39.7418979], [-75.5500657, 39.7420629]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000007000000b009c44634e352c09789c7eafbde4340cd4a49c535e352c087bab486f7de4340f49d04db2de352c06d5dc53df1de434043e55fcb2be352c04cd0155bf7de43407ecc62bd2ce352c075351e11f8de4340bf2e1e392de352c04cbca882f6de4340b009c44634e352c09789c7eafbde4340',ANCHOR[0],ANCHOR[1])
T,_th=uv_transform(ANG)

POLY=[(-29.1,-13.8),(-29.1,3.5),(11.9,3.5),(11.9,10.0),(17.3,10.0),(17.3,-13.8)]  # L footprint edges in uv
def massing(s):
    # Stage-5: L fitted to 833.9 m2 footprint (main 41x17.3 + wing 5.4x23.8 = 838 m2;
    # 17.3 m Market front vs 58 ft parcel), not the old bounding L (~1,076 m2)
    s.walls(-29.1,11.9,-13.8,3.5,0,13.6); s.walls(11.9,17.3,-13.8,10.0,0,13.6)
    s.box(-29.1,11.9,-13.8,3.5,13.6,13.85,mat='roof'); s.box(11.9,17.3,-13.8,10.0,13.6,13.85,mat='roof')
    s.walls(-24.0,2.0,-10.0,0.0,13.6,16.1)  # smaller setback 1954 penthouse
    s.box(-24.0,2.0,-10.0,0.0,16.1,16.4,mat='roof')
def openings(s):
    F=((-29.4,-13.8),(-29.4,3.5))  # Market front, 17.3 m vs 58 ft parcel frontage
    s.win(F,0.5,2.2,0.1,3.6,"door")
    for t in (0.22,0.36,0.64,0.78): s.win(F,t,2.4,0.7,3.9)  # two display windows each side
    for t in (0.07,0.93): s.win(F,t,1.1,1.0,3.6)  # smaller corner windows
    # upper floors equal height (no compressed top floor); windows between pilasters
    for h0,h1 in ((5.3,7.3),(8.25,10.25),(11.2,13.2)):
        for v in (-12.9,-10.6,-7.0,-3.3,0.5,2.9):
            s.win(F,(v+13.8)/17.3,1.15,h0,h1)
    S=((-29.1,-13.8),(17.3,-13.8))  # Sixth St side
    for i in range(8): s.win(S,(i+0.5)/8,3.2,0.7,3.9)
    for h0,h1 in ((5.3,7.3),(8.25,10.25),(11.2,13.2)):
        for i in range(10): s.win(S,(i+0.5)/10,1.2,h0,h1)
    N=((11.9,3.5),(-29.1,3.5))  # north wall of main block
    for h0,h1 in ((5.3,7.3),(8.25,10.25)):
        for i in range(7): s.win(N,(i+0.5)/7,1.2,h0,h1)
    E=((17.3,-13.8),(17.3,10.0))  # east wing end
    for h0,h1 in ((5.3,7.3),(8.25,10.25),(11.2,13.2)):
        for i in range(4): s.win(E,(i+0.5)/4,1.2,h0,h1)
    P=((-24.0,-10.0),(-24.0,0.0))
    for t in (0.25,0.5,0.75): s.win(P,t,2.4,14.3,15.7)  # penthouse triple windows, Market
    Q=((-24.0,-10.0),(2.0,-10.0))
    for t in (0.25,0.5,0.75): s.win(Q,t,2.4,14.3,15.7)  # penthouse windows, Sixth St
def refine(s):
    # Indiana-limestone ground floor (smooth trim) vs light brick above, all elevations
    for i in range(len(POLY)):
        a,b=POLY[i],POLY[(i+1)%len(POLY)]
        s.seg(a,b,0,4.3,mat='trim',off=0.03)       # limestone first floor
        s.seg(a,b,0,0.7,mat='accent',off=0.06)     # granite foundation
        s.seg(a,b,4.3,4.75,mat='trim',off=0.09)    # limestone cap band
        s.seg(a,b,13.25,13.6,mat='trim',off=0.09)  # parapet concrete cap
    # projecting flanking bays leave the central Market bay recessed between pilasters
    s.box(-29.38,-29.12,-13.8,-8.9,4.75,13.25,mat='wall')
    s.box(-29.38,-29.12,-1.4,3.5,4.75,13.25,mat='wall')
    for v in (-12.3,-8.9,-5.15,-1.4,2.35):  # five triangular fluted limestone pilasters
        s.prism([(-29.12,v-0.48),(-29.12,v+0.48),(-29.78,v)],4.75,13.25,mat='trim',cap='trim')
        s.box(-29.7,-29.1,v-0.55,v+0.55,12.85,13.25,mat='trim')  # floral capital block
    for v in (-13.45,3.15):  # corner piers with Deco capitals
        s.box(-29.5,-29.1,v-0.35,v+0.35,4.75,13.25,mat='wall')
        s.box(-29.62,-29.05,v-0.5,v+0.5,12.7,13.25,mat='trim')
    for u in range(-24,16,6): s.box(u-0.3,u+0.3,-14.05,-13.6,0.7,4.3,mat='trim')  # 6th pilaster bands
    s.box(-29.6,-29.15,-6.6,-3.7,3.65,4.3,mat='accent')  # lightning-bolt transom panel over door

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 13.6 total 16.4 m from nomination storeys/photo proportions; see README.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
