#!/usr/bin/env python3
"""Funseth, Carlott, Round Barn (86002752), ND 38, Kempton.
Evidence read/viewed 2026-12-30: 1909 Funseth round barn 46ft diameter 2 stories conical wood-shingle roof hay dormers cream paint brown mow band; photo viewed. Overture footprint rectangular, round form rooted in its extents.
Match: score 10.4 dist 29.6m area 170m2 evidence []. Held: held: assumptive 29.6m score10.4, rectangular footprint for round barn
Anchor = footprint ring vertex-mean, never NRHP point. Frame u along longest
footprint edge (0.0 deg), v across; X(f)/Y(f) map 0..1 across footprint extents.
No procedural generator; explicit massing, identity and finish below.
Rounds: stage-1 massing, stage-2 identity/openings, stage-3 materials/
finish candidate; stage-4 judge HELD (judge-n); stage-5 fix in refine() below."""
import math, sys
from pathlib import Path
REF='86002752'; NAME='Funseth, Carlott, Round Barn'; GERS='7a918716-26d1-435c-b52e-5fb417d54d64'
ANG=0.0; EAVE=6.0; TOTAL=11.0
WALL=[0.85, 0.8, 0.68, 1]; ROOF=[0.45, 0.38, 0.32, 1]; ACCENT=[0.45, 0.3, 0.18, 1]; TEXTURE='siding'
ANCHOR=(-97.5992815, 47.7798065)
FOOTPRINTS=[{'gersId': '7a918716-26d1-435c-b52e-5fb417d54d64', 'version': 4, 'outline': [[-97.599387, 47.779758], [-97.599176, 47.779758], [-97.599176, 47.779855], [-97.599387, 47.779855], [-97.599387, 47.779758]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000500000071a94a5b5c6658c0ae65321ccfe3474014234be6586658c0ae65321ccfe3474014234be6586658c0a04fe449d2e3474071a94a5b5c6658c0a04fe449d2e3474071a94a5b5c6658c0ae65321ccfe34740',-97.5992815,47.7798065)
T,_th=uv_transform(ANG)
UV=[(x*math.cos(_th)+y*math.sin(_th),-x*math.sin(_th)+y*math.cos(_th)) for x,y in PTS]
U0=min(q[0] for q in UV); U1=max(q[0] for q in UV)
V0=min(q[1] for q in UV); V1=max(q[1] for q in UV)
WD=U1-U0; DP=V1-V0
def X(f): return U0+f*WD
def Y(f): return V0+f*DP
def make(): return UVSculptor(PTS,T,_th)
def massing(s):
    r=min(WD,DP)*0.46; s.cyl(X(0.5),Y(0.5),r,0,EAVE,mat='wall',seg=24)
    s.cone(X(0.5),Y(0.5),r+0.3,EAVE,TOTAL,mat='roof',seg=24)
def identity(s):
    s.win(((X(0.35),Y(0.06)),(X(0.65),Y(0.06))),0.5,1.8,0.12,3.2,'door')
    s.win(((X(0.35),Y(0.06)),(X(0.65),Y(0.06))),0.2,1.0,3.8,5.4,'rect')
    s.win(((X(0.35),Y(0.06)),(X(0.65),Y(0.06))),0.8,1.0,3.8,5.4,'rect')
def finish(s):
    s.cyl(X(0.5),Y(0.5),min(WD,DP)*0.46+0.07,2.75,3.3,mat='accent',seg=24)
    s.dormer(X(0.5),Y(0.12),'S',EAVE+0.8,w=1.2,h=1.2)
def refine(s):
    # Stage-5 fix (2026-12-30, judge-n largest discrepancy): invented square base platform removed and replaced by a brown mow band and foundation ring on the round wall itself, larger hay dormer, mow door and upper windows, and roof cap (rectangular/assumptive footprint unchanged, still flagged).

    # hay dormer, mow door/windows on the round wall (no square platform)
    s.dormer(X(0.5),Y(0.10),'S',EAVE+1.0,w=2.2,h=2.0,depth=2.2)
    s.win(((X(0.38),Y(0.055)),(X(0.62),Y(0.055))),0.5,2.0,0.12,3.3,'door')
    for t in (0.18,0.82): s.win(((X(0.30),Y(0.055)),(X(0.70),Y(0.055))),t,1.0,3.9,5.3,'rect')
    s.cyl(X(0.5),Y(0.5),min(WD,DP)*0.46+0.10,0,0.7,mat='trim',seg=24)
    s.cone(X(0.5),Y(0.5),0.55,TOTAL-0.15,TOTAL+0.75,mat='accent',seg=10)
def build():
    s=make(); massing(s); identity(s); finish(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.0m total 11.0m from Section 7/photo proportions; Overture height None.',photo_credit='NRHP nomination Section 7/photos or labelled substitute')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
