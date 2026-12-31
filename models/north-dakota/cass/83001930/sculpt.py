#!/usr/bin/env python3
"""Knerr Block, Floyd Block, McHench Building and Webster and Cole Building (83001930), 13, 15, 17-19, and 21-23 8th St., S., Fargo.
Evidence read/viewed 2026-12-30: Knerr/Floyd/McHench/Webster-Coe: 2-story red pressed-brick commercial blocks, stone trim, storefronts with apartments above, arched central entry, jack-arched windows, high-relief corbelled brick cornice, plain parapet/name block; photo viewed. Knerr principal modelled.
Match: held: 4-building complex, principal F.O. Knerr named footprint only; Floyd/McHench/Webster-Coe flagged not modelled, east-side candidates rejected. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u east, v north; X(f)/Y(f) map 0..1 across footprint extents.
No procedural generator; explicit massing, identity and finish below.
Rounds: stage-1 massing, stage-2 identity/openings, stage-3 materials/
finish candidate; stage-4 judge HELD (judge-l); stage-5 fix in refine() below."""
import math, sys
from pathlib import Path
REF='83001930'; NAME='Knerr Block, Floyd Block, McHench Building and Webster and Cole Building'; GERS='0c364cd6-393d-4bab-85c0-ed41d1f1fed4'
ANG=0; EAVE=8.0; TOTAL=9.2
WALL=[0.56, 0.3, 0.24, 1]; ROOF=[0.36, 0.34, 0.32, 1]; ACCENT=[0.85, 0.8, 0.7, 1]; TEXTURE='brick'
ANCHOR=(-96.79148364,46.874012640000004)
FOOTPRINTS=[{"gersId": '0c364cd6-393d-4bab-85c0-ed41d1f1fed4', "version": 1, "outline": [[-96.7912727, 46.8739741], [-96.7912652, 46.8740377], [-96.7916361, 46.874062], [-96.7916447, 46.8739957], [-96.7915995, 46.8739937], [-96.7912727, 46.8739741]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000006000000ed2d4036a43258c088862062de6f4740a01dcb16a43258c04c7ca477e06f474050f5752aaa3258c093567c43e16f47405023884eaa3258c01d2c5217df6f4740eb01f390a93258c07c348b06df6f4740ed2d4036a43258c088862062de6f4740',-96.79148364,46.874012640000004)
T,_th=uv_transform(ANG)
UV=PTS
U0=min(q[0] for q in UV); U1=max(q[0] for q in UV)
V0=min(q[1] for q in UV); V1=max(q[1] for q in UV)
WD=U1-U0; DP=V1-V0
def X(f): return U0+f*WD
def Y(f): return V0+f*DP
def make(): return UVSculptor(PTS,T,_th)
def massing(s):
    s.walls(X(0.04),X(0.96),Y(0.04),Y(0.96),0,EAVE)
    s.box(X(0.04),X(0.96),Y(0.04),Y(0.96),EAVE,EAVE+0.45,mat='roof')
    
def identity(s):
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.071,1.6,0.7,3.9,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.214,1.6,0.7,3.9,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.357,1.6,0.7,3.9,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.500,1.6,0.7,3.9,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.643,1.6,0.7,3.9,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.786,1.6,0.7,3.9,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.929,1.6,0.7,3.9,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.071,1.1,4.9,7.3,'arch')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.214,1.1,4.9,7.3,'arch')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.357,1.1,4.9,7.3,'arch')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.500,1.1,4.9,7.3,'arch')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.643,1.1,4.9,7.3,'arch')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.786,1.1,4.9,7.3,'arch')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.929,1.1,4.9,7.3,'arch')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.071,1.6,0.7,3.9,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.214,1.6,0.7,3.9,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.357,1.6,0.7,3.9,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.500,1.6,0.7,3.9,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.643,1.6,0.7,3.9,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.786,1.6,0.7,3.9,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.929,1.6,0.7,3.9,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.071,1.1,4.9,7.3,'arch')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.214,1.1,4.9,7.3,'arch')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.357,1.1,4.9,7.3,'arch')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.500,1.1,4.9,7.3,'arch')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.643,1.1,4.9,7.3,'arch')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.786,1.1,4.9,7.3,'arch')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.929,1.1,4.9,7.3,'arch')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.167,1.6,0.7,3.9,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.833,1.6,0.7,3.9,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.167,1.1,4.9,7.3,'arch')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.500,1.1,4.9,7.3,'arch')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.833,1.1,4.9,7.3,'arch')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.167,1.6,0.7,3.9,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.500,1.6,0.7,3.9,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.833,1.6,0.7,3.9,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.167,1.1,4.9,7.3,'arch')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.500,1.1,4.9,7.3,'arch')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.833,1.1,4.9,7.3,'arch')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.5,1.7,0.12,3.4,'door')
def finish(s):
    s.band(X(0.04),X(0.96),Y(0.04),Y(0.96),0,0.9,mat='trim',off=0.06)
    s.band(X(0.04),X(0.96),Y(0.04),Y(0.96),EAVE-0.55,EAVE+0.05,mat='trim',off=0.10)
    s.band(X(0.04),X(0.96),Y(0.04),Y(0.96),7.5,8.25,mat='accent',off=0.12); s.box(X(0.93),X(0.97),Y(0.10),Y(0.90),4.0,4.6,mat='accent')
def refine(s):
    # Stage-5 fix (2026-12-30, judge-l largest discrepancy): stacked corbelled cornice with brackets, four storefront bays with division piers, sign band and parapet name block; the other three complex buildings remain unmodelled (footprint is Knerr only, flagged).
    # corbelled cornice, storefronts, name block, block-division piers/parapet steps (E)
    s.band(X(0.04),X(0.96),Y(0.04),Y(0.96),7.35,7.8,mat='accent',off=0.14)
    s.band(X(0.04),X(0.96),Y(0.04),Y(0.96),7.8,8.35,mat='trim',off=0.18)
    s.brackets(((X(0.97),Y(0.04)),(X(0.97),Y(0.96))),7.3,n=10)
    for i in range(4): s.win(((X(0.97),Y(0.04)),(X(0.97),Y(0.96))),(i+0.5)/4,1.8,0.35,3.9,'rect')
    for i in range(5): s.box(X(0.95),X(0.985),Y(0.04+0.23*i)-0.2,Y(0.04+0.23*i)+0.2,0,7.35,mat='trim')
    s.seg((X(0.98),Y(0.04)),(X(0.98),Y(0.96)),4.05,4.75,'accent')
    s.box(X(0.94),X(0.99),Y(0.38),Y(0.62),8.35,9.2,mat='trim')
def build():
    s=make(); massing(s); identity(s); finish(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 8.0m, total 9.2m from Section 7/photo proportions; Overture height None.',photo_credit='NRHP nomination Section 7/photos or labelled substitute')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
