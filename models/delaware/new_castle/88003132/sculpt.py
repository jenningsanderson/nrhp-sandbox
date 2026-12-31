#!/usr/bin/env python3
"""Chambers House (Hopkins and Creek Rds., Newark).
Evidence: Penn Plan bank house c.1816-52, uncoursed fieldstone main block approx 23x28ft, steep asphalt gable roof, plain box cornice, stone interior gable-end chimney at east end; north main facade two stories three bays center entrance, south bank side three stories three bays center basement entrance, 6/6 sash, small four-light west gable window, late-19th-c. one/two-story irregular frame addition at east end with low-pitch gable, shed sections and enclosed porch room, mid-20th-c. one-story south porch with five square posts (Text Sec.7; Photo 1 west gable).
MATCH: Top candidate chosen: exact name, score 52.0, 13.0m, 159.5m2; footprint is whole house incl. east frame addition (main block alone ~60m2), split inferred at u=0.6. Identity confident; anchor unverified; bank grade not modelled (flat origin).
Frame u at 0 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="88003132"; NAME="Chambers House"; GERS="3c5d37ea-8235-4f54-84f5-f2fb9cf01a10"
ANG=0; EAVE=7.4; TOTAL=10.3
WALL=[0.55, 0.5, 0.44, 1]; ROOF=[0.3, 0.3, 0.31, 1]; ACCENT=[0.18, 0.2, 0.22, 1]; TEXTURE="stone"
ANCHOR=(-75.7680158, 39.7272134)
FOOTPRINTS=[
 {'gersId': '3c5d37ea-8235-4f54-84f5-f2fb9cf01a10', 'version': 2, 'outline': [[-75.7681028, 39.7272617], [-75.7681045, 39.7271669], [-75.7679288, 39.7271651], [-75.7679271, 39.7272599], [-75.7681028, 39.7272617]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000005000000d37da59828f152c0129150e916dd434045dac69f28f152c0ea1d13ce13dd4340056ad6be25f152c073a5f9be13dd4340930db5b725f152c09b1837da16dd4340d37da59828f152c0129150e916dd4340",-75.7680158,39.7272134)
T,_th=uv_transform(ANG)
def massing(s):
 s.walls(-7.6,0.6,-4.2,5.2,0,7.4); s.roof_gable(-7.6,0.6,-4.2,5.2,7.4,10.3,axis='u',over=0.35)
 # stage-5: east addition smaller/irregular than stone block (was 7.0m wide, eave 6.0/ridge 8.4, a second house)
 s.walls(0.6,4.6,-3.4,3.2,0,5.0,mat='trim'); s.roof_gable(0.6,4.6,-3.4,3.2,5.0,6.6,axis='u',over=0.3,gable='trim')  # two-story low-pitch part, 4.0m wide
 s.walls(4.6,6.8,0.8,3.8,0,3.2,mat='trim'); s.roof_shed_v(4.6,6.8,0.7,3.9,3.6,3.1)  # lower north shed section
 s.walls(4.8,7.4,-5.3,-3.6,0,3.0,mat='trim')  # enclosed porch room, SE corner
 s.roof_shed_v(-7.6,7.4,-5.4,-4.1,3.05,3.6)  # south porch roof, wraps to enclosed room

def openings(s):
 s.win(((-7.6,5.2),(0.6,5.2)),0.5,1.05,2.55,4.75,'door')
 for u in (-5.8,-1.2): s.win(((-7.6,5.2),(0.6,5.2)),(u+7.6)/8.2,0.9,2.9,4.75); s.win(((-7.6,5.2),(0.6,5.2)),(u+7.6)/8.2,0.9,5.35,7.0)
 s.win(((-7.6,5.2),(0.6,5.2)),0.5,0.9,5.35,7.0); s.win(((-7.6,5.2),(0.6,5.2)),0.18,0.6,0.7,1.5)
 for lvl in ((0.75,2.35),(2.9,4.75),(5.35,7.0)):
  for u in (-5.8,-1.2): s.win(((0.6,-4.2),(-7.6,-4.2)),(0.6-u)/8.2,0.9,lvl[0],lvl[1])
 s.win(((0.6,-4.2),(-7.6,-4.2)),0.5,1.05,0.1,2.35,'door'); s.win(((0.6,-4.2),(-7.6,-4.2)),0.5,0.9,5.35,7.0)
 s.win(((-7.6,5.2),(-7.6,-4.2)),0.47,0.55,8.1,8.9); s.win(((-7.6,5.2),(-7.6,-4.2)),0.42,0.9,0.75,2.35)
 s.win(((4.6,-3.4),(0.6,-3.4)),0.6,0.9,0.9,2.7); s.win(((4.6,-3.4),(0.6,-3.4)),0.6,0.9,3.4,4.8)  # addition south window, both floors (Sec.7)
 s.win(((4.6,-3.4),(0.6,-3.4)),0.2,1.0,0.1,2.5,'door')  # addition south entrance
 s.win(((4.6,-3.4),(4.6,3.2)),0.5,0.7,5.3,6.1); s.win(((4.6,-3.4),(4.6,3.2)),0.5,0.9,3.4,4.8)  # east gable attic + second window
 s.win(((0.6,3.2),(4.6,3.2)),0.5,0.9,3.4,4.8)  # addition north upper window
 for u in (5.5,6.7): s.win(((7.4,-5.3),(4.8,-5.3)),(7.4-u)/2.6,0.85,0.9,2.6)  # enclosed porch room windows
 s.win(((7.4,-5.3),(7.4,-3.6)),0.5,0.85,0.9,2.6); s.win(((4.6,3.8),(6.8,3.8)),0.5,0.85,1.0,2.6)  # porch-room east + shed north windows

def refine(s):
 s.chimney(0.15,0.5,8.6,11.1,0.95,mat='wall')
 for u in (-7.3,-4.6,-1.9,0.8,3.5): s.column(u,-5.2,0,3.1,0.09)
 s.rail(((-7.3,-5.2),(4.6,-5.2)),0.15,1.0,n=14)  # balustrade to enclosed room
 s.band(-7.6,0.6,-4.2,5.2,7.12,7.4,mat='trim',off=0.07); s.band(-7.6,0.6,-4.25,-4.15,0,0.55,mat='accent',off=0.05)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.4/ridge 10.3m; Overture height 10.27m supports total (three-story south bank side).',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
