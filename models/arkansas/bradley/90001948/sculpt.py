#!/usr/bin/env python3
"""Martin, Dr. John Wilson, House (90001948), 200 Ash St., Warren.
Evidence: NPS nomination Section 7 read; Photos PDF not digitized (placeholder), nomination photos in Text PDF viewed where noted. Post-Civil-War two-storey wood-frame vernacular Greek Revival I-house, weatherboard, brick foundation, asphalt shingle roofs, ell-shaped/L plan: full-length shed-roof two-storey open front (south) porch on six turned posts each storey with jig-sawn balustrade upper, single-storey screened porch eastern end bay on chamfered columns, single-storey gable open entrance porch on rear ell gable end, shed-roof enclosed room west side of ell/north side of main. South facade six bays: screened porch sixth/east bay, central double-leaf entrances both floors (first with 11-pane transom + 6-pane half-sidelights), two 6/6 windows each side both floors. East: two 6/6 second flanking central exterior brick chimney (fireboxes both floors), door + 6/6 first, Craftsman eave brackets, ell three 3/1 windows. West similar chimney removed, shed room small 6/6 + door/2/2. North ell: gable porch east, two 3/1 west, shed room three 6/1 first + 6/6 second. Photo viewed (south porch).
MATCH: REJECTED point-in d25c9da6 (score 90, 71.2 m2 - outbuilding/garage, NumCBldg=3) and 101.0 m2 east neighbour. Chosen 900d7aae score 23.1, dist 16.9 m north, 327.0 m2 L-outline: south I-house front 15.8 m (six bays incl. screened-porch bay in SE notch) + rear ell north. Identity_held, confidence moderate-high. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0 deg, v perpendicular. No procedural generator; explicit dimensions from evidence."""
import math, sys
from pathlib import Path
REF="90001948"; NAME="Martin, Dr. John Wilson, House"; GERS="900d7aae-c880-49ad-b081-68a7b6049e38"
ANG=0; EAVE=6.8; TOTAL=9.2
WALL=[0.9, 0.86, 0.76, 1]; ROOF=[0.32, 0.31, 0.32, 1]; ACCENT=[0.24, 0.26, 0.28, 1]; TEXTURE="wood"
ANCHOR=(-92.06792247,33.61710450)
FOOTPRINTS=[
 {'gersId': '900d7aae-c880-49ad-b081-68a7b6049e38', 'version': 4, 'outline': [[-92.0680263, 33.6172142], [-92.0680228, 33.6170132], [-92.0678887, 33.6170148], [-92.0678899, 33.617084], [-92.0678524, 33.6170845], [-92.0678547, 33.6172163], [-92.0680263, 33.6172142]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000070000002571fb8a5a0457c03bd0f9df00cf404078584d7c5a0457c0a499dd49face40402691d849580457c0f1924957face4040a30ee14e580457c04371c79bfcce404021bd97b1570457c02b2ff99ffcce404050583dbb570457c0718797f100cf40402571fb8a5a0457c03bd0f9df00cf4040",-92.06792247,33.61710450)
T,_th=uv_transform(ANG)
def seg(u0,v0,u1,v1): return ((u0,v0),(u1,v1))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: I-house main block + rear ell + shed room
    s.walls(-9.3,3,-10,0,0,6.8); s.roof_gable(-9.3,3,-10,0,6.8,9.2,axis='u',over=0.45)
    s.walls(-9.6,0,0,12.4,0,3.6); s.roof_gable(-9.6,0,0,12.4,3.6,5.8,axis='v',over=0.35)
    s.walls(0,6.3,0,12.4,0,3.4); s.roof_shed_u(0,6.3,0,12.4,4.4,3.4,over=0.25)
    # Stage 2: openings
    F=seg(-9.3,-10,3,-10); E=seg(3,-10,3,0); W=seg(-9.3,0,-9.3,-10); Bk=seg(6.3,12.4,-9.6,12.4)
    s.win(F,0.5,1.7,0.4,2.9,'door'); s.win(F,0.5,1.5,3.9,6.3,'door')
    for t in (0.14,0.3,0.7,0.86): s.win(F,t,1.05,1.2,3.3); s.win(F,t,1.05,4.2,6.4)
    for t in (0.3,0.7): s.win(E,t,1.0,4.2,6.4); s.win(W,t,1.0,4.2,6.4); s.win(W,t,1.0,1.2,3.3)
    s.win(E,0.72,1.0,0.4,2.7,'door'); s.win(E,0.28,1.0,1.2,3.3)
    for t in (0.18,0.34,0.72,0.88): s.win(Bk,t,1.0,1.2,3.1)
    # Stage 3: two-storey front porch, screened bay, rear porch, chimney, brackets
    s.box(-9.3,6.3,-12.2,-10,0,0.45,mat='trim'); s.box(-9.3,6.3,-12.2,-10,3.55,3.8,mat='trim')
    s.box(-9.5,6.5,-12.5,-9.8,6.7,7.0,mat='roof')
    for u in (-8.8,-5.6,-2.4,0.8,4.0,6.0):
        s.column(u,-11.9,0.45,3.55,0.11,mat='trim'); s.column(u,-11.9,3.8,6.7,0.11,mat='trim')
    s.rail(seg(-9.1,-12.0,6.1,-12.0),3.8,4.65,n=18)
    s.walls(3,6.3,-12.2,-10,0.45,3.55,mat='accent')
    s.box(1,5,12.4,14.2,2.9,3.15,mat='roof')
    for u in (1.4,4.6): s.column(u,13.9,0.3,2.9,0.11,mat='trim')
    s.chimney(3.35,-5,0,9.6,0.95,mat='wall')
    s.brackets(seg(-9.3,-10.2,3,-10.2),6.7,n=9)
    s.steps(F,0.5,w=2.2,top=0.45,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.8m/total 9.2m inferred from nomination form, storeys and photo proportion; Overture height 5.702474594116211 not used directly.",photo_credit="NRHP nomination Text PDF photos (Photos PDF not digitized)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
