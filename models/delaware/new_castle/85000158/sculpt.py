#!/usr/bin/env python3
"""Wilmington Savings Fund Society (838 N. Market St., Wilmington).
Evidence: 1920 Neo-Classical bank, 3-story rectangular, limestone-faced masonry, granite water table; portico Egyptian Revival columns N/E/W facades, solid smooth ashlar corners, large recessed metal windows behind columns; Market entrance limestone surround ornate denticulated pediment lintel, twin steel/glass doors; denticulated cornice, engraved sign band + rosettes over columns, flat roof balustrade. 1963 3-story office wing south end, large aluminium central window, flat roof parapet ornate cornice, compatible materials. Photo p1: Market front 4 columns/3 tall windows, long 9th St colonnade ~9 bays, balustrade.
MATCH: Top candidate exact name score115 point-in 1686.5m2; 26.3x64.4m = 86.6x210.5ft boundary exactly. Identity confident. Temple/wing split within single footprint inferred (wing south ~1/3).
Frame u at -28 deg (depth ESE from Market/Poplar), v NE along front; anchor = footprint ring vertex-mean, never NRHP point. Bespoke, explicit dims."""
import sys
from pathlib import Path
REF="85000158"; NAME='Wilmington Savings Fund Society'; GERS="9fae5002-87d7-40c1-b00b-800c9a760dc2"
ANG=-28; EAVE=12.4; TOTAL=13.4
WALL=[0.86, 0.82, 0.72, 1]; ROOF=[0.4, 0.38, 0.34, 1]; ACCENT=[0.22, 0.26, 0.3, 1]; TEXTURE="stone"
ANCHOR=(-75.5480962, 39.7443246)
FOOTPRINTS=[{'gersId': '9fae5002-87d7-40c1-b00b-800c9a760dc2', 'version': 1, 'outline': [[-75.5483568, 39.7445636], [-75.5484993, 39.7443539], [-75.547833, 39.7440864], [-75.5476957, 39.7442945], [-75.5483568, 39.7445636]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000500000082a21e4718e352c061e52bdc4ddf434040d8ce9c1ae352c0359314fd46df4340daaa24b20fe352c0feb220393edf43403bea43720de352c0dd0bcc0a45df434082a21e4718e352c061e52bdc4ddf4340',ANCHOR[0],ANCHOR[1])
T,_th=uv_transform(ANG)

def massing(s):
    # u=depth east from Market, v=width: v+ north(9th), v- south wing end
    s.walls(-32.1,32.3,-4.5,13.0,0,12.4)  # 1920 temple block (north 2/3)
    s.walls(-32.1,32.3,-13.0,-4.5,0,11.0)  # 1963 south office wing
    s.box(-32.1,32.3,-4.5,13.0,12.4,12.7,mat='roof'); s.box(-32.1,32.3,-13.0,-4.5,11.0,11.3,mat='roof')
def openings(s):
    F=((-32.1,-4.5),(-32.1,13.0))  # Market temple front
    s.win(F,0.5,2.4,0.1,4.2,"door")
    for t in (0.2,0.5,0.8): s.win(F,t,3.0,4.8,10.6)
    W=((-32.1,-13.0),(-32.1,-4.5))  # wing Market front
    s.win(W,0.5,4.2,3.4,9.6); s.win(W,0.5,1.8,0.1,3.0,"door")
    N=((-32.1,13.0),(32.3,13.0))  # 9th St colonnade
    for i in range(9): s.win(N,(i+0.5)/9,3.4,2.2,10.6)
    E=((32.3,-4.5),(32.3,13.0))  # King St
    for t in (0.25,0.55,0.85): s.win(E,t,3.0,2.2,10.6)
    S=((-32.1,-13.0),(32.3,-13.0))
    for i in range(7): s.win(S,(i+0.5)/7,3.2,2.4,9.4)
def refine(s):
    for v in (-2.2,2.6,7.4,11.6): s.column(-32.9,v,0.6,11.2,0.42)  # Market Egyptian columns
    for i in range(10): s.column(-28+i*6.6,13.85,0.6,11.2,0.42)  # 9th colonnade
    for v in (-1.5,4.2,9.9): s.column(33.1,v,0.6,11.2,0.42)  # King
    s.band(-32.1,32.3,-4.5,13.0,11.2,12.4,mat='trim',off=0.35)  # entablature/sign band/cornice
    s.band(-32.1,32.3,-13.0,-4.5,10.2,11.0,mat='trim',off=0.25)
    s.band(-32.1,32.3,-13.0,13.0,0,0.7,mat='accent',off=0.12)  # granite water table
    # balustrade: rails + balusters on temple roof edge
    s.rail(((-32.1,13.0),(32.3,13.0)),12.7,13.4,n=28); s.rail(((-32.1,-4.5),(-32.1,13.0)),12.7,13.4,n=10)
    s.box(-32.9,-31.9,1.6,6.9,4.2,5.0,mat='trim')  # entrance pediment lintel block

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 12.4 total 13.4 m from nomination storeys/photo proportions; see README.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
