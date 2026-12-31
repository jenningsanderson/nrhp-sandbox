#!/usr/bin/env python3
"""83001390 Joseph Chandler House (5826 Kennett Pike, Centreville).
Evidence: Text: 'five-bay, two and one-half story, center hall plan'; 1935 'brick and stone wings which flank both sides of the original stone dwelling'; 'oriented towards the south'. Photos p.1 facade: stone main block, 2 dormers, black shutters, center door, flanking lower wings (west 2-story, east lower). Text PDF is continuation/significance only; description from photos+significance.
MATCH: Top candidate chosen: exact name 'Joseph Chandler House', point-in-footprint, score 106.7, dist 0.0 m, area 267.0 m2. Footprint ANG16: main u-5.8..6.0, west wing u-11.9..-5.8, east wing u6.0..11.8, south facade v=-8.1.
Frame u at 16 deg from east, v 90 deg CCW; anchor = footprint ring vertex-mean, never the NRHP point. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="83001390"; NAME="Joseph Chandler House"; GERS="85e749ca-8bc6-41fd-977b-6da006d24d11"
ANG=16; EAVE=6.3; TOTAL=9.2
WALL=[0.72, 0.68, 0.6, 1]; ROOF=[0.3, 0.32, 0.36, 1]; ACCENT=[0.12, 0.14, 0.13, 1]; TEXTURE="stone"
ANCHOR=(-75.618952275, 39.823990262500004)
FOOTPRINTS=[
 {'gersId': '85e749ca-8bc6-41fd-977b-6da006d24d11', 'version': 1, 'outline': [[-75.6190226, 39.8239876], [-75.6190924, 39.8239732], [-75.619058, 39.8238912], [-75.6187919, 39.8239485], [-75.6188322, 39.8240412], [-75.6188912, 39.8240268], [-75.6188992, 39.8240412], [-75.6190307, 39.8240124], [-75.6190226, 39.8239876]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000009000000089ff7109ee752c09f27f96c78e94340f0ccba359fe752c0e6632df477e94340f01472a59ee752c029bb4f4475e94340e76157499ae752c04c8bfa2477e943408d2d5ff29ae752c03f479a2e7ae943400ff2d5e99be752c08683ceb579e9434051e1630b9ce752c03f479a2e7ae9434014eef0329ee752c0cebf023d79e94340089ff7109ee752c09f27f96c78e94340",-75.618952275,39.823990262500004)
T,_th=uv_transform(ANG)

def massing(s):
    s.box(-12.0,6.1,-8.3,4.4,0,0.35,mat='trim'); s.box(6.0,12.0,-8.3,2.7,0,0.35,mat='trim')
    s.walls(-5.8,6.0,-8.1,4.2,0,6.3); s.roof_gable(-5.8,6.0,-8.1,4.2,6.3,9.2,axis="u",over=0.4)
    s.walls(-11.9,-5.8,-8.1,4.2,0,5.4); s.roof_gable(-11.9,-5.8,-8.1,4.2,5.4,7.8,axis="u",over=0.35)
    s.walls(6.0,11.8,-8.1,2.5,0,3.6); s.roof_gable(6.0,11.8,-8.1,2.5,3.6,5.6,axis="u",over=0.35)
def openings(s):
    for u in (-4.6,-2.3,2.5,4.9):
        s.win(((u-0.5,-8.1),(u+0.5,-8.1)),0.5,0.95,0.9,3.1); s.win(((u-0.5,-8.1),(u+0.5,-8.1)),0.5,0.95,3.9,5.9)
    s.win(((-0.6,-8.1),(0.7,-8.1)),0.5,1.15,0.15,2.9,"door"); s.win(((-0.6,-8.1),(0.7,-8.1)),0.5,0.95,3.9,5.9)
    for u in (-10.6,-8.8,-7.0):
        s.win(((u-0.45,-8.1),(u+0.45,-8.1)),0.5,0.85,0.9,2.8); s.win(((u-0.45,-8.1),(u+0.45,-8.1)),0.5,0.85,3.5,5.1)
    for u in (7.8,10.2): s.win(((u-0.45,-8.1),(u+0.45,-8.1)),0.5,0.85,0.9,2.9)
    for u in (-3.2,3.4): s.dormer(u,-6.4,"S",6.15,w=1.1,h=1.35,depth=1.5)
    for u in (-4.0,0.1,4.2): s.win(((u-0.45,4.2),(u+0.45,4.2)),0.5,0.85,1.2,3.2); s.win(((u-0.45,4.2),(u+0.45,4.2)),0.5,0.85,4.0,5.9)
def refine(s):
    s.band(-5.8,6.0,-8.1,4.2,6.05,6.32,mat='trim',off=0.09)
    for u in (-4.6,-2.3,2.5,4.9,-10.6,-8.8,-7.0):
        for h0,h1 in ((0.9,3.1),(3.9,5.9)):
            if u<-6 and h1>5.4: continue
            s.box(u-0.85,u-0.55,-8.28,-8.12,h0,h1,mat='accent'); s.box(u+0.55,u+0.85,-8.28,-8.12,h0,h1,mat='accent')
    s.chimney(-5.2,-1.9,8.2,10.0,w=0.85); s.chimney(5.4,-1.9,8.2,10.0,w=0.85); s.chimney(-11.2,-1.9,6.8,8.5,w=0.8)
    s.steps(((-0.6,-8.1),(0.7,-8.1)),0.5,w=1.8,top=0.35,n=2)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Main eave 6.3/ridge 9.2 m (2.5-story, Photos p.1 proportions); wings lower.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
