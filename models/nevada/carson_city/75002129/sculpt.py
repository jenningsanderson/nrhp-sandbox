#!/usr/bin/env python3
"""Rinckel Mansion (102 N. Curry St., Carson City).
Evidence: Rinckel Mansion, 102 N Curry (NW corner King/Curry, entrance E). NPS Text Section 7 + Photos pp.1-3 viewed. Approx 40x40 ft square, two stories, pressed grey brick, sandstone ashlar foundation, one-story six-sided porch centre E front between two canted bays, square/polygonal porch columns on pedestals, two-bay wood porch S wall of W wing with sheet-metal shed roof, three patterned chimneys, stamped sheet-metal hexagon roof, ornamental metal cresting, no dormers, bracketed cornice/panelled frieze, double door + etched-glass transom.
MATCH: Assumptive flagged: top score 32.0 (<34), dist 8.0 m (<=25 m), margin 13.6; footprint 261 m2 covers main square + W wing. Accepted.
Frame u at 0 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="75002129"; NAME="Rinckel Mansion"; GERS="82702bb6-934f-483e-b329-c68c4dcb9e4f"
ANG=0; EAVE=7.6; TOTAL=11.55
WALL=[0.62, 0.58, 0.54, 1]; ROOF=[0.34, 0.32, 0.3, 1]; ACCENT=[0.24, 0.22, 0.2, 1]; TEXTURE="brick"
ANCHOR=(-119.76816375000001,39.16415378)
FOOTPRINTS=[
 {'gersId': '82702bb6-934f-483e-b329-c68c4dcb9e4f', 'version': 2, 'outline': [[-119.7680121, 39.16407], [-119.7680128, 39.164191], [-119.7681654, 39.1641905], [-119.7681656, 39.1642137], [-119.7682152, 39.1642135], [-119.768215, 39.164189], [-119.7682517, 39.1641888], [-119.7682513, 39.1641058], [-119.7681743, 39.1641061], [-119.7681741, 39.1640694], [-119.7680121, 39.16407]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b000000ab1b391c27f15dc09b20ea3e0095434033ba281f27f15dc016a6ef3504954340cdba359f29f15dc02de8bd3104954340627a0ca029f15dc00f875bf404954340911216702af15dc0e607aef204954340fc523f6f2af15dc075ae2825049543402ba62d092bf15dc04b2f7b2304954340022780072bf15dc0be0a3a6b019543402c088ac429f15dc07c49be6d019543409748b3c329f15dc01ea3e13900954340ab1b391c27f15dc09b20ea3e00954340",-119.76816375000001,39.16415378)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)
    # Round 1: footprint lock + massing
    s.box(-10.4,10.6,-6.6,6.6,0,0.9,mat='trim')
    s.walls(-2.0,10.2,-6.1,6.1,0.9,7.6)  # 40x40 ft main square
    s.walls(-10.2,-2.0,-4.2,4.2,0.9,6.2)  # W (kitchen) wing
    s.roof_hip(-2.0,10.2,-6.1,6.1,7.6,11.2,3.1,over=0.55)  # stage 5: raised/segmented hexagon roof
    s.roof_gable(-10.2,-2.0,-4.2,4.2,6.2,8.4,axis='u',over=0.4)
    for sgn in (-1,1):
        s.cyl(10.0,sgn*4.55,1.95,0.9,7.6,seg=6)  # enlarged canted bays (stage 5)
        s.cone(10.0,sgn*4.55,2.25,7.6,9.15,seg=6)
    # Round 2: openings / identity features
    for u,v in ((13.2,-2.8),(13.2,-0.95),(13.2,0.95),(13.2,2.8),(12.0,-3.45),(12.0,3.45)):
        s.box(u-0.34,u+0.34,v-0.34,v+0.34,0.9,1.75,mat='trim')  # porch pedestals
        s.column(u,v,1.75,4.3,0.2)  # six-sided E porch, square/polygonal columns
    s.roof_hip(10.2,13.9,-3.75,3.75,4.3,5.5,1.6,over=0.3)  # enlarged polygonal porch roof
    W((10.2,-6.1),(10.2,6.1),[0.5],1.7,1.0,3.9,'door'); W((10.2,-6.1),(10.2,6.1),[0.5],1.7,4.0,4.5)
    W((10.2,-6.1),(10.2,6.1),[0.22,0.78],1.05,4.9,7.0)
    W((-1,-6.1),(9,-6.1),[0.2,0.5,0.8],1.05,1.6,4.0); W((-1,-6.1),(9,-6.1),[0.2,0.5,0.8],1.05,4.9,7.0)
    W((9,6.1),(-1,6.1),[0.2,0.5,0.8],1.05,1.6,4.0); W((9,6.1),(-1,6.1),[0.2,0.5,0.8],1.05,4.9,7.0)
    for u in (-8.5,-5.5): s.column(u,-5.9,0.9,3.7,0.14)  # S porch of W wing
    s.roof_shed_v(-10.0,-3.0,-6.2,-4.2,3.7,4.4,over=0.25)
    W((-9,-4.2),(-3,-4.2),[0.3,0.7],1.0,1.6,3.9); W((-10.2,-4.2),(-10.2,4.2),[0.5],1.1,1.0,3.6,'door')
    s.steps(((13.9,-3.75),(13.9,3.75)),0.5,w=2.4,top=0.9,n=4)
    for sgn in (-1,1): W((11.9,sgn*3.75),(11.9,sgn*5.35),[0.5],0.95,1.6,4.0); W((11.9,sgn*3.75),(11.9,sgn*5.35),[0.5],0.95,4.9,7.0)  # bay windows
    # Round 3: materials / refinement (candidate, pending judge)
    s.band(-2.0,10.2,-6.1,6.1,7.05,7.6,mat='trim',off=0.14)
    s.brackets(((10.5,-6.1),(10.5,6.1)),7.05,n=10); s.brackets(((-2,-6.4),(10,-6.4)),7.05,n=12)
    s.box(1.35,6.85,-0.09,0.09,11.15,11.55,mat='accent')  # ornamental cresting on raised ridge
    for u in (1.8,3.1,4.4,5.7): s.box(u-0.07,u+0.07,-0.07,0.07,11.55,11.85,mat='accent')  # cresting finials
    for u,v,h0,h1 in ((4,5.6,8.6,11.5),(8,-5.6,8.6,11.5),(-9.6,-3.2,7.2,9.6)):
        s.chimney(u,v,h0,h1,0.6,mat='accent')  # slimmed patterned chimneys (stage 5)
        s.box(u-0.38,u+0.38,v-0.38,v+0.38,h1-0.85,h1-0.62,mat='trim')  # patterned band
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.6 m / ridge 11.2 m + cresting 11.55 m (stage 5) two-story photo proportion; Overture 4.88 m ML rejected.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
