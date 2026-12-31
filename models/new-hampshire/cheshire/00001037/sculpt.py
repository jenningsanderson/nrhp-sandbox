#!/usr/bin/env python3
"""Peck--Porter House (00001037), Main St., jct. with Middle St., Walpole.
Evidence read/seen: NPS Text Section 7 read + Photos PDF p.1 viewed: 1839 Greek Revival 2-story clapboard, east 3-bay facade, pedimented prostyle portico on four 2-story fluted Doric columns, flushboard pediment with semi-elliptical louvered fan, single-story columned side porches N+S, slate roof, tall brick chimneys at three corners, sidehall entry north end with sidelights+transom, triple-hung 6/6/6 first-floor and 6/6 second-floor sash with blinds, 1.5-story rear wing linking to attached barn at right angles (cupola in photo).
MATCH: Top candidate e2bdf0ac score90.0 dist0 point-in-footprint area484m2; Red Brick House candidate 214m rejected by name/distance. Footprint spans main+wing+barn E-W. Identity: confident (point-in-footprint).
Frame: u at 0deg from east, v north-ish; explicit individual dimensions below, no procedural generator.
Anchor = footprint ring vertex-mean, never NRHP point."""
import math, sys
from pathlib import Path
REF="00001037"; NAME='Peck--Porter House'; GERS="e2bdf0ac-a650-4ce9-93d7-ac5ba245609b"
ANG=0; EAVE=7.2; TOTAL=10.4
WALL=[0.96, 0.95, 0.92, 1]; ROOF=[0.35, 0.37, 0.4, 1]; ACCENT=[0.3, 0.28, 0.26, 1]; TEXTURE="clapboard"
ANCHOR=(-72.42669791666667,43.078155900000006)
FOOTPRINTS=[{'gersId': 'e2bdf0ac-a650-4ce9-93d7-ac5ba245609b', 'version': 4, 'outline': [[-72.426968, 43.0781378], [-72.426656, 43.0781074], [-72.4266535, 43.0781209], [-72.4264912, 43.0781051], [-72.4264722, 43.078209], [-72.4269466, 43.0782552], [-72.426968, 43.0781378]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000111c9771531b52c06bca5f6b008a454019a9f7544e1b52c0ad495c6cff894540554e7b4a4e1b52c02a519bddff8945400902bfa14b1b52c04e131159ff894540cee90d524b1b52c05ea0a4c0028a4540db08d517531b52c0f85e3244048a4540111c9771531b52c06bca5f6b008a4540",-72.42669791666667,43.078155900000006)
T,_th=uv_transform(ANG)
def massing(s):
 s.walls(7.0,19.0,-7.0,7.0,0,EAVE); s.roof_gable(7.0,19.0,-7.0,7.0,EAVE,9.6,axis="u",over=0.35)
 s.walls(-6.0,7.0,-3.2,3.2,0,4.6); s.roof_gable(-6.0,7.0,-3.2,3.2,4.6,6.4,axis="u",over=0.25)
 s.walls(-19.0,-6.0,-6.5,6.5,0,5.2); s.roof_gable(-19.0,-6.0,-6.5,6.5,5.2,8.2,axis="v",over=0.3)
def openings(s):
 F=((19.0,-7.0),(19.0,7.0)); S=((19.0,-7.0),(7.0,-7.0)); N=((7.0,7.0),(19.0,7.0))
 s.win(F,0.82,1.25,0.2,3.4,'door')
 for t in (0.25,0.52): s.win(F,t,1.15,0.7,3.9)
 for t in (0.25,0.52,0.82): s.win(F,t,0.95,4.5,6.7)
 for t in (0.2,0.42,0.64,0.86): s.win(S,t,0.9,0.9,3.3); s.win(S,t,0.9,4.5,6.6); s.win(N,t,0.9,4.5,6.6)
 s.win(((-6.0,-6.5),(-6.0,6.5)),0.5,3.2,0.1,3.6,'door')
def refine(s):
 for v in (-6.0,-2.0,2.0,6.0): s.column(20.6,v,0,7.2,0.34)
 s.box(19.0,21.3,-7.3,7.3,7.2,7.85,mat='trim')
 s.prism([(19.0,-7.3),(19.0,7.3),(21.3,0)],7.85,7.9,mat='trim')
 s.box(19.0,21.3,-7.3,7.3,0,0.55,mat='trim')
 s.win(((19.0,-7.0),(19.0,7.0)),0.5,2.6,8.1,9.3,'arch')
 for sgn in (-1,1):
  s.box(7.0,19.0,sgn*7.0,sgn*8.6,3.55,3.8,mat='roof')
  for u in (8.0,11.0,14.0,17.0): s.column(u,sgn*8.35,0,3.55,0.16)
 s.chimney(9.0,-5.6,7.6,11.0,0.95,mat='accent'); s.chimney(9.0,5.6,7.6,11.0,0.95,mat='accent'); s.chimney(17.0,-5.6,7.6,11.0,0.95,mat='accent')
 s.box(-13.4,-11.6,-1.0,1.0,8.2,9.6,mat='trim'); s.pyramid(-12.5,0,1.15,1.15,9.6,10.7,mat='roof')
def build():
 s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.2m/total 10.4m pediment from 2-story portico form + photo proportion; no Overture height used.',photo_credit='NRHP nomination Photos PDF')
def main():
 print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
 main()
