#!/usr/bin/env python3
"""Brook Ramble (Jct. of Co. Rds. 458 and 459, Appoquinimink Hundred).
Evidence: Built circa 1810, 'two-and-a-half story, three-[bay] brick building approximately 28' x 33' with a 27' x 17' original service wing... double-pile, side-passage plan, with an interior double chimney at the western gable end and a slate roof'; south front Flemish bond, quarter-round watertable, four-course belt course, flat arches with cut stone keystones, broken-frieze paneled entry with pilasters, round-arched architrave, six-light fanlight and six-panel door, gabled dormers with round-arched upper sash, 12-over-12 sash; kitchen wing door+window front and rear, two chambers above, early-20th-c. one-story frame addition to west (Sec.7 + cont. p.2). Photo p.1: tall brick main with two front dormers and double west chimney, entry at east bay, lower wing west with full front porch and lattice-ended frame addition.
MATCH: Top candidate exact name 'Brook Ramble', score 55.0, dist 79.4 m to NRHP point but polygon-overlap 1.00, 165.7 m2. Frame u=4deg: main u-2.83..8.09 x v-6.07..5.14 (10.9x11.2 m vs text 8.5x10.1 m), wing u-9.29..-2.83 x v-1.66..5.06 recessed from south front, porch modelled in the recess. Identity confident.
Frame u at 4.0 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="92001137"; NAME="Brook Ramble"; GERS="96dc9244-e66d-4131-ad4f-152e29d4703c"
ANG=4.0; EAVE=7.2; TOTAL=11.2
WALL=[0.5, 0.3, 0.24, 1]; ROOF=[0.3, 0.32, 0.36, 1]; ACCENT=[0.14, 0.16, 0.19, 1]; TEXTURE="brick"
ANCHOR=(-75.73187007142857, 39.40238527142857)
FOOTPRINTS=[
 {'gersId': '96dc9244-e66d-4131-ad4f-152e29d4703c', 'version': 2, 'outline': [[-75.7317804, 39.4024368], [-75.7319819, 39.4024251], [-75.7319731, 39.4023646], [-75.7319048, 39.4023687], [-75.731898, 39.4023293], [-75.7317719, 39.4023356], [-75.7317804, 39.4024368]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000007000000a576757dd5ee52c07b5a8f0c83b34340e4709ccad8ee52c076cb69aa82b343405083b3a5d8ee52c0b808e7ae80b3434044f23a87d7ee52c08eb74bd180b343408080b56ad7ee52c07ddcc8867fb343406fa8ce59d5ee52c01e02a2bb7fb34340a576757dd5ee52c07b5a8f0c83b34340",-75.73187007142857,39.40238527142857)
T,_th=uv_transform(ANG)

def massing(s):
    s.walls(-2.83,8.09,-6.07,5.14,0,7.2)  # main block, 2.5 story
    s.roof_gable(-2.83,8.09,-6.07,5.14,7.2,10.3,axis="u",over=0.35)
    s.walls(-9.29,-2.83,-1.66,5.06,0,5.4)  # original service/kitchen wing, recessed front
    s.roof_gable(-9.29,-2.83,-1.66,5.06,5.4,7.6,axis="u",over=0.3)
    s.chimney(-2.3,-2.4,7.2,11.2,w=0.9); s.chimney(-2.3,2.4,7.2,11.2,w=0.9)  # interior double chimney, west gable
    s.chimney(-8.7,1.7,5.4,8.4,w=0.85)  # wing west hearth chimney

def openings(s):
    F=((-2.83,-6.07),(8.09,-6.07)); R=((8.09,5.14),(-2.83,5.14))
    for t in (0.16,0.46): s.win(F,t,1.0,1.05,3.15,"arch")
    for t in (0.16,0.46,0.76): s.win(F,t,1.0,4.35,6.35,"arch"); s.win(R,t,1.0,1.05,3.15); s.win(R,t,1.0,4.35,6.35)
    s.win(F,0.83,1.15,0.15,3.1,"arch")  # side-passage entry, east bay, fanlight arch
    Eg=((8.09,-6.07),(8.09,5.14))
    for t in (0.3,0.7): s.win(Eg,t,0.95,1.05,3.1); s.win(Eg,t,0.95,4.35,6.3)
    s.win(Eg,0.5,0.75,7.9,8.9)
    s.dormer(0.9,-5.85,"S",6.7,w=1.15,h=1.55,depth=1.5)  # gabled front dormers
    s.dormer(4.2,-5.85,"S",6.7,w=1.15,h=1.55,depth=1.5)
    Wf=((-9.29,-1.66),(-2.83,-1.66)); Wr=((-2.83,5.06),(-9.29,5.06))
    s.win(Wf,0.32,1.05,0.15,2.6,"door"); s.win(Wf,0.72,0.95,1.0,2.75)
    for t in (0.32,0.72): s.win(Wf,t,0.9,3.7,5.05); s.win(Wr,t,0.9,3.7,5.05)
    s.win(Wr,0.72,0.95,1.0,2.75)
    s.win(((-9.29,5.06),(-9.29,-1.66)),0.5,0.9,1.0,2.7)

def refine(s):
    s.band(-2.83,8.09,-6.07,5.14,3.62,3.88,mat='trim',off=0.1)  # four-course belt course
    s.band(-2.83,8.09,-6.07,5.14,0.55,0.8,mat='trim',off=0.1)  # quarter-round watertable
    s.band(-2.83,8.09,-6.07,5.14,6.9,7.2,mat='trim',off=0.11)
    # broken-frieze entry: pilasters + pediment (Photo p.2)
    s.box(5.45,5.75,-6.32,-6.05,0.15,3.35,mat='trim'); s.box(6.95,7.25,-6.32,-6.05,0.15,3.35,mat='trim')
    s.roof_gable(5.35,7.35,-6.55,-5.95,3.35,3.95,axis="v",over=0.1)
    s.steps(((-2.83,-6.07),(8.09,-6.07)),0.83,w=1.9,top=0.4,n=3)
    # wing front porch in footprint recess, Photo p.1
    s.box(-9.29,-2.83,-4.9,-1.66,0,0.3,mat='trim')
    s.roof_shed_v(-9.29,-2.83,-4.9,-1.66,3.0,3.75,over=0.2)
    for u in (-8.9,-6.9,-4.9,-3.2): s.column(u,-4.65,0.3,3.0,0.09)
    s.box(-9.35,-9.2,-4.9,-1.9,0.3,2.9,mat='trim')  # lattice end panel

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Main eave 7.2 m, ridge 10.3 m, double chimney tops 11.2 m (two-and-a-half story, Photo p.1); wing eave 5.4 m. Overture height 6.02 m below main eave, not used as total.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
