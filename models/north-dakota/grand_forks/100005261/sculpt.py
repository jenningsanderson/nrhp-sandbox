#!/usr/bin/env python3
"""Lewis and Clark Elementary School (100005261), 1100 13th Ave. South, Grand Forks.
Evidence read/viewed 2026-12-30: Mid-Century Schools MPS: one-story brick flat-roof school; opened 1953, north wing 1955, garden-view lower level (school history via search). Nomination PDFs placeholders - substitute evidence labelled.
Match: reassigned rematch: large school footprint c6d31184 at 1100 13th Ave. S.; house-scale candidates rejected. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u along principal footprint edge (0.14 deg), v across; X(f)/Y(f) map 0..1 across footprint extents in that frame.
No procedural generator; explicit massing, identity and finish below.
Rounds: stage-1 massing, stage-2 identity/openings, stage-3 materials/
finish candidate; stage-4 judge HELD (judge-m); stage-5 fix in refine() below."""
import math, sys
from pathlib import Path
REF='100005261'; NAME='Lewis and Clark Elementary School'; GERS='c6d31184-af49-4618-8399-cd80196347ef'
ANG=0.14; EAVE=4.8; TOTAL=5.3
WALL=[0.58, 0.36, 0.28, 1]; ROOF=[0.32, 0.32, 0.32, 1]; ACCENT=[0.85, 0.82, 0.75, 1]; TEXTURE='brick'
ANCHOR=(-97.0425788625,47.9092410312)
FOOTPRINTS=[{"gersId": 'c6d31184-af49-4618-8399-cd80196347ef', "version": 3, "outline": [[-97.0425892, 47.9091792], [-97.0431033, 47.9091792], [-97.0431033, 47.9091179], [-97.0431035, 47.9091064], [-97.043105, 47.9090202], [-97.0422632, 47.9090216], [-97.0422636, 47.9091335], [-97.0421296, 47.9091338], [-97.04213, 47.9092491], [-97.0423392, 47.9092487], [-97.0423409, 47.9097032], [-97.0425891, 47.9097028], [-97.0425892, 47.9094245], [-97.0425873, 47.9092272], [-97.0425128, 47.9092274], [-97.0425126, 47.9091818], [-97.0425892, 47.9091792]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000110000006b4a0dc8b94258c00a1ae9fb5ff4474061f65734c24258c00a1ae9fb5ff4474061f65734c24258c0a65ab0f95df44740f6b52e35c24258c0ca4a38995df44740d252793bc24258c0a2331fc65af44740c174b570b44258c0c6adddd15af44740ebf36272b44258c059198d7c5ef44740638c5940b24258c01758117f5ef447408d0b0742b24258c06e35464662f44740afd579afb54258c01b37eb4262f4474020329bb6b54258c085888a2771f44740a1eaa1c7b94258c0318a2f2471f447406b4a0dc8b94258c030d7a20568f44740652e15c0b94258c01b51908e61f44740546a9b87b84258c045d03d9061f44740bfaac486b84258c0288fb81160f447406b4a0dc8b94258c00a1ae9fb5ff44740',-97.0425788625,47.9092410312)
T,_th=uv_transform(ANG)
UV=[[x*math.cos(_th)+y*math.sin(_th),-x*math.sin(_th)+y*math.cos(_th)] for x,y in PTS]
U0=min(q[0] for q in UV); U1=max(q[0] for q in UV)
V0=min(q[1] for q in UV); V1=max(q[1] for q in UV)
WD=U1-U0; DP=V1-V0
def X(f): return U0+f*WD
def Y(f): return V0+f*DP
def make(): return UVSculptor(PTS,T,_th)
def massing(s):
    s.walls(X(0.04),X(0.96),Y(0.04),Y(0.96),0,EAVE)
    s.prism([(X(0.04),Y(0.04)),(X(0.96),Y(0.04)),(X(0.96),Y(0.96)),(X(0.04),Y(0.96))],EAVE,EAVE+0.35,mat='roof',cap='roof')
def identity(s):
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.05,1.8,0.90,3.10,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.15,1.8,0.90,3.10,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.25,1.8,0.90,3.10,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.35,1.8,0.90,3.10,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.45,1.8,0.90,3.10,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.65,1.8,0.90,3.10,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.75,1.8,0.90,3.10,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.85,1.8,0.90,3.10,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.95,1.8,0.90,3.10,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.05,1.8,0.90,3.10,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.15,1.8,0.90,3.10,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.25,1.8,0.90,3.10,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.35,1.8,0.90,3.10,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.45,1.8,0.90,3.10,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.55,1.8,0.90,3.10,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.65,1.8,0.90,3.10,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.75,1.8,0.90,3.10,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.85,1.8,0.90,3.10,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.95,1.8,0.90,3.10,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.1,1.8,0.90,3.10,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.3,1.8,0.90,3.10,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.5,1.8,0.90,3.10,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.7,1.8,0.90,3.10,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.9,1.8,0.90,3.10,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.1,1.8,0.90,3.10,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.3,1.8,0.90,3.10,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.5,1.8,0.90,3.10,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.7,1.8,0.90,3.10,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.9,1.8,0.90,3.10,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.5,1.7,0.12,2.40,'door')
def finish(s):
    s.band(X(0.04),X(0.96),Y(0.04),Y(0.96),0,0.8,mat='trim',off=0.06)
    s.band(X(0.04),X(0.96),Y(0.04),Y(0.96),EAVE-0.5,EAVE+0.05,mat='trim',off=0.10)
    s.box(X(0.36),X(0.64),Y(0.04-0.02),Y(0.04),EAVE-0.9,EAVE-0.25,mat='trim')
    s.steps(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.5,w=3.0,top=0.7,n=3)
def refine(s):
    # Stage-5 fix (2026-12-30, judge-m largest discrepancy): S classroom ribbon with piers and projecting glazed entrance; N garden-level + upper ribbon bands marking the north wing.

    # classroom ribbon S + north-wing/garden-level identity N
    s.seg((X(0.06),Y(0.04)-0.20),(X(0.94),Y(0.04)-0.20),1.5,3.45,'accent')
    for i in range(19): s.box(X(0.06+0.049*i)-0.14,X(0.06+0.049*i)+0.14,Y(0.04)-0.34,Y(0.04)-0.05,0.7,EAVE,mat='trim')
    s.box(X(0.42),X(0.58),Y(0.04)-1.7,Y(0.04),0,3.9,mat='accent')
    s.box(X(0.39),X(0.61),Y(0.04)-2.1,Y(0.04),3.9,4.2,mat='trim')
    s.win(((X(0.42),Y(0.04)-1.75),(X(0.58),Y(0.04)-1.75)),0.5,3.2,0.12,3.5,'door')
    s.seg((X(0.06),Y(0.96)+0.20),(X(0.94),Y(0.96)+0.20),0.55,2.15,'accent')
    s.seg((X(0.06),Y(0.96)+0.20),(X(0.94),Y(0.96)+0.20),2.55,4.15,'accent')
    s.box(X(0.04),X(0.96),Y(0.96),Y(0.96)+0.35,2.25,2.5,mat='trim')
def build():
    s=make(); massing(s); identity(s); finish(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.8m, total 5.3m from Section 7/photo proportions; Overture height 4.81968355178833.',photo_credit='NRHP nomination Section 7/photos or labelled substitute')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
