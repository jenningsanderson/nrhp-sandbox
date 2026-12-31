#!/usr/bin/env python3
"""Lewden, John, House (107 E. Main St., Christiana).
Evidence: NPS Text Sec.7 + Photos facade/entrance viewed. Quoted: 'two-story, brick, center-hall, one-room-deep plan plantation house'; 'five-bay, center-door fenestration and brick walls laid in plain Flemish bond'; 'twelve-over-twelve pane' first floor, 'twelve-over-eight' second; doorway with 'two Roman Doric columns' carrying 'a full entablature' under 'a shallow shed roof'; 'two-story brick carriage shed (c. 1800) off the southeast corner'; demolished two-bay wing's gable end 'sheathed with Colonial-revival beaded edge weatherboard'.
MATCH: Accept top candidate (score 47.4 >= 34, exact Overture name 'John Lewden House', dist 10.2 m). Footprint is merged: main house read as the NW strip u-14.6..-2.7, v-3.1..3.6 (11.9x6.7 m, one-room deep, facade NW), carriage shed as the SE block v-10.1..-3.1, altered north wing/connector as the NE blocks; subordinate fabric modelled low and flagged, not asserted as 1770 fabric.
Frame u at 50 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="79003104"; NAME="Lewden, John, House"; GERS="ddac2a27-7bc9-4b83-9020-a38c78f0864d"
ANG=50; EAVE=6.2; TOTAL=9.4
WALL=[0.52, 0.3, 0.24, 1]; ROOF=[0.42, 0.38, 0.34, 1]; ACCENT=[0.15, 0.17, 0.2, 1]; TEXTURE="brick"
ANCHOR=(-75.65562161, 39.66347628)
FOOTPRINTS=[
 {'gersId': 'ddac2a27-7bc9-4b83-9020-a38c78f0864d', 'version': 2, 'outline': [[-75.6557635, 39.6633961], [-75.6556414, 39.6633156], [-75.6555543, 39.6633951], [-75.6556146, 39.6634395], [-75.6555442, 39.6635043], [-75.6555905, 39.6635365], [-75.6555777, 39.6635477], [-75.6556229, 39.6635777], [-75.6556723, 39.6635375], [-75.6556347, 39.6635128], [-75.6557635, 39.6633961]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000b000000469a7807f8e952c0a0e5d429ead44340d5b95807f6e952c09b768c86e7d4434024d0059af4e952c0d0697121ead44340ee71f096f5e952c0f3afe595ebd443404705a96ff4e952c0b0a07ab5edd443405f44db31f5e952c0e59997c3eed44340295f2bfcf4e952c0036b8b21efd443408e80c0b9f5e952c06ded331df0d443402959f388f6e952c0b515fbcbeed44340dba73eebf5e952c01b3dc8fcedd44340469a7807f8e952c0a0e5d429ead44340",-75.65562161,39.66347628)
T,_th=uv_transform(ANG)
def massing(s):
 s.walls(-14.6,-2.7,-3.1,3.6,0,6.2); s.roof_gable(-14.6,-2.7,-3.1,3.6,6.2,9.0,axis='u',over=0.35)  # main house
 s.walls(-14.6,-3.2,-10.1,-3.1,0,4.8); s.roof_gable(-14.6,-3.2,-10.1,-3.1,4.8,7.0,axis='u',over=0.3)  # carriage shed, SE merged block
 s.walls(-2.7,6.8,-3.1,2.2,0,3.4); s.roof_shed_v(-2.7,6.8,-3.1,2.2,3.4,4.0)  # low connector in merged strip
 s.walls(2.4,8.5,2.2,7.5,0,4.4); s.roof_gable(2.4,8.5,2.2,7.5,4.4,6.4,axis='u',over=0.3)  # altered north wing block

def openings(s):
 for t in (0.12,0.31,0.69,0.88):
  s.win(((-14.6,3.6),(-2.7,3.6)),t,1.05,0.9,3.1); s.win(((-14.6,3.6),(-2.7,3.6)),t,1.0,3.9,5.7)
  s.win(((-2.7,-3.1),(-14.6,-3.1)),t,1.0,1.0,3.0); s.win(((-2.7,-3.1),(-14.6,-3.1)),t,0.95,3.9,5.6)
 s.win(((-14.6,3.6),(-2.7,3.6)),0.5,1.0,3.9,5.7)  # centre-bay 2nd-floor window over door: five-bay upper, Photo p.1
 s.win(((-14.6,3.6),(-2.7,3.6)),0.5,1.5,0.15,3.2,'door')  # centre door, Photo p.1
 s.win(((-2.7,-3.1),(-14.6,-3.1)),0.5,1.2,0.15,2.8,'door')
 for t in (0.25,0.55,0.85): s.win(((-3.2,-10.1),(-14.6,-10.1)),t,1.1,0.8,2.6)
 s.win(((-14.6,-10.1),(-14.6,-3.1)),0.5,1.6,0.15,2.8,'door')  # carriage opening, inferred
 for t in (0.3,0.7):
  s.win(((2.4,7.5),(8.5,7.5)),t,0.95,1.0,2.7); s.win(((8.5,2.2),(8.5,7.5)),t,0.9,1.0,2.6)

def refine(s):
 s.band(-14.6,-2.7,-3.1,3.6,0,0.55,mat='accent',off=0.08); s.band(-14.6,-2.7,-3.1,3.6,5.95,6.2,mat='trim',off=0.1)
 s.chimney(-14.2,0.25,7.5,9.4,w=0.95); s.chimney(-3.1,0.25,7.5,9.4,w=0.95)  # gable-end chimneys, Photo p.1
 # Doric door surround: two columns + entablature + shallow shed cap (Sec.7, entrance photo)
 for u in (-9.45,-7.85): s.column(u,4.05,0.25,3.35,0.17)
 s.box(-9.85,-7.45,3.6,4.35,3.35,3.85,mat='trim'); s.roof_shed_v(-9.9,-7.4,3.55,4.45,4.05,3.85)
 s.steps(((-14.6,3.6),(-2.7,3.6)),0.5,w=2.2,top=0.35,n=2)
 for u in (-12.9,-10.6,-6.2,-3.9):  # pale raised-panel shutters, first floor facade
  s.box(u-0.85,u-0.58,3.6,3.72,0.9,3.1,mat='trim'); s.box(u+0.58,u+0.85,3.6,3.72,0.9,3.1,mat='trim')
 for u in (-13.17,-10.91,-8.65,-6.39,-4.13):  # dark louvered shutters, all five 2nd-floor facade windows, Photo p.1
  s.box(u-0.8,u-0.53,3.6,3.72,3.85,5.75,mat='accent'); s.box(u+0.53,u+0.8,3.6,3.72,3.85,5.75,mat='accent')

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.2/ridge 9.0 m, chimneys 9.4 m from two-storey facade Photo p.1 proportions; Overture height 10.11 m is above ridge, not used as eave.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
