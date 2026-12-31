#!/usr/bin/env python3
"""Nye, Gov. James W., Mansion (108 N. Minnesota St., Carson City).
Evidence: Gov. James W. Nye Mansion, 108 N Minnesota. NPS Text Section 7 + Photos pp.1-3 viewed (rear addition W, front bay). 1.5-story stone building, gable roof, front porch with stucco simulated joints behind it, bay windows (SW bay smaller/later, no matching trim), early rear wing addition, minor exterior alteration (HABS via Chambers).
MATCH: Assumptive flagged: top candidate score 33.4 (<34) but dist 6.6 m (<=25 m), margin 28.6. Accepted on proximity + stone-house footprint 219 m2.
Frame u at 0 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="75002128"; NAME="Nye, Gov. James W., Mansion"; GERS="8903084b-fe4b-470d-9c85-e60db0dd29d9"
ANG=0; EAVE=4.6; TOTAL=7.4
WALL=[0.68, 0.56, 0.43, 1]; ROOF=[0.38, 0.34, 0.3, 1]; ACCENT=[0.25, 0.22, 0.18, 1]; TEXTURE="stone"
ANCHOR=(-119.770693225,39.1642782)
FOOTPRINTS=[
 {'gersId': '8903084b-fe4b-470d-9c85-e60db0dd29d9', 'version': 2, 'outline': [[-119.7705731, 39.1643234], [-119.7708092, 39.1643295], [-119.7708133, 39.164233], [-119.7705773, 39.1642269], [-119.7705731, 39.1643234]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000059ebd51151f15dc0d87b968c089543402e5d1cf054f15dc04f22c2bf0895434099b44e0155f15dc045f64196059543408fa2732351f15dc0ce4f16630595434059ebd51151f15dc0d87b968c08954340",-119.770693225,39.1642782)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)
    # Round 1: footprint lock + massing
    s.box(-10.6,8.6,-5.6,5.6,0,0.6,mat='trim')
    s.walls(-7.5,6.5,-5.0,5.0,0.6,4.6)  # main stone block
    s.walls(-10.5,-7.5,-3.6,3.6,0.6,3.9)  # early rear (W) wing
    s.roof_gable(-7.5,6.5,-5.0,5.0,4.6,7.4,axis='u',over=0.45)
    s.roof_gable(-10.5,-7.5,-3.6,3.6,3.9,5.9,axis='u',over=0.35)
    s.walls(2.5,5.5,-6.3,-5.0,0.6,4.0,sides='ESW')  # S bay: vertical volume (stage 5)
    s.roof_hip(2.5,5.5,-6.3,-5.0,4.0,4.75,0.65,over=0.22)
    s.walls(-7.3,-5.0,-6.05,-5.0,0.6,3.7,sides='ESW')  # smaller later SW bay, plainer trim
    s.roof_hip(-7.3,-5.0,-6.05,-5.0,3.7,4.35,0.6,over=0.2)
    # Round 2: openings / identity features
    for v in (-2.6,0,2.6): s.column(8.3,v,0.6,3.5,0.14)  # front (E) porch
    s.roof_shed_u(6.5,8.8,-3.6,3.6,4.1,3.5,over=0.25)
    W((6.5,-5),(6.5,5),[0.5],1.1,0.7,3.1,'door'); W((6.5,-5),(6.5,5),[0.18,0.82],1.0,1.2,3.4)
    W((-6,-5),(6,-5),[0.08,0.42,0.68],1.0,1.2,3.4); W((-7.3,-6.05),(-5.0,-6.05),[0.3,0.7],0.75,1.15,3.3); W((6,5),(-6,5),[0.2,0.5,0.8],1.0,1.2,3.4)
    W((-10.5,-3.6),(-10.5,3.6),[0.5],1.0,1.2,3.2)
    W((2.5,-6.3),(5.5,-6.3),[0.25,0.5,0.75],0.8,1.0,3.65)
    s.win(((6.5,-5),(6.5,5)),0.5,0.8,5.2,6.4)  # gable window E
    s.steps(((8.8,-3.6),(8.8,3.6)),0.5,w=2.0,top=0.6,n=3)
    # Round 3: materials / refinement (candidate, pending judge)
    s.band(-7.5,6.5,-5.0,5.0,4.25,4.6,mat='trim',off=0.1)
    s.chimney(-4,0,6.4,8.0,0.8,mat='accent'); s.chimney(3.5,0,6.4,8.0,0.8,mat='accent')
    s.rail(((8.3,-3.4),(8.3,3.4)),0.6,1.55,n=10)
    # Stage 5: bay trim difference, front porch deck/entablature, stucco joints
    s.band(2.5,5.5,-6.3,-5.0,3.65,4.0,mat='trim',off=0.12)  # main bay cornice (SW bay: none)
    for u in (2.5,5.5): s.box(u-0.16,u+0.16,-6.45,-6.15,0.6,4.0,mat='trim')
    s.box(6.5,8.8,-3.6,3.6,0.35,0.6,mat='trim')  # porch deck
    s.box(8.05,8.55,-3.6,3.6,3.25,3.55,mat='trim')  # porch entablature
    for h in (1.7,2.45,3.2): s.box(6.5,6.63,-3.6,3.6,h,h+0.07,mat='trim')  # stucco simulated joints behind porch
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.6 m / ridge 7.4 m, 1.5-story stone house photo proportion; Overture height 5.14 m is ML mean, not ridge.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
