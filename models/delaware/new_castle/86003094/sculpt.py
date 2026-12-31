#!/usr/bin/env python3
"""J. McDaniel Farm (Paper Mill Rd. E of Pike Creek Rd., Newark).
Evidence: 1826 dated two-story five-bay gable-roofed stuccoed fieldstone house, center door with six-light fanlight, 6/6 sash, paneled/louvered shutters, two-story frame bay window over eastern two bays, shed porch across western three bays, two segmental dormers on facade, brick interior end chimneys, two-story frame lean-to on east endwall (Text Sec.7; Photo 24 dwelling from west; Photo 25 barn). Barn/garage not modelled.
MATCH: REASSIGNED: top candidate 155b804c named 'J. McDaniel farmhouse' (score 51.4, 7.2m, 408.5m2, 31.6m long) is the large tri-level barn in Photo 25, not the dwelling. Chosen candidate 1, house-sized 12.4x10m, 9.8m from NRHP point, score 30.2; identity moderate-high by size/position between barn and road. Anchor unverified.
Frame u at 19 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="86003094"; NAME="J. McDaniel Farm"; GERS="23629db8-4191-4d35-95be-5190eee93c79"
ANG=19; EAVE=6.2; TOTAL=9.0
WALL=[0.9, 0.86, 0.76, 1]; ROOF=[0.3, 0.3, 0.32, 1]; ACCENT=[0.42, 0.3, 0.24, 1]; TEXTURE="stucco"  # stage-5 brick-brown accent: chimneys/shutters/door
ANCHOR=(-75.71605205, 39.7491686)
FOOTPRINTS=[
 {'gersId': '23629db8-4191-4d35-95be-5190eee93c79', 'version': 1, 'outline': [[-75.7160581, 39.7492113], [-75.7161441, 39.7491889], [-75.7161068, 39.7491043], [-75.7159692, 39.7491402], [-75.7159912, 39.7491902], [-75.7160429, 39.7491767], [-75.7160581, 39.7492113]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000070000004c625ae5d3ed52c096a5e727e6df43404b2e104ed5ed52c05b03006ce5df43405e9c9db1d4ed52c080e552a6e2df43405fbc7a70d2ed52c0388f79d3e3df4340530ec1ccd2ed52c0eabde776e5df43401d8299a5d3ed52c06db6a805e5df43404c625ae5d3ed52c096a5e727e6df4340",-75.71605205,39.7491686)
T,_th=uv_transform(ANG)
def massing(s):
 s.walls(-6.7,3.2,-5.3,2.9,0,6.2); s.roof_gable(-6.7,3.2,-5.3,2.9,6.2,9.0,axis='u',over=0.35)  # stage-5: depth 8.2m vs 9.9m facade (was near-square 10.0m)
 s.walls(3.2,5.7,-5.3,0.6,0,5.0,mat='trim'); s.roof_shed_u(3.2,5.7,-5.3,0.6,5.9,4.7)
 s.box(0.1,3.0,-6.05,-5.25,0,5.5,mat='trim'); s.roof_shed_v(0.1,3.0,-6.2,-5.2,5.5,6.0)  # 2-story bay window, eastern bays
 s.roof_shed_v(-6.5,-0.1,-6.7,-5.25,3.0,3.7)  # porch roof, western three bays

def openings(s):
 for u in (-5.7,-3.7,0.3,2.3): s.win(((-6.7,-5.3),(3.2,-5.3)),(u+6.7)/9.9,0.95,3.9,5.6)
 for u in (-5.7,-3.7): s.win(((-6.7,-5.3),(3.2,-5.3)),(u+6.7)/9.9,0.95,0.9,2.8)
 s.win(((-6.7,-5.3),(3.2,-5.3)),5.0/9.9,1.1,0.15,2.7,'door')
 for u in (0.8,2.3): s.win(((0.1,-6.05),(3.0,-6.05)),(u-0.1)/2.9,0.9,0.9,2.8); s.win(((0.1,-6.05),(3.0,-6.05)),(u-0.1)/2.9,0.9,3.9,5.3)
 for u in (-5.5,-3.5,-1.5,0.5,2.3): s.win(((3.2,2.9),(-6.7,2.9)),(3.2-u)/9.9,0.9,0.9,2.8); s.win(((3.2,2.9),(-6.7,2.9)),(3.2-u)/9.9,0.9,3.9,5.6)
 s.win(((-6.7,2.9),(-6.7,-5.3)),0.5,0.6,6.8,7.8); s.win(((-6.7,-5.3),(-6.7,2.9)),0.35,0.9,1.0,2.8)
 s.win(((3.2,-5.3),(5.7,-5.3)),0.5,0.95,0.15,2.5,'door'); s.win(((3.2,-5.3),(5.7,-5.3)),0.82,0.8,3.4,4.7)
 s.win(((5.7,-5.3),(5.7,0.6)),0.5,0.9,1.0,2.8)

def refine(s):
 s.chimney(-6.25,-1.2,7.5,9.8,0.85,mat='accent'); s.chimney(2.75,-1.2,7.5,9.8,0.85,mat='accent')  # brick end chimneys on new ridge line
 for u in (-4.6,-0.6):  # segmental dormers (stage-5, was gabled): low arched front, shed cap
  s.box(u-0.55,u+0.55,-4.85,-3.55,6.0,6.95,mat='trim'); s.roof_shed_v(u-0.62,u+0.62,-4.95,-3.45,7.0,7.3)
  s.win(((u-0.55,-4.85),(u+0.55,-4.85)),0.5,0.68,6.18,6.9,'arch')
 for u,h0,h1 in [(-5.7,3.9,5.6),(-3.7,3.9,5.6),(0.3,3.9,5.6),(2.3,3.9,5.6),(-5.7,0.9,2.8),(-3.7,0.9,2.8)]:  # paneled/louvered shutters, facade
  s.box(u-0.86,u-0.54,-5.42,-5.3,h0,h1,mat='accent'); s.box(u+0.54,u+0.86,-5.42,-5.3,h0,h1,mat='accent')
 s.win(((-6.7,-5.3),(3.2,-5.3)),5.0/9.9,1.05,2.76,3.3,'arch')  # six-light fanlight over center door
 for u in (-6.3,-4.2,-2.1,-0.3): s.column(u,-6.45,0,3.05,0.09)
 s.band(-6.7,3.2,-5.3,2.9,5.95,6.2,mat='trim',off=0.07); s.steps(((-6.7,-5.3),(3.2,-5.3)),5.0/9.9,w=1.8,top=0.3,n=2)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.2/ridge 9.0m from two-story proportions in Photo 24; no Overture height on chosen footprint.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
