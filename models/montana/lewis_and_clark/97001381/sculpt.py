#!/usr/bin/env python3
"""Bespoke rebuild: Wolf Creek Hotel 97001381. Docstring/index: 2.5-storey rectangular high hipped roof wide clapboards, shallow hipped front porch turned posts concrete floor, two doorways, 2nd-storey heads tie cornice, two hipped front dormers 1/1, cupola lost, east shed porch T-111; attached log house west front gable full porch square posts drop siding brown (judge), 2/2 flanking door, gable window. Front south Main St, 5 upper bays."""
import argparse, json, math, sys
from pathlib import Path
REPO=next(q for q in Path(__file__).resolve().parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(REPO/"pipeline/manual")); sys.path.insert(0,str(REPO/"pipeline"))
from sculpt_lib import polygon_walls, polygon_cap, rect_pts, onion_dome, ModelSpec, cli_main
import footprints
FOOTPRINTS=[
 {'gersId':'0b214590-7535-441b-af40-70573b0a6e71','version':4,
  'outline':[[-112.0706016,47.0063981],[-112.0703497,47.0063726],[-112.070325,47.0064853],[-112.0705271,47.0065058],[-112.0705357,47.0064664],[-112.0705855,47.0064715],[-112.0706016,47.0063981]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
from manual_lib import Builder, P
import build_nrhp_models as bm

REF="97001381"; NAME="Wolf Creek Hotel"; GERS='0b214590-7535-441b-af40-70573b0a6e71'; HELD=False
WALL=[0.88, 0.86, 0.8, 1]; ROOF=[0.36, 0.33, 0.3, 1]; ACCENT=[0.42, 0.29, 0.18, 1]; TEXTURE="clapboard"
EAVE=6.0; TOTAL=9.3; NOTE="Eave 6.0 Overture height; ridge 9.3 photo-estimated; log house west attached."

walls, cap, onion = polygon_walls, polygon_cap, onion_dome


PTS,_b=ml.footprint(GERS)  # main block; log house 38a5c899 west, offset approx
def stage1(B):
    walls(B,PTS,6.0)
    B.hip(-11.0,10.0,-7.3,7.5,6.0,9.3,4.2)                 # high hipped roof over bbox
    # front (south) porch along edge PTS0->PTS1, shallow hip slab + posts zone
    B.box("roof",-11.2,8.4,-9.15,-6.2,3.05,3.38)
    B.box("trim",-11.2,8.4,-9.15,-6.2,0,0.22)               # concrete floor
    # attached log house west (brown accent walls), front gable south
    log=rect_pts(-20.6,-11.3,-4.9,4.3)
    walls(B,log,4.55,mat="accent")
    B.gable(-20.6,-11.3,-4.9,4.3,4.55,7.15,axis="y",gable_mat="accent")
    B.box("roof",-20.8,-11.1,-6.55,-4.9,2.75,3.02)          # log porch roof
    B.box("accent",9.2,11.15,-4.6,1.8,0,2.85)               # east T-111 shed porch
    B.box("roof",9.05,11.3,-4.75,1.95,2.85,3.12)
def stage2(B):
    S=[PTS[0],PTS[1]]                                        # south front
    B.door(S[0],S[1],0.50,w=1.25,h0=0.22,h1=2.85)           # centre stair hall
    B.door(S[0],S[1],0.82,w=1.25,h0=0.22,h1=2.85)           # east lobby
    for t in (0.10,0.28,0.66): B.rect(S[0],S[1],t,1.05,0.95,2.75,mat="roof")
    for t in (0.10,0.28,0.46,0.64,0.84):                    # 5 upper bays, heads to cornice
        B.rect(S[0],S[1],t,1.0,3.85,5.85,mat="roof")
    for x in (-10.6,-7.6,-4.6,-1.6,1.4,4.4,7.6): B.column(x,-8.85,0.22,3.05,r=0.09)
    # two hipped front dormers on south slope
    for x in (-6.2,2.6):
        B.box("wall",x-0.85,x+0.85,-6.55,-5.15,6.55,7.85)
        B.hip(x-0.85,x+0.85,-6.55,-5.15,7.85,8.55,0.55,over=0.16)
        B.rect([x-0.85,-6.55],[x+0.85,-6.55],0.5,0.85,6.85,7.7,mat="roof")
    E=[PTS[1],PTS[2]]
    for t in (0.35,0.7): B.rect(E[0],E[1],t,1.0,3.85,5.85,mat="roof")
    # log house door + 2/2 flanking + gable window
    LS=[[-20.6,-4.9],[-11.3,-4.9]]
    B.door(LS[0],LS[1],0.5,w=1.1,h0=0.15,h1=2.6)
    for t in (0.20,0.80): B.rect(LS[0],LS[1],t,0.95,1.05,2.65,mat="roof")
    B.rect(LS[0],LS[1],0.5,0.85,4.95,6.05,mat="roof")
    for x in (-20.2,-17.6,-15.0,-12.4): B.column(x,-6.35,0.1,2.75,r=0.11,square=True)
def stage3(B):
    # cornice + cornerboards main; drop-siding courses log house (judge material split)
    S=[PTS[0],PTS[1]]; B.strip(S[0],S[1],5.82,6.08,"trim",0.09)
    LS=[[-20.6,-4.9],[-11.3,-4.9]]
    for h in (0.85,1.55,2.95,3.65,4.3): B.strip(LS[0],LS[1],h,h+0.12,"trim",0.05)
    LW=[[-20.6,4.3],[-20.6,-4.9]]
    for h in (0.85,1.55,2.95,3.65): B.strip(LW[0],LW[1],h,h+0.12,"trim",0.05)
    B.chimney(-3.0,1.5,8.0,9.85,w=0.75); B.chimney(-16.0,0.5,6.2,7.8,w=0.7)
    B.steps(S[0],S[1],0.5,w=2.4,top=0.35,n=2)


def stage4(B):
    # JUDGE FIX: east wall blank, porch fascia/upper bays weak; add east
    # windows, porch fascia and upper-bay head trim.
    E=[PTS[1],PTS[2]]
    for t in (0.35,0.7): B.rect(E[0],E[1],t,1.0,0.95,2.75,mat="roof")
    B.box("trim",-11.2,8.4,-9.22,-9.08,2.82,3.10)
    S=[PTS[0],PTS[1]]; B.strip(S[0],S[1],3.62,3.85,"trim",0.09)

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
