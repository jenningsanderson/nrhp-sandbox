#!/usr/bin/env python3
"""Glebe House (DE 9, New Castle).
Evidence: NPS Text Sec.7 + Photos p.1 viewed (front from southeast). Quoted: 'three sections, all brick: a three bay, two-and-a-half-story ... south portion with an east-west ridge line; a lower middle section of three bays with a shed roof; and a north section comprising the original kitchen'; 'one dormer over the center bay'; 'entrance, situated at the east bay, is surmounted by a circular fanlight'; 'east facade is completely stuccoed'; 'two chimneys to the west'. Photo: Flemish-bond brick south front, pale shutters, arched dormer, stucco east gable.
MATCH: top candidate chosen, score 37.3, dist 27.7 m, area 170.4 m2, Overture name 'Glebe House'; footprint_problem=merged. South 3-bay 2.5-storey brick block (E-W ridge, centre dormer, east-bay fanlight door), lower shed-roof middle section, offset north kitchen section filling L footprint.
Frame u at -7.7 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="73000521"; NAME="Glebe House"; GERS="ae125512-f8c3-418c-879d-bf67dbc064c6"
ANG=-7.7; EAVE=6.2; TOTAL=9.2
WALL=[0.5, 0.29, 0.23, 1]; ROOF=[0.28, 0.27, 0.27, 1]; ACCENT=[0.86, 0.84, 0.78, 1]; TEXTURE="brick"
ANCHOR=(-75.5586745, 39.66882239090909)
FOOTPRINTS=[
 {'gersId': 'ae125512-f8c3-418c-879d-bf67dbc064c6', 'version': 1, 'outline': [[-75.5587597, 39.6688131], [-75.5587769, 39.6687146], [-75.5586723, 39.6687037], [-75.5586471, 39.668847], [-75.5585609, 39.6688381], [-75.5585529, 39.6688831], [-75.5586404, 39.6688922], [-75.5586453, 39.6688642], [-75.5586967, 39.6688695], [-75.5587076, 39.6688077], [-75.5587597, 39.6688131]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000b000000a8740bb8c2e352c075d1ebaa9bd54340a8d02f00c3e352c0caada47098d54340976b7649c1e352c06b1b351598d543405620c4dfc0e352c08c834bc79cd54340c2943776bfe352c0cee8a27c9cd5434080a5a954bfe352c06eac1ff69dd543405c0eaac3c0e352c056c675429ed543401a6437d8c0e352c08c3b94579dd5434085b8cdafc1e352c05ce509849dd54340b58185ddc1e352c010689f7d9bd54340a8740bb8c2e352c075d1ebaa9bd54340",-75.5586745,39.66882239090909)
T,_th=uv_transform(ANG)
def massing(s):
 s.walls(-7,2,-13,-4,0,6.2); s.roof_gable(-7,2,-13,-4,6.2,9.0,axis='u',over=0.4)
 # Lower middle shed section, tucked under the south block's eave.
 s.walls(-7,2,-4,3,0,4.4); s.roof_shed_v(-7,2,-4,3,5.4,4.6)
 # North kitchen section kept clearly subordinate to the south block.
 s.walls(-1,6.8,3,7.6,0,4.2); s.roof_gable(-1,6.8,3,7.6,4.2,5.8,axis='u',over=0.3)
def openings(s):
 F=((-7,-13),(2,-13))
 for t in (0.18,0.5): s.win(F,t,1.15,1.0,3.1); s.win(F,t,1.15,3.9,5.8)
 s.win(F,0.82,1.25,0.3,3.3,'arch'); s.win(F,0.82,1.15,3.9,5.8)
 # Prominent centre dormer (photo): broad, tall, arched window, pediment
 # rising close to the ridge.
 s.dormer(-2.5,-12.7,'S',6.2,w=1.8,h=1.7,depth=2.0)
 s.win(((-3.4,-12.7),(-1.6,-12.7)),0.5,1.15,6.45,7.8,'arch')
 for t in (0.25,0.75): s.win(((2,-13),(2,-4)),t,1.0,1.0,3.0); s.win(((2,-13),(2,-4)),t,1.0,3.9,5.8)
 for t in (0.2,0.5,0.8): s.win(((-7,-4),(-7,3)),t,1.0,1.0,2.9,'door' if t==0.5 else 'rect')
 for t in (0.25,0.55,0.85): s.win(((-1,7.6),(6.8,7.6)),t,1.0,1.0,2.9); s.win(((6.8,3),(6.8,7.6)),0.5,1.0,1.0,2.9)
def refine(s):
 # Documented completely stuccoed east facade (pale, vs brick south front):
 # overlay the east gable wall + gable triangle in trim material.
 s.seg((2,-13),(2,-4),0,6.2,mat='trim',off=0.03)
 s.seg((2,-4),(2,3),0,4.4,mat='trim',off=0.03)
 s.B.g.triangle('trim',P(s.T(2.03,-13),6.2),P(s.T(2.03,-4),6.2),P(s.T(2.03,-8.5),9.0))
 s.band(-7,2,-13,-4,5.95,6.2,mat='trim',off=0.12)
 for u in (-4.85,-2.95,-1.85,0.05,1.35):
  for h0,h1 in ((1.0,3.1),(3.9,5.8)): s.box(u-0.26,u+0.26,-13.22,-13.05,h0,h1,mat='accent')
 s.steps(((-7,-13),(2,-13)),0.82,w=1.9,top=0.45,n=3)
 for v in (-11,-6): s.chimney(-6.4,v,7.6,9.4,w=0.9)
 s.chimney(6.0,5.3,5.2,6.6,w=0.8)
def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'South eave 6.2/ridge 9.0 m, chimneys 9.4, from 2.5-storey photo; no Overture height.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
