#!/usr/bin/env python3
"""Rosebud Hotel (80003734), todd County, South Dakota. Nomination Section 7 read + photos viewed 2026-12-31 (NPS cache). 1879 square 2-story frame hotel, facade west: hipped roof, centre + 2 interior rear chimneys, wood lap siding, stone foundation, 3 bays W/N/S both stories 6/6 sash, open front porch with shingled pediment over entrance, smaller south porch, 1-story rear (east) addition with windowed centre projection, twin entrances, bracketed canopies, roof deck walkway + exterior stair. MATCH: top candidate e3870120 named RST Communications Program, 341m2 rotated outline ~15x23m vs documented square plan - read as merged/oversize; square hotel + rear addition modelled centred in envelope. Held. No Mapillary used. Stage-5 fix round; candidate = stage 5, quality pending re-judge."""
FOOTPRINTS=[
 {'gersId': 'e3870120-e79c-4854-b218-9a7430fdeaab', 'version': 2, 'outline': [[-100.8535485, 43.2325743], [-100.8537263, 43.2325432], [-100.85366, 43.232342], [-100.8534822, 43.232373], [-100.8535179, 43.2324816], [-100.8535485, 43.2325743]]},
]
import math, sys
from pathlib import Path
REF='80003734'; NAME='Rosebud Hotel'
GERS='e3870120-e79c-4854-b218-9a7430fdeaab'
ANG=14; EAVE=6.5; TOTAL=9.6
WALL=[0.98, 0.97, 0.94, 1]; ROOF=[0.64, 0.61, 0.57, 1]; ACCENT=[0.25, 0.23, 0.21, 1]; TEXTURE='clapboard'
ANCHOR=(-100.85358698, 43.23246282)
WKB='010300000001000000060000003143e389a03659c0ef31a2fec49d45400c8fa273a33659c01f74bff9c39d4540d1798d5da23659c05ebef561bd9d4540f62dce739f3659c099bc0166be9d45403dc38a09a03659c0fc7502f5c19d45403143e389a03659c0ef31a2fec49d4540'
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)

def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4); s.B.c=s.T(-2.0,0)
    # Local u=east-ish depth, v=north-ish width (footprint rotated ~14 deg).
    # Stage-5: SQUARE main block 12x12 m (documented square plan), white lap
    # siding, rear addition with twin entrances/canopies/deck/stair legible.
    s.prism([(-8.5,-6.0),(3.5,-6.0),(3.5,6.0),(-8.5,6.0)],0,EAVE,mat="wall")          # square main
    s.prism([(3.5,-5.2),(7.6,-5.2),(7.6,5.2),(3.5,5.2)],0,3.4,mat="wall")              # rear addition
    s.prism([(7.6,-2.6),(8.7,-2.6),(8.7,2.6),(7.6,2.6)],0,3.4,mat="wall")              # windowed centre projection
    s.roof_hip(-8.5,3.5,-6.0,6.0,EAVE,9.35,inset=3.8,over=0.5)
    s.box(3.35,8.85,-5.35,5.35,3.4,3.62,"roof")                                       # addition flat roof/deck
    s.prism([(-10.3,-6.0),(-8.5,-6.0),(-8.5,6.0),(-10.3,6.0)],0,0.65,mat="trim")      # front porch deck W
    s.roof_shed_u(-10.5,-8.4,-6.1,6.1,3.35,3.95,over=0.2)
    s.prism([(-5.0,-7.7),(-1.0,-7.7),(-1.0,-6.0),(-5.0,-6.0)],0,0.65,mat="trim")      # south porch
    s.roof_shed_v(-5.1,-0.9,-7.85,-5.9,3.3,3.9,over=0.2)
    # Openings: 3 bays W/N/S both stories, 6/6 sash.
    W=((-8.5,6.0),(-8.5,-6.0)); N=((-8.5,6.0),(3.5,6.0)); S=((3.5,-6.0),(-8.5,-6.0))
    s.win(W,0.5,1.25,0.65,3.1,"door")
    for tt in (0.18,0.82): s.win(W,tt,1.05,1.15,3.15,"rect")
    for seg in (W,N,S):
        for tt in (0.18,0.5,0.82): s.win(seg,tt,1.05,4.15,6.05,"rect")
    for seg in (N,S):
        for tt in (0.18,0.82): s.win(seg,tt,1.05,1.15,3.15,"rect")
    s.win(S,0.72,1.1,0.65,3.0,"door")                                                 # south entrance
    # Rear addition: windowed centre projection + twin entrances set back
    # either side on the east face, bracketed canopies over each.
    E=((8.7,-2.6),(8.7,2.6))
    for tt in (0.22,0.5,0.78): s.win(E,tt,1.0,1.1,2.9,"rect")
    for seg in (((7.6,5.2),(7.6,2.6)),((7.6,-2.6),(7.6,-5.2))):
        s.win(seg,0.5,1.05,0.35,2.75,"door")                                          # twin entrances
    for v in (3.9,-3.9):  # lathe-cut bracketed canopies (shed + brackets)
        s.roof_shed_u(7.55,8.65,v-0.85,v+0.85,3.25,2.95,over=0.12)
        s.brackets(((8.55,v-0.8),(8.55,v+0.8)),2.95,n=3)
    # Second-story doors overhead at walkway ends, canopies repeated.
    for v in (4.2,-4.2):
        s.win(((3.5,v+0.6),(3.5,v-0.6)),0.5,1.0,3.62,6.0,"door")
        s.roof_shed_u(3.45,4.5,v-0.85,v+0.85,6.35,6.05,over=0.12)
        s.brackets(((4.4,v-0.8),(4.4,v+0.8)),6.05,n=3)
    for v in (-5.8,-2.9,2.9,5.8): s.column(-10.1,v,0.65,3.35,r=0.11,mat="trim")
    for u in (-4.8,-1.2): s.column(u,-7.5,0.65,3.3,r=0.11,mat="trim")
    s.roof_gable(-10.5,-8.4,-1.7,1.7,3.95,5.15,axis="u",over=0.15,gable="roof")        # shingled entrance pediment
    for u,v in ((-2.5,0.0),(2.6,4.4),(2.6,-4.4)):
        s.chimney(u,v,7.6,10.15,w=0.85,mat="accent")                                   # centre + 2 rear chimneys
    # Foundation, porch lattice rail, deck rails, exterior stair to deck.
    s.band(-8.5,3.5,-6.0,6.0,0,0.8,mat="trim",off=0.05)                               # stone foundation
    s.rail(((-10.25,-6.0),(-10.25,-1.2)),0.65,1.55,n=10); s.rail(((-10.25,1.2),(-10.25,6.0)),0.65,1.55,n=10)
    s.rail(((8.8,-5.2),(8.8,5.2)),3.62,4.5,n=12)                                      # roof-deck walkway rails
    s.rail(((3.6,5.3),(8.8,5.3)),3.62,4.5,n=8); s.rail(((8.8,-5.3),(4.6,-5.3)),3.62,4.5,n=7)
    for i in range(7):                                                                 # exterior stair to deck, S side
        s.box(4.2+i*0.62,4.82+i*0.62,-6.15,-5.35,0.25+i*0.48,0.5+i*0.48,"trim")
    s.rail(((4.2,-6.2),(8.35,-6.2)),3.9,4.5,n=8)                                      # stair/deck guard rail
    s.steps(((-10.3,6.0),(-10.3,-6.0)),0.5,w=2.2,top=0.65,n=4)
    for u,v in ((-2.5,0.0),(2.6,4.4),(2.6,-4.4)):
        s.box(u-0.55,u+0.55,v-0.55,v+0.55,9.95,10.15,"trim")
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Heights photo-estimated (see README); stage-5 fix round applied; quality pending independent re-judge.")
if __name__=="__main__":
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=5,extras={"held":True,"stage":5,"heldReason":'stage-5 fix: main block squared 12x12m, lap siding whitened/roof lightened, rear addition twin entrances + bracketed canopies + roof-deck walkway/second-story doors/exterior stair legible in rear render; oversize/merged footprint identity still unverified, quality pending re-judge',"footprintProblem":'merged'}))
