#!/usr/bin/env python3
"""Kanab Library (600 South 100 E., Kanab).
Evidence: Kanab Library 1930s public works: 1-story rectangular brick Prairie School/Art Deco, entrance north elevation, west elevation to 100 East, symmetrical design, abstract geometric stick-work at corners/above entrance/below roof edge, double fixed-light doors flanked by double-hung windows, rock-faced stone foundation/stairways, deep brown brick, cream plaster panels between windows, flat roof, white stick-work, aluminum porch covers over main/basement stairs. Text Section 7 + Photos pp.1-6 viewed.
MATCH: Nearest candidate 00454624 (8.5 m, score 31.5, 178 m2, 20.7x13.5 m) east of point; rectangular block size/orientation converge, margin over NW candidate. Nearest <=25 m rule.
Frame u at -10 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Unseen elevations follow documented bay rhythm."""
import math, sys
from pathlib import Path
REF='95001067'; NAME='Kanab Library'; GERS='00454624-e447-4e70-86b8-ca992ac1fbde'
ANG=-10; EAVE=5.2; TOTAL=6.0
WALL=[0.48, 0.32, 0.26, 1]; ROOF=[0.46, 0.43, 0.4, 1]; ACCENT=[0.18, 0.21, 0.23, 1]; TEXTURE='brick'
ANCHOR=(-112.52151266666665, 37.04860016666667)
FOOTPRINTS=[
 {'gersId': '00454624-e447-4e70-86b8-ca992ac1fbde', 'version': 2, 'outline': [[-112.521474, 37.048593], [-112.521463, 37.04864], [-112.521633, 37.048665], [-112.521654, 37.048575], [-112.521431, 37.048543], [-112.521421, 37.048585], [-112.521474, 37.048593]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, Builder, install_panelization
# Panelised walls: single-quad walls overpaint openings in painter renders and read as blank.
install_panelization(Builder,[True,1.6])
PTS=footprint_from_wkb('01030000000100000007000000b7ed7bd45f215cc042e8a04b38864240bdc458a65f215cc083a3e4d539864240ebe0606f62215cc0dcba9ba73a864240f77475c762215cc09c33a2b437864240b80721205f215cc091b932a836864240a69c2ff65e215cc0c009850838864240b7ed7bd45f215cc042e8a04b38864240',-112.52151266666665,37.04860016666667)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.8)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)

    s.box(-12.2,8.6,-5.3,5.5,0,0.9,mat='trim')
    s.walls(-11.9,8.3,-5.0,5.2,0.9,5.2)
    s.box(-12.1,8.5,-5.2,5.4,5.2,5.45,mat='roof')
 
    W((-11.9,5.2),(8.3,5.2),[0.18,0.32,0.68,0.82],1.15,1.7,4.1)
    W((-11.9,5.2),(8.3,5.2),[0.5],1.7,0.9,3.6,'door')
    W((-11.9,-5.0),(8.3,-5.0),[0.2,0.4,0.6,0.8],1.15,1.7,4.1)
    W((-11.9,-5.0),(-11.9,5.2),[0.35,0.65],1.1,1.7,4.1)
    W((8.3,-5.0),(8.3,5.2),[0.35,0.65],1.1,1.7,4.1)
    s.roof_shed_v(-3.2,0.2,5.2,7.2,4.15,3.75,over=0.15)
    for u in (-2.9, -0.1): s.column(u,6.95,0.9,3.75,0.11)
    s.steps(((-11.9,5.2),(8.3,5.2)),0.5,w=2.4,top=0.9,n=4)
 
    s.band(-11.9,8.3,-5.0,5.2,4.55,5.2,mat='trim',off=0.09)
    for u in (-11.0,-7.0,-3.0,1.0,5.0,7.6): s.box(u-0.14,u+0.14,5.18,5.36,4.55,5.2,mat='trim')
    for u in (-9.5,-5.0,3.5,7.0): s.box(u-0.8,u+0.8,5.18,5.32,1.55,4.25,mat='trim')
    s.band(-11.9,8.3,-5.0,5.2,0.9,1.35,mat='trim',off=0.08)

    # stage-5: projecting symmetrical north entrance breaks the long box; white stick-work in trim
    s.box(-3.45,-0.15,5.2,5.95,0.9,5.2,mat='wall'); s.box(-3.6,0.0,5.2,6.1,5.2,5.48,mat='roof')
    W((-3.45,5.95),(-0.15,5.95),[0.5],1.7,0.9,3.6,'door')
    for u in (-3.3,-0.3): s.box(u-0.16,u+0.16,5.9,6.08,0.9,5.2,mat='trim')
    for h in (3.85,4.35,4.85): s.box(-3.45,-0.15,5.92,6.1,h,h+0.16,mat='trim')
    for u in (-11.75,-7.4,-3.05,1.3,5.6,8.15):
        s.box(u-0.13,u+0.13,5.18,5.38,1.55,4.55,mat='trim')
        s.box(u-0.13,u+0.13,-5.18,-4.98,1.55,4.55,mat='trim')
    # cream plaster panels between regular windows on south/east/west; more regular sash
    for u in (-9.5,-5.0,-0.5,3.5,7.0): s.box(u-0.8,u+0.8,-5.16,-5.0,1.55,4.25,mat='trim')
    W((-11.9,-5.0),(8.3,-5.0),[0.3,0.5,0.7],1.15,1.7,4.1)
    W((-11.9,-5.0),(-11.9,5.2),[0.5],1.1,1.7,4.1); W((8.3,-5.0),(8.3,5.2),[0.5],1.1,1.7,4.1)
    # raised basement windows, rock-faced stair cheeks, south basement stair + aluminium cover
    W((-11.9,5.2),(8.3,5.2),[0.15,0.35,0.65,0.85],1.0,0.22,0.78)
    W((-11.9,-5.0),(8.3,-5.0),[0.15,0.35,0.65,0.85],1.0,0.22,0.78)
    for u in (-3.3,-0.3): s.box(u-0.28,u+0.28,5.2,7.3,0,0.95,mat='trim')
    s.roof_shed_v(-3.2,0.2,-7.0,-5.0,3.7,4.1,over=0.15,mat='roof')
    for u in (-2.9,-0.1): s.column(u,-6.75,0.9,3.7,0.11)
    s.steps(((-11.9,-5.0),(8.3,-5.0)),0.41,w=2.2,top=0.9,n=4)
    s.band(-11.9,8.3,-5.0,5.2,4.9,5.22,mat='trim',off=0.1)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Parapet eave 5.2/total 6.0 m from photos (1 story + raised basement); Overture height 4.1 m low.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
