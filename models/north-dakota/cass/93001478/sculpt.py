#!/usr/bin/env python3
"""Pence Automobile Company Warehouse (93001478), 301 N. P Ave., Fargo.
Evidence read/viewed 2026-12-30: 1920 Pence Automobile warehouse: 3-story brick Classical Revival with terra-cotta trim, approx 75x140ft, regular bays of paired 6/6 windows, continuous stone sills/lintels, strong cornice/parapet, storefront/loading openings; photo viewed.
Match: certain: point-in footprint, score 90. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u east, v north; X(f)/Y(f) map 0..1 across footprint extents.
No procedural generator; explicit massing, identity and finish below.
Rounds: stage-1 massing, stage-2 identity/openings, stage-3 materials/
finish candidate; stage-4 judge HELD (judge-l); stage-5 fix in refine() below."""
import math, sys
from pathlib import Path
REF='93001478'; NAME='Pence Automobile Company Warehouse'; GERS='f5179960-def9-409c-a2ea-8b5f4f165409'
ANG=0; EAVE=12.0; TOTAL=13.2
WALL=[0.62, 0.44, 0.36, 1]; ROOF=[0.4, 0.38, 0.36, 1]; ACCENT=[0.88, 0.84, 0.76, 1]; TEXTURE='brick'
ANCHOR=(-96.782776975,46.876187575)
FOOTPRINTS=[{"gersId": 'f5179960-def9-409c-a2ea-8b5f4f165409', "version": 3, "outline": [[-96.7829269, 46.8760382], [-96.7826584, 46.8760382], [-96.7826585, 46.876248], [-96.7825612, 46.876248], [-96.7825613, 46.8764148], [-96.782952, 46.8764148], [-96.7829519, 46.8760572], [-96.7829456, 46.8760414], [-96.7829269, 46.8760382]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000900000028aa6d791b3258c0fb850d052270474024fc4113173258c0fb850d0522704740ee5bad13173258c0bb97fbe4287047409647927b153258c0bb97fbe42870474060a7fd7b153258c07ddd335c2e7047409e95b4e21b3258c07ddd335c2e704740d43549e21b3258c071b66fa42270474004a3dcc71b3258c09578e51f2270474028aa6d791b3258c0fb850d0522704740',-96.782776975,46.876187575)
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
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.083,1.9,0.7,4.0,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.250,1.9,0.7,4.0,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.750,1.9,0.7,4.0,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.917,1.9,0.7,4.0,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.083,1.6,5.0,8.0,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.250,1.6,5.0,8.0,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.417,1.6,5.0,8.0,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.583,1.6,5.0,8.0,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.750,1.6,5.0,8.0,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.917,1.6,5.0,8.0,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.083,1.6,9.0,11.4,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.250,1.6,9.0,11.4,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.417,1.6,9.0,11.4,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.583,1.6,9.0,11.4,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.750,1.6,9.0,11.4,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.917,1.6,9.0,11.4,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.083,1.9,0.7,4.0,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.250,1.9,0.7,4.0,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.417,1.9,0.7,4.0,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.583,1.9,0.7,4.0,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.750,1.9,0.7,4.0,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.917,1.9,0.7,4.0,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.083,1.6,5.0,8.0,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.250,1.6,5.0,8.0,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.417,1.6,5.0,8.0,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.583,1.6,5.0,8.0,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.750,1.6,5.0,8.0,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.917,1.6,5.0,8.0,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.083,1.6,9.0,11.4,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.250,1.6,9.0,11.4,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.417,1.6,9.0,11.4,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.583,1.6,9.0,11.4,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.750,1.6,9.0,11.4,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.917,1.6,9.0,11.4,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.062,1.9,0.7,4.0,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.188,1.9,0.7,4.0,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.312,1.9,0.7,4.0,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.438,1.9,0.7,4.0,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.562,1.9,0.7,4.0,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.688,1.9,0.7,4.0,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.812,1.9,0.7,4.0,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.938,1.9,0.7,4.0,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.062,1.6,5.0,8.0,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.188,1.6,5.0,8.0,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.312,1.6,5.0,8.0,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.438,1.6,5.0,8.0,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.562,1.6,5.0,8.0,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.688,1.6,5.0,8.0,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.812,1.6,5.0,8.0,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.938,1.6,5.0,8.0,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.062,1.6,9.0,11.4,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.188,1.6,9.0,11.4,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.312,1.6,9.0,11.4,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.438,1.6,9.0,11.4,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.562,1.6,9.0,11.4,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.688,1.6,9.0,11.4,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.812,1.6,9.0,11.4,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.938,1.6,9.0,11.4,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.062,1.9,0.7,4.0,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.188,1.9,0.7,4.0,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.312,1.9,0.7,4.0,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.438,1.9,0.7,4.0,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.562,1.9,0.7,4.0,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.688,1.9,0.7,4.0,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.812,1.9,0.7,4.0,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.938,1.9,0.7,4.0,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.062,1.6,5.0,8.0,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.188,1.6,5.0,8.0,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.312,1.6,5.0,8.0,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.438,1.6,5.0,8.0,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.562,1.6,5.0,8.0,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.688,1.6,5.0,8.0,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.812,1.6,5.0,8.0,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.938,1.6,5.0,8.0,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.062,1.6,9.0,11.4,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.188,1.6,9.0,11.4,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.312,1.6,9.0,11.4,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.438,1.6,9.0,11.4,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.562,1.6,9.0,11.4,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.688,1.6,9.0,11.4,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.812,1.6,9.0,11.4,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.938,1.6,9.0,11.4,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.5,1.7,0.12,3.4,'door')
def finish(s):
    s.band(X(0.04),X(0.96),Y(0.04),Y(0.96),0,0.9,mat='trim',off=0.06)
    s.band(X(0.04),X(0.96),Y(0.04),Y(0.96),EAVE-0.55,EAVE+0.05,mat='trim',off=0.10)
    s.band(X(0.04),X(0.96),Y(0.04),Y(0.96),11.4,12.25,mat='trim',off=0.14)
def refine(s):
    # Stage-5 fix (2026-12-30, judge-l largest discrepancy): stacked cornice/parapet with brackets, terra-cotta floor bands and S piers, and large storefront/loading openings with sign band.
    # strong cornice/parapet stack, terra-cotta floor bands + piers, storefront/loading openings
    s.band(X(0.04),X(0.96),Y(0.04),Y(0.96),11.15,11.65,mat='accent',off=0.14)
    s.band(X(0.04),X(0.96),Y(0.04),Y(0.96),11.65,12.55,mat='trim',off=0.20)
    s.brackets(((X(0.04),Y(0.025)),(X(0.96),Y(0.025))),11.1,n=14)
    for h in (4.1,8.1): s.seg((X(0.04),Y(0.028)),(X(0.96),Y(0.028)),h,h+0.42,'accent')
    for i in range(7): s.box(X(0.06+0.147*i)-0.26,X(0.06+0.147*i)+0.26,Y(0.02),Y(0.05),0,11.15,mat='trim')
    for t in (0.18,0.5,0.82): s.win(((X(0.04),Y(0.025)),(X(0.96),Y(0.025))),t,2.7,0.3,3.7,'rect')
    s.seg((X(0.04),Y(0.02)),(X(0.96),Y(0.02)),3.85,4.45,'accent')
def build():
    s=make(); massing(s); identity(s); finish(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 12.0m, total 13.2m from Section 7/photo proportions; Overture height 2.6359963417053223.',photo_credit='NRHP nomination Section 7/photos or labelled substitute')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
