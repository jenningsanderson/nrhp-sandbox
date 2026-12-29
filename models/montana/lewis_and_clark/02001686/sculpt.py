#!/usr/bin/env python3
"""Bespoke HELD rebuild: Thomas P. Regan Cabin 02001686. Docstring: single-storey L-plan peeled logs saddle-notched, rubblestone foundation/retaining/deck SW wrap, massive battered rubblestone chimney, moderate roof exposed rafter tails wood shingles gable projections, S2 N1 E1 paired 4/4 windows shutters, E main door, kitchen rear projection."""
import argparse, json, math, sys
from pathlib import Path
REPO=next(q for q in Path(__file__).resolve().parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(REPO/"pipeline/manual")); sys.path.insert(0,str(REPO/"pipeline"))
from sculpt_lib import polygon_walls, polygon_cap, rect_pts, onion_dome, ModelSpec, cli_main
import manual_lib as ml
from manual_lib import Builder, P
# Footprint cache lives in sibling repo (restructured .cache-nrhp-match has no
# overture-montana.json); point manual_lib.ROOT there only for footprint().
ml.ROOT=Path.home()/"workspace/helena-procedural-buildings"
import build_nrhp_models as bm

REF="02001686"; NAME="Regan, Thomas P., Cabin"; GERS=None; HELD=True
WALL=[0.48, 0.36, 0.24, 1]; ROOF=[0.38, 0.33, 0.27, 1]; ACCENT=[0.16, 0.2, 0.22, 1]; TEXTURE="clapboard"
EAVE=2.9; TOTAL=4.9; NOTE="Held evidence-form, plan 9.5x6m estimated; FOOTPRINT IMPOSSIBLE in Overture 2026-12-16.0: nearest footprint 446m S, none within 350m of NAD27-verified NRHP point; not sited, not demolished evidence."

walls, cap, onion = polygon_walls, polygon_cap, onion_dome


PTS=rect_pts(-4.75,4.75,-3.0,3.0)  # estimated main 9.5x6m, ridge E-W, east door
def stage1(B):
    B.box("trim",-4.95,4.95,-3.2,3.2,0,0.55)                # rubblestone foundation
    walls(B,PTS,2.9,h0=0.55)
    B.gable(-4.75,4.75,-3.0,3.0,2.9,4.9,axis="x",over=0.45) # projecting gable ends
    B.box("wall",-3.6,-0.6,3.0,5.6,0.55,2.55)               # rear kitchen projection (L)
    B.gable(-3.6,-0.6,3.0,5.6,2.55,3.85,axis="y",over=0.3)
    B.box("trim",-5.9,1.5,-4.55,-3.0,0,0.5)                 # SW deck in stone foundation wall
    B.box("trim",-5.9,-4.75,-3.0,0.8,0,0.5)
    # massive battered stone chimney: stacked shrinking boxes
    B.box("trim",2.7,4.35,-1.05,1.05,0,2.2)
    B.box("trim",2.9,4.2,-0.88,0.88,2.2,4.1)
    B.box("trim",3.08,4.05,-0.72,0.72,4.1,5.85)
def stage2(B):
    E=[[4.75,-3.0],[4.75,3.0]]
    B.door(E[0],E[1],0.5,w=1.1,h0=0.55,h1=2.65)
    B.rect(E[0],E[1],0.18,1.25,1.15,2.45,mullions=2)        # paired 4/4 east
    S=[[4.75,-3.0],[-4.75,-3.0]]
    for t in (0.30,0.72): B.rect(S[0],S[1],t,1.25,1.15,2.45,mullions=2)
    N=[[-4.75,3.0],[4.75,3.0]]
    B.rect(N[0],N[1],0.72,1.25,1.15,2.45,mullions=2)
    B.steps(E[0],E[1],0.5,w=1.9,top=0.55,n=3)               # stone entry steps
def stage3(B):
    # log courses, shutters, exposed rafter tails, deck boards line
    for edge in ([[4.75,-3.0],[-4.75,-3.0]],[[-4.75,3.0],[4.75,3.0]]):
        for h in (1.0,1.75,2.62): B.strip(edge[0],edge[1],h,h+0.11,"trim",0.04)
    S=[[4.75,-3.0],[-4.75,-3.0]]
    for t in (0.30,0.72):
        for dt in (-0.085,0.085):
            B.poly(S[0],S[1],t+dt,0.55,[(-.5,1.1),(.5,1.1),(.5,2.5),(-.5,2.5)],"wall",0.09)
    for i in range(11):                                      # rafter tails S eave
        x=-4.5+i*0.9; B.box("wall",x-0.07,x+0.07,-3.62,-3.05,2.72,2.9)
    for i in range(8):
        x=-5.7+i*0.95; B.box("wall",x,x+0.72,-4.5,-3.05,0.5,0.62)  # decking


def stage4(B):
    # JUDGE FIX (held form): east entry plain, chimney cap missing; add east
    # shutters and stone chimney cap. Siting unchanged.
    E=[[4.75,-3.0],[4.75,3.0]]
    for dt in (-0.14,0.14):
        B.poly(E[0],E[1],0.18+dt,0.5,[(-.5,1.1),(.5,1.1),(.5,2.5),(-.5,2.5)],"wall",0.09)
    B.box("trim",2.95,4.18,-0.85,0.85,5.85,6.08)
    B.strip(E[0],E[1],2.62,2.78,"trim",0.08)

def stage6(B):
    # ROUND 6 held fix: north shutters, board window heads/sills proud
    # S+N+E, saddle-notch corner log ends. Contributing pit toilet 26m NE
    # (Section 7) NOT modelled: true offset would wreck model bounds/render.
    N=[[-4.75,3.0],[4.75,3.0]]
    for dt in (-0.09,0.09):
        B.poly(N[0],N[1],0.72+dt,0.55,[(-.5,1.1),(.5,1.1),(.5,2.5),(-.5,2.5)],"wall",0.09)
    for edge,ts in (([[4.75,-3.0],[-4.75,-3.0]],(0.30,0.72)),(N,(0.72,)),([[4.75,-3.0],[4.75,3.0]],(0.18,))):
        for t in ts:
            B.poly(edge[0],edge[1],t,1.45,[(-.5,2.45),(.5,2.45),(.5,2.62),(-.5,2.62)],"trim",0.11)
            B.poly(edge[0],edge[1],t,1.45,[(-.5,1.02),(.5,1.02),(.5,1.18),(-.5,1.18)],"trim",0.11)
    for x,y in ((-4.75,-3.0),(4.75,-3.0),(-4.75,3.0),(4.75,3.0)):
        for h in (0.8,1.4,2.0,2.6):
            B.box("wall",x-0.22,x+0.22,y-0.22,y+0.22,h,h+0.24)

def build(stage):
    B=Builder(PTS)
    stage1(B)
    if stage>=2: stage2(B)
    if stage>=3: stage3(B)
    if stage>=4: stage4(B)  # independent judge fix, tranche E
    if stage>=6: stage6(B)  # round 6 held fix, sculptor not judge
    return B

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL, NOTE, photo_credit='NRHP nomination Photos PDF')
def main():
    cli_main(SPEC, build, Path(__file__).parent, wall_color_from_stage=6,
             extras_factory=lambda stage: {"held":HELD,"stage":stage,"sculptOriginLocal":[0,0],"overtureRelease":"2026-12-16.0","footprintImpossible":"nearest 5a26bf41 12m2 446m S; none within 350m of -112.304174,46.578118 (NAD27 UTM 400137/5158903)",
        "method":"manual bespoke sculpt.py (tranche E rebuild); manual_lib primitives; no generic generator, no photo textures"},
             held=HELD, set_bm_root=True, final_stage=6)
if __name__=="__main__": main()
