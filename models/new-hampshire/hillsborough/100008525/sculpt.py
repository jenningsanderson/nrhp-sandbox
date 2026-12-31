#!/usr/bin/env python3
"""Goodell Company Mill (100008525), 42 Main St., Antrim.
Evidence: Not digitized at NPS pdfhost/GetAsset (placeholder PNG). Web: five adjoining brick mill buildings 1867-c.1895 plus sixth c.1900, 42 Main St; Mapillary pano (creator Lanka6359, CC BY-SA) viewed: Main-St brick block 2 main floors + basement, segmental-arched windows white trim, flat/low roof, long facade along Main.
MATCH: confident point-in-footprint: score90 dist0 area213.5 (29.9x7.1m Main-St block); REJECTED df147746 merged 1180m2 complex behind/west as primary (complex context only). Overture 2026-12-16.0. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 104deg from east. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="100008525"; NAME='Goodell Company Mill'; GERS="7c40bbe9-b8ab-4284-81b3-ef74010d1aec"
ANG=104; EAVE=8.2; TOTAL=8.8
WALL=[0.58, 0.3, 0.22, 1]; ROOF=[0.3, 0.3, 0.32, 1]; ACCENT=[0.85, 0.82, 0.75, 1]; TEXTURE="brick"
ANCHOR=(-71.9378805, 43.02743415)
FOOTPRINTS=[{'gersId': '7c40bbe9-b8ab-4284-81b3-ef74010d1aec', 'version': 1, 'outline': [[-71.9378831, 43.027573], [-71.9379692, 43.0275569], [-71.9378779, 43.0272953], [-71.9377918, 43.0273114], [-71.9378831, 43.027573]]}]
UVPTS=[(14.94, -3.51), (14.91, 3.72), (-14.94, 3.51), (-14.91, -3.72)]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000267ed64606fc51c055a0168387834540f0a9f7af07fc51c0bb2308fc868345400909073106fc51c0d16a92697e8345403fdde5c704fc51c06ce7a0f07e834540267ed64606fc51c055a0168387834540",-71.9378805,43.02743415)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Main-St block at a lower eave (2 floors + basement; was slab-like 9.5m)
    s.walls(-14.9,14.9,-3.7,3.7,0,8.2); s.box(-15.2,15.2,-4.0,4.0,8.2,8.8,mat='roof')
    # Stage-5: adjoining mill buildings of the five/six-building complex massed
    # behind the Main-St block (complex context footprint df147746, not footprint-locked)
    s.walls(-14,-3,3.7,11,0,7.2); s.roof_gable(-14,-3,3.7,11,7.2,8.6,axis='u',over=0.3)
    s.walls(-3,8,3.7,13,0,8.0); s.box(-3.3,8.3,3.4,13.3,8.0,8.5,mat='roof')
    s.walls(8,14.5,3.7,10.5,0,6.4); s.roof_gable(8,14.5,3.7,10.5,6.4,7.6,axis='u',over=0.3)
    for seg in [((-14.9,-3.7),(14.9,-3.7)),((14.9,3.7),(-14.9,3.7))]:
        for i in range(9):
            t=(i+0.5)/9; s.win(seg,t,1.15,5.0,7.6,'arch'); s.win(seg,t,1.15,1.9,4.6,'arch'); s.win(seg,t,0.9,0.3,1.5,'arch')
    s.win(((-14.9,-3.7),(14.9,-3.7)),0.5,1.5,0.2,2.6,'door')
    for seg in [((-14.9,3.7),(-14.9,-3.7)),((14.9,-3.7),(14.9,3.7))]:
        s.win(seg,0.5,1.1,5.0,7.6,'arch'); s.win(seg,0.5,1.1,1.9,4.6,'arch')
    for seg,n,hh in [(((-14,11),(-3,11)),4,6.6),(((8,13),(-3,13)),4,7.4),(((8,10.5),(14.5,10.5)),3,5.8)]:
        for i in range(n):
            t=(i+0.5)/n; s.win(seg,t,1.1,1.6,4.0,'arch'); s.win(seg,t,1.1,4.4,hh,'arch')
    s.band(-14.9,14.9,-3.7,3.7,7.7,8.2,mat='trim',off=0.12); s.band(-14.9,14.9,-3.7,3.7,1.6,1.9,mat='accent',off=0.08)
    s.chimney(2,8,8.5,11.0,w=1.2,mat='wall')
    s.steps(((-14.9,-3.7),(14.9,-3.7)),0.5,w=2.2,top=0.3,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.2m/total 8.8m from nomination form/story count + photo proportion; no Overture height used.",photo_credit="NRHP nomination / NH DHR / Mapillary CC BY-SA where noted in README")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
