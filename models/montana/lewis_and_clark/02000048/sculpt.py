#!/usr/bin/env python3
"""Bespoke rebuild: Montana State Arsenal 02000048. Evidence index group/judge: Art Moderne 1940-42, 7-bay, flat roof/parapet, raised arched drill-hall roof, white+blue/black/gray bands, 4 pilasters beyond roofline, 3 double doors, window counts front 3/1/2 east 8/9 west 5/5 north 6/6, signage band+flagpole (judge), footprint rotated ~29deg front SE stepped, 148x153ft nomination vs 2355m2 footprint."""
import argparse, json, math, sys
from pathlib import Path
REPO=next(q for q in Path(__file__).resolve().parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(REPO/"pipeline/manual")); sys.path.insert(0,str(REPO/"pipeline"))
from sculpt_lib import polygon_walls, polygon_cap, rect_pts, onion_dome, ModelSpec, cli_main
import footprints
FOOTPRINTS=[
 {'gersId':'16e71681-e607-4dd2-8514-3d012f5ef647','version':2,
  'outline':[[-112.0322558,46.5988737],[-112.0327472,46.5986832],[-112.0326313,46.5985421],[-112.0326552,46.5985329],[-112.0325965,46.5984614],[-112.0325006,46.5984986],[-112.0323859,46.598359],[-112.0323171,46.5983857],[-112.0322997,46.5983645],[-112.0322628,46.5983789],[-112.0322426,46.5983543],[-112.032095,46.5984115],[-112.0319462,46.5984692],[-112.0319662,46.5984936],[-112.0319377,46.5985047],[-112.0319453,46.5985304],[-112.0318691,46.5985599],[-112.0321339,46.5988823],[-112.0322317,46.5988444],[-112.0322558,46.5988737]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
from manual_lib import Builder, P
import build_nrhp_models as bm

REF="02000048"; NAME="Montana State Arsenal, Armory and Drill Hall"; GERS='16e71681-e607-4dd2-8514-3d012f5ef647'; HELD=False
WALL=[0.86, 0.84, 0.8, 1]; ROOF=[0.45, 0.46, 0.47, 1]; ACCENT=[0.14, 0.22, 0.34, 1]; TEXTURE="stucco"
EAVE=8.6; TOTAL=13.2; NOTE="Eave 8.6 photo/story (Overture 5.98 understates two tall storeys); drill-hall vault to ~13.2 estimated."

walls, cap, onion = polygon_walls, polygon_cap, onion_dome


PTS,_b=ml.footprint(GERS)
def stage1(B):
    walls(B,PTS,8.6); cap(B,PTS,8.6,"roof")
    # raised arched drill-hall vault: axis parallel SE front (dir ~ (1,0.35)),
    # arc across perpendicular; centreline from (-16,-6) to (16,5)
    import math as m
    ax,ay=0.94,0.33; px,py=-0.33,0.94
    for i in range(9):
        a0=m.pi*i/9; a1=m.pi*(i+1)/9
        o0=15*m.cos(a0); o1=15*m.cos(a1)
        h0=8.6+4.6*m.sin(a0); h1=8.6+4.6*m.sin(a1)
        p=lambda s,o:[s*ax+o*px, s*ay+o*py]
        B.roof_quad("roof",(p(-19,o0),h0),(p(19,o0),h0),(p(19,o1),h1),(p(-19,o1),h1))
def stage2(B):
    # SE front edges (footprint pts indices): 10->11 entry bay, 11->12 east flank
    F=[PTS[10],PTS[11]]; E=[PTS[11],PTS[12]]
    for t in (0.30,0.50,0.70):                              # 3 double doors
        B.door(F[0],F[1],t,w=1.9,h0=0.0,h1=3.3,double=True,transom=True)
    for t in (0.14,0.86): B.rect(F[0],F[1],t,1.5,1.2,4.4,mullions=3)
    for t in (0.22,0.5,0.78): B.rect(F[0],F[1],t,1.6,5.4,7.9,mullions=3)
    for t in (0.25,0.55,0.85):                              # east flank bays kept (judge)
        B.rect(E[0],E[1],t,1.4,1.2,4.4,mullions=2); B.rect(E[0],E[1],t,1.4,5.4,7.9,mullions=2)
    # west + north window rhythms (counts simplified to visible edges)
    W=[PTS[1],PTS[2]]
    for t in (0.2,0.45,0.7,0.9): B.rect(W[0],W[1],t,1.4,1.4,4.6,mullions=2)
    N=[PTS[17],PTS[0]]
    for t in (0.25,0.55,0.85): B.rect(N[0],N[1],t,1.4,1.4,4.6,mullions=2)
    # 4 pilasters beyond roofline on front (rotated boxes)
    import math as m
    yaw=m.atan2(-(F[1][1]-F[0][1]),F[1][0]-F[0][0])
    for t in (0.08,0.40,0.60,0.92):
        x=F[0][0]+(F[1][0]-F[0][0])*t; y=F[0][1]+(F[1][1]-F[0][1])*t
        B.g.box("trim",[x,4.9,-y],[0.85,9.8,0.85],yaw=yaw)
def stage3(B):
    F=[PTS[10],PTS[11]]
    B.strip(F[0],F[1],4.75,5.15,"accent",0.08)              # blue/black band
    B.strip(F[0],F[1],8.15,8.62,"accent",0.08)              # parapet band
    B.strip(F[0],F[1],6.05,6.85,"trim",0.09)                # signage band, lettering not fabricated
    B.steps(F[0],F[1],0.5,w=5.0,top=0.45,n=3)
    # flagpole before entry
    x=F[0][0]+(F[1][0]-F[0][0])*0.5+2.2; y=F[0][1]+(F[1][1]-F[0][1])*0.5-3.4
    B.g.cylinder("trim",[x,0,-y],0.07,11.0,segments=8)
    B.box("accent",x,x+1.7,y-0.03,y+0.03,9.9,10.75)         # flag slab (no emblem fabricated)


def stage4(B):
    # JUDGE FIX: 7-bay front / east flank rhythm unreadable; add bay divisions
    # and extra east-flank + front upper windows within documented counts.
    F=[PTS[10],PTS[11]]; E=[PTS[11],PTS[12]]
    for t in (0.20,0.35,0.50,0.65,0.80):
        B.poly(F[0],F[1],t,0.22,[(-.5,0),(.5,0),(.5,8.15),(-.5,8.15)],"trim",0.10)
    for t in (0.40,0.70):
        B.rect(E[0],E[1],t,1.4,1.2,4.4,mullions=2)
        B.rect(E[0],E[1],t,1.4,5.4,7.9,mullions=2)
    B.strip(E[0],E[1],4.75,5.15,"accent",0.08)
    B.strip(E[0],E[1],8.15,8.62,"accent",0.08)

def build(stage):
    B=Builder(PTS)
    stage1(B)
    if stage>=2: stage2(B)
    if stage>=3: stage3(B)
    if stage>=4: stage4(B)  # independent judge fix, tranche E
    return B

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL, NOTE, photo_credit='NRHP nomination Photos PDF')
def main():
    cli_main(SPEC, build, Path(__file__).parent, wall_color_from_stage=None,
             extras_factory=lambda stage: {"held":HELD,"stage":stage,"sculptOriginLocal":[0,0],
        "method":"manual bespoke sculpt.py (tranche E rebuild); manual_lib primitives; no generic generator, no photo textures"},
             held=HELD, set_bm_root=True, final_stage=4)
if __name__=="__main__": main()
