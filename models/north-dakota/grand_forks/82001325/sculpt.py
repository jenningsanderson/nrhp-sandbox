#!/usr/bin/env python3
"""Grand Forks City Hall (82001325), 404 N. 2nd Ave., Grand Forks.
Evidence read/viewed 2026-12-30: Grand Forks City Hall (1911) Beaux Arts Classicism, 2.5 stories + raised basement, stone/brick, flat roof, 3-bay front, arched central entry; text + photos viewed.
Match: certain: point-in named footprint, score 115, 1559.4m2. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u along principal footprint edge (-39.75 deg), v across; X(f)/Y(f) map 0..1 across footprint extents in that frame.
No procedural generator; explicit massing, identity and finish below.
Rounds: stage-1 massing, stage-2 identity/openings, stage-3 materials/
finish candidate; stage-4 judge HELD (judge-m); stage-5 fix in refine() below."""
import math, sys
from pathlib import Path
REF='82001325'; NAME='Grand Forks City Hall'; GERS='3ee40b10-0e56-41bd-9ac3-f2109eb74bd0'
ANG=-39.75; EAVE=10.0; TOTAL=11.6
WALL=[0.82, 0.76, 0.66, 1]; ROOF=[0.35, 0.33, 0.3, 1]; ACCENT=[0.28, 0.38, 0.44, 1]; TEXTURE='stone'
ANCHOR=(-97.0347375929,47.9258733714)
FOOTPRINTS=[{"gersId": '3ee40b10-0e56-41bd-9ac3-f2109eb74bd0', "version": 2, "outline": [[-97.0344785, 47.9256445], [-97.0342863, 47.925803], [-97.0344984, 47.9259151], [-97.0344879, 47.9259232], [-97.0345412, 47.9259518], [-97.0345684, 47.9259282], [-97.0348978, 47.9261141], [-97.0349945, 47.92604], [-97.0349548, 47.9260181], [-97.0351617, 47.9258585], [-97.0349618, 47.9257484], [-97.0349305, 47.9257759], [-97.0348269, 47.9257139], [-97.0347376, 47.9257925], [-97.0344785, 47.9256445]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000f000000927a4fe5344258c0739cdb847bf64740db4c2abf314258c0f4c473b680f64740ebf0c638354258c0b0afd06284f64740e5a6bc0c354258c0c84dc3a684f6474056174bec354258c00f56ad9685f6474067de605e364258c0dab8b4d084f64740f36cfbc33b4258c0a7ee25e88af647408d4292593d4258c0d8648d7a88f64740a5b50eb33c4258c08580d7c287f6474098e4db16404258c09f1c058882f64740ffe66ad03c4258c084296fec7ef6474082c8224d3c4258c065f61ed37ff6474059219b9a3a4258c0eff906cb7df6474042fc0d24394258c0e8305f5e80f64740927a4fe5344258c0739cdb847bf64740',-97.0347375929,47.9258733714)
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
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.1,1.1,0.90,2.72,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.3,1.1,0.90,2.72,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.7,1.1,0.90,2.72,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.9,1.1,0.90,2.72,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.1,1.1,0.90,2.72,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.3,1.1,0.90,2.72,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.5,1.1,0.90,2.72,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.7,1.1,0.90,2.72,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.9,1.1,0.90,2.72,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.25,1.1,0.90,2.72,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.75,1.1,0.90,2.72,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.25,1.1,0.90,2.72,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.75,1.1,0.90,2.72,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.1,1.1,3.83,5.65,'arch')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.3,1.1,3.83,5.65,'arch')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.5,1.1,3.83,5.65,'arch')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.7,1.1,3.83,5.65,'arch')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.9,1.1,3.83,5.65,'arch')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.1,1.1,3.83,5.65,'arch')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.3,1.1,3.83,5.65,'arch')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.5,1.1,3.83,5.65,'arch')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.7,1.1,3.83,5.65,'arch')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.9,1.1,3.83,5.65,'arch')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.25,1.1,3.83,5.65,'arch')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.75,1.1,3.83,5.65,'arch')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.25,1.1,3.83,5.65,'arch')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.75,1.1,3.83,5.65,'arch')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.1,1.1,6.77,8.59,'arch')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.3,1.1,6.77,8.59,'arch')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.5,1.1,6.77,8.59,'arch')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.7,1.1,6.77,8.59,'arch')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.9,1.1,6.77,8.59,'arch')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.1,1.1,6.77,8.59,'arch')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.3,1.1,6.77,8.59,'arch')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.5,1.1,6.77,8.59,'arch')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.7,1.1,6.77,8.59,'arch')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.9,1.1,6.77,8.59,'arch')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.25,1.1,6.77,8.59,'arch')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.75,1.1,6.77,8.59,'arch')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.25,1.1,6.77,8.59,'arch')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.75,1.1,6.77,8.59,'arch')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.5,1.7,0.12,3.20,'door')
def finish(s):
    s.band(X(0.04),X(0.96),Y(0.04),Y(0.96),0,0.8,mat='trim',off=0.06)
    s.band(X(0.04),X(0.96),Y(0.04),Y(0.96),EAVE-0.5,EAVE+0.05,mat='trim',off=0.10)
    s.box(X(0.38),X(0.62),Y(0.04-0.10),Y(0.04),EAVE*0.62,EAVE*0.68,mat='trim')
    [s.column(X(x),Y(0.04-0.07),0,EAVE*0.62,r=0.22) for x in (0.40,0.47,0.53,0.60)]
    s.steps(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.5,w=3.0,top=0.7,n=3)
def refine(s):
    # Stage-5 fix (2026-12-30, judge-m largest discrepancy): Beaux Arts 3-bay S front with rusticated ground story, tall arched sash, full-height 4-column portico, arched central entry/steps and cornice (accent now glass).

    # Beaux Arts 3-bay front (S): rustication, portico, arched entry, tall sash
    for h in (0.65,1.35,2.05,2.75): s.seg((X(0.05),Y(0.04)-0.24),(X(0.95),Y(0.04)-0.24),h,h+0.28,'trim')
    for t in (0.20,0.50,0.80):
        s.win(((X(0.04),Y(0.04)-0.22),(X(0.96),Y(0.04)-0.22)),t,3.0,4.1,8.6,'arch')
    for f in (0.36,0.44,0.56,0.64): s.column(X(f),Y(0.04)-2.7,0,8.9,r=0.42)
    s.box(X(0.31),X(0.69),Y(0.04)-3.3,Y(0.04),8.9,9.85,mat='trim')
    s.win(((X(0.04),Y(0.04)-0.26),(X(0.96),Y(0.04)-0.26)),0.5,3.2,0.45,4.3,'arch')
    s.steps(((X(0.04),Y(0.04)-0.2),(X(0.96),Y(0.04)-0.2)),0.5,w=6.0,top=0.95,n=5)
    s.band(X(0.04),X(0.96),Y(0.04),Y(0.96),EAVE-0.2,EAVE+0.55,mat='trim',off=0.26)
def build():
    s=make(); massing(s); identity(s); finish(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 10.0m, total 11.6m from Section 7/photo proportions; Overture height 11.628596305847168.',photo_credit='NRHP nomination Section 7/photos or labelled substitute')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
