#!/usr/bin/env python3
"""Dibley House (80004282), 331 8th Ave., S, Fargo.
Evidence read/viewed 2026-12-30: 1906 Dibley House: 2.5-story wood Colonial/Classical Revival, white lap siding, concrete-block foundation, steep hipped roof with hipped dormers E/S/W, lower gabled kitchen wing, wrap-around front porch with Greek columns, multi-lite upper sash; photo viewed.
Match: held: reassigned to named Dibley House footprint 79m away; nearer unnamed houses rejected. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u east, v north; X(f)/Y(f) map 0..1 across footprint extents.
No procedural generator; explicit massing, identity and finish below.
Rounds: stage-1 massing, stage-2 identity/openings, stage-3 materials/
finish candidate; stage-4 judge HELD (judge-l); stage-5 fix in refine() below."""
import math, sys
from pathlib import Path
REF='80004282'; NAME='Dibley House'; GERS='e651099b-e26a-4510-aaf8-43c0e8fe06a4'
ANG=0; EAVE=7.0; TOTAL=10.6
WALL=[0.9, 0.89, 0.84, 1]; ROOF=[0.4, 0.38, 0.36, 1]; ACCENT=[0.94, 0.93, 0.88, 1]; TEXTURE='wood'
ANCHOR=(-96.78297792,46.866826679999996)
FOOTPRINTS=[{"gersId": 'e651099b-e26a-4510-aaf8-43c0e8fe06a4', "version": 2, "outline": [[-96.7829395, 46.8667838], [-96.7829395, 46.8667991], [-96.7829224, 46.8667991], [-96.7829224, 46.8668253], [-96.7829395, 46.8668253], [-96.7829395, 46.8668468], [-96.7830223, 46.8668468], [-96.7830223, 46.8668784], [-96.7830659, 46.8668784], [-96.7830659, 46.8667838], [-96.7829395, 46.8667838]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000b000000c8cf46ae1b3258c0efd984c5f26e4740c8cf46ae1b3258c0e359dd45f36e474093d38d661b3258c0e359dd45f36e474093d38d661b3258c0366ca521f46e4740c8cf46ae1b3258c0366ca521f46e4740c8cf46ae1b3258c0355200d6f46e47407aa290091d3258c0355200d6f46e47407aa290091d3258c0edcd14dff56e474038c76fc01d3258c0edcd14dff56e474038c76fc01d3258c0efd984c5f26e4740c8cf46ae1b3258c0efd984c5f26e4740',-96.78297792,46.866826679999996)
T,_th=uv_transform(ANG)
UV=PTS
U0=min(q[0] for q in UV); U1=max(q[0] for q in UV)
V0=min(q[1] for q in UV); V1=max(q[1] for q in UV)
WD=U1-U0; DP=V1-V0
def X(f): return U0+f*WD
def Y(f): return V0+f*DP
def make(): return UVSculptor(PTS,T,_th)
def massing(s):
    s.walls(X(0.08),X(0.92),Y(0.16),Y(0.92),0,EAVE)
    s.roof_hip(X(0.08),X(0.92),Y(0.16),Y(0.92),EAVE,TOTAL,min(WD,DP)*0.28)
    s.box(X(0.02),X(0.98),Y(0.0),Y(0.18),3.55,3.85,mat='roof'); s.box(X(0.82),X(1.0),Y(0.0),Y(0.85),3.55,3.85,mat='roof')
def identity(s):
    s.win(((X(0.08),Y(0.16)),(X(0.92),Y(0.16))),0.167,1.2,0.9,3.4,'rect')
    s.win(((X(0.08),Y(0.16)),(X(0.92),Y(0.16))),0.833,1.2,0.9,3.4,'rect')
    s.win(((X(0.08),Y(0.16)),(X(0.92),Y(0.16))),0.167,1.2,4.2,6.5,'rect')
    s.win(((X(0.08),Y(0.16)),(X(0.92),Y(0.16))),0.500,1.2,4.2,6.5,'rect')
    s.win(((X(0.08),Y(0.16)),(X(0.92),Y(0.16))),0.833,1.2,4.2,6.5,'rect')
    s.win(((X(0.92),Y(0.92)),(X(0.08),Y(0.92))),0.167,1.2,0.9,3.4,'rect')
    s.win(((X(0.92),Y(0.92)),(X(0.08),Y(0.92))),0.500,1.2,0.9,3.4,'rect')
    s.win(((X(0.92),Y(0.92)),(X(0.08),Y(0.92))),0.833,1.2,0.9,3.4,'rect')
    s.win(((X(0.92),Y(0.92)),(X(0.08),Y(0.92))),0.167,1.2,4.2,6.5,'rect')
    s.win(((X(0.92),Y(0.92)),(X(0.08),Y(0.92))),0.500,1.2,4.2,6.5,'rect')
    s.win(((X(0.92),Y(0.92)),(X(0.08),Y(0.92))),0.833,1.2,4.2,6.5,'rect')
    s.win(((X(0.92),Y(0.16)),(X(0.92),Y(0.92))),0.167,1.2,0.9,3.4,'rect')
    s.win(((X(0.92),Y(0.16)),(X(0.92),Y(0.92))),0.500,1.2,0.9,3.4,'rect')
    s.win(((X(0.92),Y(0.16)),(X(0.92),Y(0.92))),0.833,1.2,0.9,3.4,'rect')
    s.win(((X(0.92),Y(0.16)),(X(0.92),Y(0.92))),0.167,1.2,4.2,6.5,'rect')
    s.win(((X(0.92),Y(0.16)),(X(0.92),Y(0.92))),0.500,1.2,4.2,6.5,'rect')
    s.win(((X(0.92),Y(0.16)),(X(0.92),Y(0.92))),0.833,1.2,4.2,6.5,'rect')
    s.win(((X(0.08),Y(0.92)),(X(0.08),Y(0.16))),0.167,1.2,0.9,3.4,'rect')
    s.win(((X(0.08),Y(0.92)),(X(0.08),Y(0.16))),0.500,1.2,0.9,3.4,'rect')
    s.win(((X(0.08),Y(0.92)),(X(0.08),Y(0.16))),0.833,1.2,0.9,3.4,'rect')
    s.win(((X(0.08),Y(0.92)),(X(0.08),Y(0.16))),0.167,1.2,4.2,6.5,'rect')
    s.win(((X(0.08),Y(0.92)),(X(0.08),Y(0.16))),0.500,1.2,4.2,6.5,'rect')
    s.win(((X(0.08),Y(0.92)),(X(0.08),Y(0.16))),0.833,1.2,4.2,6.5,'rect')
    s.win(((X(0.08),Y(0.16)),(X(0.92),Y(0.16))),0.5,1.7,0.12,3.4,'door')
def finish(s):
    s.band(X(0.08),X(0.92),Y(0.16),Y(0.92),0,0.9,mat='trim',off=0.06)
    s.band(X(0.08),X(0.92),Y(0.16),Y(0.92),EAVE-0.55,EAVE+0.05,mat='trim',off=0.10)
    [s.column(X(f),Y(0.03),0,3.55,0.13) for f in (0.08,0.32,0.68,0.92)]; s.dormer(X(0.5),Y(0.16),'S',7.2,w=1.3,h=1.4,depth=1.4); s.chimney(X(0.7),Y(0.6),8.5,10.4,0.7)
def refine(s):
    # Stage-5 fix (2026-12-30, judge-l largest discrepancy): lower gabled rear kitchen wing, wrap-porch E leg with columns/rails, regular multi-lite upper sash, and E/W hipped dormers.
    # lower gabled kitchen wing (rear N), wrap porch E leg + rails, multi-lite sash, E/W dormers
    s.walls(X(0.55),X(0.92),Y(0.88),Y(1.10),0,4.1); s.roof_gable(X(0.55),X(0.92),Y(0.88),Y(1.10),4.1,6.1,axis='u',over=0.25)
    s.box(X(0.82),X(1.02),Y(0.0),Y(0.92),3.55,3.9,mat='roof')
    for f in (0.15,0.45,0.75): s.column(X(0.98),Y(f),0,3.55,0.14)
    s.rail(((X(0.06),Y(0.02)),(X(0.96),Y(0.02))),0.15,1.0,n=13); s.rail(((X(0.99),Y(0.04)),(X(0.99),Y(0.88))),0.15,1.0,n=11)
    for i in range(4): s.win(((X(0.08),Y(0.145)),(X(0.92),Y(0.145))),0.16+0.23*i,1.05,4.3,6.5,'rect')
    s.dormer(X(0.92),Y(0.55),'E',7.2,w=1.25,h=1.35,depth=1.35); s.dormer(X(0.08),Y(0.55),'W',7.2,w=1.25,h=1.35,depth=1.35)
def build():
    s=make(); massing(s); identity(s); finish(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.0m, total 10.6m from Section 7/photo proportions; Overture height 6.592142105102539.',photo_credit='NRHP nomination Section 7/photos or labelled substitute')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
