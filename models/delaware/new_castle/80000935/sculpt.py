#!/usr/bin/env python3
"""Logan House (1701 Delaware Ave., Wilmington).
Evidence: NPS Text Sec.7 + Photos eastern elevation viewed. Quoted: 'northwest corner of the intersection of Delaware Avenue and du Pont Street'; 'square building is built of brick laid in a common bond. A flat roof with a boxed cornice and a plain frieze surmounts the tall three-story structure'; 'Three one-story wings extend from the northern elevation'; 'facade and the eastern elevation are five-bays wide' with 'four-over-six windows on the second story, and four-over-four windows on the third'; centre facade entrance, barber-shop door left, corner tavern entrance 'flanked by fluted pilasters', du Pont Street double doors; carriage house NE NOT modelled (separate).
MATCH: REASSIGNED: top candidate 2936e642 (score 90.0, point-in-footprint) REJECTED - 1,916 m2 unnamed retail footprint SE across Delaware Ave (Trolley Square retail), not a square 3-storey house. Chosen candidate a421b1cb 'Kelly's Logan House' (score 18.3, dist 80.6 m from the misplaced NRHP point, area 218.7 m2, height 8.08 m): exact surviving name/address 1701 Delaware Ave at Delaware/du Pont NW corner, square plan matching Sec.7. Identity confident on name+address+form despite low score. Footprint includes northern one-storey wings as the v3.4..6.8 strip, modelled as three wing sections.
Frame u at 40 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="80000935"; NAME="Logan House"; GERS="a421b1cb-1a5c-4ed9-8c29-afce80e5011b"
ANG=40; EAVE=10.5; TOTAL=11.0
WALL=[0.52, 0.32, 0.26, 1]; ROOF=[0.36, 0.36, 0.38, 1]; ACCENT=[0.15, 0.18, 0.22, 1]; TEXTURE="brick"
ANCHOR=(-75.56238204, 39.758301440000004)
FOOTPRINTS=[
 {'gersId': 'a421b1cb-1a5c-4ed9-8c29-afce80e5011b', 'version': 2, 'outline': [[-75.5625096, 39.7582985], [-75.5623945, 39.7581937], [-75.5622672, 39.7582763], [-75.5623565, 39.7583576], [-75.5623824, 39.7583811], [-75.5625096, 39.7582985]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000006000000e8eb432800e452c08d0dddec0fe14340d13c8045fee352c041c4bc7d0ce1434043e7902ffce352c07beaa2320fe143405b0c1ea6fde352c02656a1dc11e1434025f6bf12fee352c0c733c3a112e14340e8eb432800e452c08d0dddec0fe14340",-75.56238204,39.758301440000004)
T,_th=uv_transform(ANG)
def massing(s):
 s.walls(-8.5,5.7,-8.5,3.4,0,10.5); s.box(-8.8,6.0,-8.8,3.7,10.5,10.85,mat='roof')  # square main block, flat roof
 s.walls(-8.5,-3.8,3.4,6.8,0,3.6); s.box(-8.7,-3.6,3.3,7.0,3.6,3.85,mat='roof')  # north wing 1 (brick)
 s.walls(-3.8,0.9,3.4,6.8,0,3.4); s.box(-4.0,1.1,3.3,7.0,3.4,3.65,mat='roof')  # north wing 2 (c.1960 block)
 s.walls(0.9,5.6,3.4,6.8,0,3.6); s.box(0.7,5.8,3.3,7.0,3.6,3.85,mat='roof')  # north wing 3 (c.1910 clapboard)

def openings(s):
 for t in (0.12,0.31,0.5,0.69,0.88):
  s.win(((-8.5,-8.5),(5.7,-8.5)),t,1.0,4.3,6.9); s.win(((-8.5,-8.5),(5.7,-8.5)),t,0.95,7.6,9.9)
  s.win(((5.7,-8.5),(5.7,3.4)),t,1.0,4.3,6.9); s.win(((5.7,-8.5),(5.7,3.4)),t,0.95,7.6,9.9)
  s.win(((5.7,3.4),(-8.5,3.4)),t,0.95,4.3,6.8); s.win(((5.7,3.4),(-8.5,3.4)),t,0.9,7.6,9.8)
  s.win(((-8.5,3.4),(-8.5,-8.5)),t,0.95,4.3,6.8); s.win(((-8.5,3.4),(-8.5,-8.5)),t,0.9,7.6,9.8)
 for t in (0.12,0.69,0.88): s.win(((-8.5,-8.5),(5.7,-8.5)),t,1.15,0.7,3.4)
 s.win(((-8.5,-8.5),(5.7,-8.5)),0.5,1.7,0.2,3.5,'door')  # centre facade entrance
 s.win(((-8.5,-8.5),(5.7,-8.5)),0.31,1.1,0.2,3.2,'door')  # barber-shop door
 s.win(((5.7,-8.5),(5.7,3.4)),0.08,1.5,0.2,3.4,'door')  # corner tavern entrance
 s.win(((5.7,-8.5),(5.7,3.4)),0.5,1.6,0.2,3.4,'door')  # du Pont St double doors
 for t in (0.3,0.7):
  s.win(((-8.5,6.8),(5.6,6.8)),t,0.95,1.0,2.8)

def refine(s):
 s.band(-8.5,5.7,-8.5,3.4,9.95,10.5,mat='trim',off=0.16)  # boxed cornice + plain frieze
 s.band(-8.5,5.7,-8.5,3.4,3.85,4.1,mat='trim',off=0.08); s.band(-8.5,5.7,-8.5,3.4,7.15,7.4,mat='trim',off=0.08)
 s.column(5.95,-7.6,0.2,3.5,0.13)  # reeded cast-iron corner column (Sec.7)
 s.box(5.7,6.15,-8.5,-6.7,3.5,3.75,mat='trim')
 s.steps(((-8.5,-8.5),(5.7,-8.5)),0.5,w=2.6,top=0.35,n=2)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 10.5 m, parapet/cornice 11.0 m from tall three-storey text + eastern-elevation photo; Overture height 8.08 m below eave, not used.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
