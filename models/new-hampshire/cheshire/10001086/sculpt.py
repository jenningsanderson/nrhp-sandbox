#!/usr/bin/env python3
"""Shedd--Porter Memorial Library (10001086), 3 Main St, Alstead.
Evidence read/seen: NPS Text Section 7 read (Photos PDF not digitized; photo referenced in text): Shedd-Porter Memorial Library, white granite ashlar over brick, about 57ft wide x 53ft deep, single tall story above elevated basement, projecting front/rear pavilions, granite plinth, full entablature + granite parapet with copper anthemia screen, quoins, east facade central entrance in pavilion projecting 6-7ft, pedimented Ionic aedicule with two monolithic granite Ionic columns, mahogany double doors glazed transom, wide flanking windows, 18ft-wide flight of nine granite steps from Main St.
MATCH: Top candidate 0c3df498 score38.2 dist1.8m area240m2 bbox16.5x17.6m matching 57x53ft; neighbours 34m+ rejected. Identity: confident (score>=34).
Frame: u at 0deg from east, v north-ish; explicit individual dimensions below, no procedural generator.
Anchor = footprint ring vertex-mean, never NRHP point."""
import math, sys
from pathlib import Path
REF="10001086"; NAME='Shedd--Porter Memorial Library'; GERS="0c3df498-8406-4c76-880f-07951076e9dc"
ANG=0; EAVE=6.6; TOTAL=7.9
WALL=[0.86, 0.85, 0.82, 1]; ROOF=[0.45, 0.47, 0.46, 1]; ACCENT=[0.55, 0.42, 0.32, 1]; TEXTURE="stone"
ANCHOR=(-72.36168368333334,43.149129200000004)
FOOTPRINTS=[{'gersId': '0c3df498-8406-4c76-880f-07951076e9dc', 'version': 4, 'outline': [[-72.3616401, 43.1492223], [-72.3618089, 43.149218], [-72.3618016, 43.1490636], [-72.3616078, 43.1490685], [-72.3616093, 43.1491017], [-72.3616344, 43.1491011], [-72.3616401, 43.1492223]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000059b841c251752c0bd2a61b719934540b63984e0271752c0bdfc4e9319934540fee8e5c1271752c013831b8414934540a0be0a95241752c0902e36ad149345407c5b559b241752c096a3b6c315934540f3469c04251752c01926aebe15934540059b841c251752c0bd2a61b719934540",-72.36168368333334,43.149129200000004)
T,_th=uv_transform(ANG)
def massing(s):
 s.walls(-7.6,5.6,-8.4,8.4,0,EAVE); s.box(-7.9,5.9,-8.7,8.7,EAVE,7.15,mat='trim')
 s.walls(5.6,7.6,-3.6,3.6,0,EAVE); s.box(5.4,7.9,-3.9,3.9,EAVE,7.15,mat='trim')
 s.walls(-9.2,-7.6,-3.2,3.2,0,5.8); s.box(-9.4,-7.4,-3.5,3.5,5.8,6.25,mat='trim')
 s.prism([(5.6,-3.9),(5.6,3.9),(8.6,0)],7.15,7.2,mat='trim')
def openings(s):
 E=((7.6,-3.6),(7.6,3.6)); N=((-7.6,8.4),(5.6,8.4)); S=((5.6,-8.4),(-7.6,-8.4))
 s.win(E,0.5,1.9,1.5,5.4,'door')
 for t in (0.18,0.82): s.win(((5.6,-8.4),(5.6,8.4)),t,2.0,2.0,5.6)
 for t in (0.22,0.5,0.78): s.win(N,t,1.7,2.0,5.6); s.win(S,t,1.7,2.0,5.6)
 for t in (0.25,0.75): s.win(N,t,1.1,0.35,1.35); s.win(S,t,1.1,0.35,1.35)
def refine(s):
 for v in (-2.5,2.5): s.column(8.15,v,1.45,6.6,0.34)
 s.box(5.6,8.7,-3.9,3.9,6.6,7.15,mat='trim')
 s.band(-7.6,5.6,-8.4,8.4,0,1.45,mat='trim',off=0.16); s.band(-7.6,5.6,-8.4,8.4,6.05,6.6,mat='trim',off=0.13)
 s.steps(((7.6,-3.6),(7.6,3.6)),0.5,w=5.5,top=1.45,n=9)
 for v in (-3.4,0,3.4): s.box(7.9,8.3,v-0.28,v+0.28,7.15,7.9,mat='trim')
def build():
 s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.6m/total 7.9m parapet from tall single story + basement form in Section 7; no Overture height used.',photo_credit='NPS nomination Text PDF (Photos not digitized)')
def main():
 print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
 main()
