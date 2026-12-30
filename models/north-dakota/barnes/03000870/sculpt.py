#!/usr/bin/env python3
"""Midland Continental Railroad Depot, 401 Railway St., Wimbledon.
Evidence: Midland Continental Railroad Depot, 401 Railway St, Wimbledon. Section 7 + Photos 1-3: 24x54ft two-story wood-frame combination freight/passenger depot, hip roof with deep soffit, drop siding, single-story bay window south elevation, brick chimney at ridge centre, paired 2/2 windows, sliding freight doors, Wimbledon signs. NRHP point-in footprint (12.9x24.3m parallelogram) rejected by size; Overture-named Midland Continental Depot Transportation Museum footprint 221m away is 17.9x7.4m = 54x24ft exact, chosen. u NW along long axis, front SW (+v).
Match: reassignment: point-in rejected by size; named museum footprint dims exact 54x24ft. GERS 9c851dab-cca3-4a99-af15-66fe398d02a8 v1, score 15.4, 221.5m from NRHP point, 160.9m2, Overture 2026-12-16.0.
Anchor = footprint ring vertex-mean (-98.45911057500001, 47.168618975), never the NRHP point. Frame u at 144deg from east, v 90deg CCW.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1 massing, stage-2 identity/openings, stage-3 materials/finish candidate (no stage-4; separate judge follows). Sculptor pass only, no self-judging."""
import math, sys
from pathlib import Path
REF='03000870'; NAME='Midland Continental Railroad Depot'; GERS='9c851dab-cca3-4a99-af15-66fe398d02a8'
ANG=144; EAVE=6.8; TOTAL=9.2
WALL=[0.9, 0.87, 0.78, 1]; ROOF=[0.36, 0.34, 0.32, 1]; ACCENT=[0.22, 0.28, 0.34, 1]; TEXTURE='clapboard'
ANCHOR=(-98.45911057500001,47.168618975)
FOOTPRINTS=[
 {"gersId": '9c851dab-cca3-4a99-af15-66fe398d02a8', "version": 1, "outline": [[-98.4589794, 47.1686032], [-98.4591723, 47.1686992], [-98.4592417, 47.1686348], [-98.4590489, 47.1685387], [-98.4589794, 47.1686032]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000050000006a2222eb5f9d58c01f0027ca94954740aaee3614639d58c0416e75ef97954740689d4c37649d58c0d77b3bd395954740f230a30e619d58c0204e16ad929547406a2222eb5f9d58c01f0027ca94954740',ANCHOR[0],ANCHOR[1])
T,_th=uv_transform(ANG)
def make():
    return UVSculptor(PTS,T,_th)
def row(s,seg,ts,w,h0,h1,kind="rect"):
    for t in ts: s.win(seg,t,w,h0,h1,kind)
def massing(s):
    s.walls(-8.2,8.2,-3.7,3.7,0,6.8)
    s.roof_hip(-8.2,8.2,-3.7,3.7,6.8,9.2,4.5)
    s.walls(-1.5,1.5,3.7,4.6,0,3.6)
    s.roof_hip(-1.5,1.5,3.7,4.6,3.6,4.4,0.8)

def identity(s):
    row(s,((-8.2,3.7),(8.2,3.7)),[0.12,0.3,0.7,0.88],1.2,1.6,4.0)
    row(s,((-8.2,3.7),(8.2,3.7)),[0.12,0.3,0.5,0.7,0.88],1.2,4.8,6.4)
    row(s,((8.2,-3.7),(-8.2,-3.7)),[0.15,0.38,0.62,0.85],1.2,4.8,6.4)
    row(s,((8.2,-3.7),(-8.2,-3.7)),[0.2,0.8],1.2,1.6,4.0)
    s.win(((8.2,-3.7),(-8.2,-3.7)),0.5,2.6,0.3,3.8,"door")
    s.win(((-8.2,3.7),(-8.2,-3.7)),0.5,1.6,4.8,6.4)
    row(s,((-8.2,3.7),(-8.2,-3.7)),[0.3,0.7],1.1,1.6,4.0)
    s.win(((8.2,-3.7),(8.2,3.7)),0.5,1.6,4.8,6.4)

def finish(s):
    s.band(-8.2,8.2,-3.7,3.7,6.45,6.85,mat="trim",off=0.12)
    s.chimney(0,0,8.6,10.2,0.65,mat="wall")
    s.box(-6.5,-3.5,3.75,3.95,4.15,4.75,mat="trim")
    s.box(3.5,6.5,3.75,3.95,4.15,4.75,mat="trim")

def refine(s):
    # Bay window, sliding freight doors, Wimbledon sign boards, fuller long elevations
    row(s,((-1.5,4.65),(1.5,4.65)),[0.2,0.5,0.8],0.72,1.3,3.2)
    s.win(((-1.5,3.7),(-1.5,4.6)),0.5,0.65,1.3,3.2)
    s.win(((1.5,4.6),(1.5,3.7)),0.5,0.65,1.3,3.2)
    s.band(-1.6,1.6,3.6,4.75,3.45,3.75,mat="trim",off=0.1)
    for u0,u1 in ((-8.35,-8.05),(8.05,8.35)):
        s.box(u0,u1,-1.5,1.5,0.25,3.9,mat="wall")
        s.box(u0-0.06,u1+0.06,-1.62,1.62,3.9,4.12,mat="trim")
        for v in (-1.0,0,1.0): s.box(u0-0.05,u1+0.05,v-0.07,v+0.07,0.35,3.8,mat="trim")
    s.box(-3.4,3.4,3.72,3.98,4.25,5.05,mat="trim")
    s.box(-3.15,3.15,3.9,4.04,4.42,4.88,mat="accent")
    s.box(-3.4,3.4,-3.98,-3.72,4.25,5.05,mat="trim")
    s.box(-3.15,3.15,-4.04,-3.9,4.42,4.88,mat="accent")
    row(s,((-8.2,3.7),(8.2,3.7)),[0.5],1.2,1.6,4.0)
    row(s,((8.2,-3.7),(-8.2,-3.7)),[0.38,0.62],1.2,4.8,6.4)
    s.band(-8.2,8.2,-3.7,3.7,0.12,0.55,mat="trim",off=0.09)

def build():
    s=make(); massing(s); identity(s); finish(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.8m two stories, hip ridge 9.2m from Photos.',photo_credit='NRHP nomination Text/Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
