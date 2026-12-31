#!/usr/bin/env python3
"""Cornucopia (CR 433, Bethel Rd., Middletown).
Evidence: c.1845 subdued Greek Revival two-and-one-half-story L-plan frame dwelling, gable roof with green asphalt shingles, three segmental-arched dormers each slope, two rectangular brick chimneys enclosed in gable ends, beaded verge/moulded box cornice, white weatherboard covered with brick-impressed asphalt sheet, granite foundation, five-bay facade center entrance, 6/6 sash, eight-panel door with flat transom/six-light fan, one-and-one-half-story service wing extending northwest off rear with single-pitch flounder roof in two sections (Text Sec.7; Photos 1-4 house, rest farm buildings not modelled). Full-width porch in Photo 1 modelled.
MATCH: Top candidate chosen: exact name, point-in-footprint, score 145.0, 0.0m, 278.4m2 L-plan; identity confident. Footprint merges porch/wing irregularly; split inferred. Anchor unverified.
Frame u at 35 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="87001517"; NAME="Cornucopia"; GERS="6d2285f0-d7eb-4ee3-9723-1ce7c8f83a48"
ANG=35; EAVE=6.6; TOTAL=10.2
WALL=[0.66, 0.5, 0.42, 1]; ROOF=[0.3, 0.36, 0.32, 1]; ACCENT=[0.16, 0.18, 0.2, 1]; TEXTURE="clapboard"
ANCHOR=(-75.77314836000001, 39.525741599999996)
FOOTPRINTS=[
 {'gersId': '6d2285f0-d7eb-4ee3-9723-1ce7c8f83a48', 'version': 2, 'outline': [[-75.7731663, 39.5257166], [-75.7732503, 39.525678], [-75.7731876, 39.5255969], [-75.7730411, 39.5256642], [-75.7730793, 39.5257137], [-75.773042, 39.5257309], [-75.7731475, 39.5258674], [-75.7731883, 39.5258486], [-75.7731611, 39.5258134], [-75.7732201, 39.5257863], [-75.7731663, 39.5257166]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000b000000a337818e7bf152c06ffb79ae4ac34340d287d3ee7cf152c0041dad6a49c343400eebd7e77bf152c082305cc246c34340b0bd608179f152c0c9d6e9f648c34340bcad99217af152c0924726964ac34340ce1b278579f152c092ff6e264bc34340fcdea63f7bf152c02b847a9f4fc343409789c7ea7bf152c0ded2c5014fc3434085c2b1787bf152c037667eda4dc34340088728707cf152c0a99729f74cc34340a337818e7bf152c06ffb79ae4ac34340",-75.77314836000001,39.525741599999996)
T,_th=uv_transform(ANG)
def massing(s):
 s.walls(-11.5,2.6,-10.5,-0.8,0,6.6); s.roof_gable(-11.5,2.6,-10.5,-0.8,6.6,10.2,axis='u',over=0.4)
 s.box(-11.5,2.6,-12.2,-10.5,0,0.45,mat='trim'); s.roof_shed_v(-11.5,2.6,-12.3,-10.4,3.35,3.95)  # porch, Photo 1
 s.walls(2.6,7.6,-6.0,11.5,0,5.0,mat='trim'); s.roof_shed_u(2.6,7.6,-6.0,11.5,7.4,5.2)  # flounder-roof service wing
 s.walls(2.6,7.6,5.5,11.5,0,4.4,mat='wall')

def openings(s):
 for u in (-9.7,-6.9,-1.3,1.5): s.win(((-11.5,-10.5),(2.6,-10.5)),(u+11.5)/14.1,0.95,0.95,2.95); s.win(((-11.5,-10.5),(2.6,-10.5)),(u+11.5)/14.1,0.95,4.2,6.05)
 s.win(((-11.5,-10.5),(2.6,-10.5)),7.05/14.1,1.15,0.45,2.95,'door'); s.win(((-11.5,-10.5),(2.6,-10.5)),7.05/14.1,0.95,4.2,6.05)
 for u in (-9.5,-6.5,-3.5,-0.5,1.8): s.win(((2.6,-0.8),(-11.5,-0.8)),(2.6-u)/14.1,0.9,1.0,2.9); s.win(((2.6,-0.8),(-11.5,-0.8)),(2.6-u)/14.1,0.9,4.2,6.05)
 s.win(((-11.5,-0.8),(-11.5,-10.5)),0.5,0.7,7.2,8.4); s.win(((-11.5,-10.5),(-11.5,-0.8)),0.4,0.9,1.0,2.9)
 for v in (-3,1,5,9): s.win(((7.6,-6),(7.6,11.5)),(v+6)/17.5,0.9,1.0,2.8)
 for v in (0,4,8): s.win(((2.6,11.5),(2.6,-6)),(11.5-v)/17.5,0.9,1.0,2.8)
 s.win(((2.6,11.5),(7.6,11.5)),0.5,0.95,0.15,2.6,'door')

def refine(s):
 for u in (-8.5,-4.45,-0.4): s.dormer(u,-9.8,'S',6.35,w=1.15,h=1.45,depth=1.7); s.dormer(u,-1.5,'N',6.35,w=1.15,h=1.45,depth=1.7)
 s.chimney(-10.9,-5.65,8.2,11.0,0.95,mat='accent'); s.chimney(2.0,-5.65,8.2,11.0,0.95,mat='accent')
 for u in (-11.2,-8.4,-5.6,-2.8,0,2.3): s.column(u,-12.0,0.45,3.4,0.09)
 s.band(-11.5,2.6,-10.5,-0.8,6.3,6.6,mat='trim',off=0.08); s.steps(((-11.5,-12.2),(2.6,-12.2)),0.5,w=2.0,top=0.45,n=2)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.6/ridge 10.2m from 2.5-story Photo 1; Overture height 6.43m near eave, not total.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
