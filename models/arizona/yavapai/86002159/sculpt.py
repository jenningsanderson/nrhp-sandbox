#!/usr/bin/env python3
"""Superintendent's Residence (86002159), 315 S. Willard, Cottonwood.
Evidence: 1914 1.5-story brick Craftsman Bungalow, 35x45 ft, hipped-gable roof with dormer, rolled-asphalt sheathing, exposed rafters, 1/1 double-hung windows, wood entry door at side with lights, three enclosed verandah porches, concrete-over-brick foundation. Text form + Photos p.1 viewed (house screened by trees).
MATCH: score 90 point-in-footprint; L footprint 295m2 includes east garage/rear extension, so house modelled as west L sub-blocks inside outline, not bbox. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0deg from east; openings placed on modelled sub-block walls, never bbox.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="86002159"; NAME="Superintendent's Residence"; GERS="b61790f8-d4f8-49b8-afa9-01bd33a260c2"
ANG=0; EAVE=3.6; TOTAL=5.8
WALL=[0.55, 0.3, 0.22, 1]; ROOF=[0.3, 0.27, 0.25, 1]; ACCENT=[0.16, 0.2, 0.22, 1]; TEXTURE="brick"  # dark glazing/door; cream is trim
ANCHOR=(-112.0265889625,34.7338440625)
FOOTPRINTS=[{'gersId': 'b61790f8-d4f8-49b8-afa9-01bd33a260c2', 'version': 3, 'outline': [[-112.0265735, 34.7339038], [-112.0266938, 34.7339061], [-112.0266957, 34.7338394], [-112.0266554, 34.7338386], [-112.0266575, 34.733766], [-112.0264322, 34.7337616], [-112.0264292, 34.7338671], [-112.0265744, 34.7338699], [-112.0265735, 34.7339038]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000090000002d5c5661b3015cc07fb4498ff05d41406280e959b5015cc0deea94a2f05d4140689ce161b5015cc015c20f73ee5d4140c1d0d9b8b4015cc06ec5596cee5d41405caca8c1b4015cc05875560bec5d4140eda3ae10b1015cc0c3876de6eb5d4140346a1904b1015cc0200e6d5bef5d41404bba1c65b3015cc06802ea72ef5d41402d5c5661b3015cc07fb4498ff05d4140",-112.0265889625,34.7338440625)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage-5 fix: compact L core inside documented 35x45ft (10.7x13.7m)
    # envelope u -9.5..1.2, v -6.9..6.8, pulled in from garage-merged sprawl
    # (was v to -8.7); SW notch follows footprint. Three ENCLOSED verandah
    # porches (N/E/S) inside that envelope: brick sill, glazed walls with
    # cream mullions, solid roof -- not open columns/rail.
    s.walls(-9.5,-0.2,-0.4,5.0,0,EAVE); s.roof_hip(-9.5,-0.2,-0.4,5.0,EAVE,TOTAL,2.4,over=0.5)
    s.walls(-6.2,-0.2,-5.1,-0.4,0,EAVE); s.roof_hip(-6.2,-0.2,-5.1,-0.4,EAVE,TOTAL-0.3,2.2,over=0.5)
    def enclosed(u0,u1,v0,v1,sides):
        s.walls(u0,u1,v0,v1,0,0.65,mat='wall',sides=sides)          # brick sill
        s.walls(u0,u1,v0,v1,0.65,2.55,mat='accent',sides=sides)     # glazing
        s.walls(u0,u1,v0,v1,2.55,2.75,mat='trim',sides=sides)       # top rail
        s.box(u0-0.12,u1+0.12,v0-0.12,v1+0.12,2.75,2.98,mat='roof')
    enclosed(-8.8,-1.3,5.0,6.8,"NEW")     # north enclosed verandah
    enclosed(-0.2,1.2,-3.0,4.5,"NES")     # east enclosed verandah (side entry)
    enclosed(-6.2,-0.6,-6.9,-5.1,"SEW")   # south enclosed verandah
    # cream mullions on glazed outer walls
    for u in (-8.8,-6.9,-5.05,-3.2,-1.3): s.box(u-0.06,u+0.06,6.74,6.86,0.65,2.55,mat='trim')
    for v in (-3.0,-1.1,0.8,2.7,4.5): s.box(1.14,1.26,v-0.06,v+0.06,0.65,2.55,mat='trim')
    for u in (-6.2,-4.8,-3.4,-2.0,-0.6): s.box(u-0.06,u+0.06,-6.96,-6.84,0.65,2.55,mat='trim')
    # side entry door with lights through east verandah; steps to it
    s.win(((1.2,-3.0),(1.2,4.5)),0.5,1.05,0.1,2.45,'door')
    s.steps(((1.2,-3.0),(1.2,4.5)),0.5,w=1.6,top=0.3,n=2)
    # 1/1 windows on exposed core walls only (not behind porch glazing)
    W=((-9.5,5.0),(-9.5,-0.4)); SW=((-6.2,-0.4),(-6.2,-5.1))
    for t in (0.3,0.7): s.win(W,t,0.95,1.0,2.6); s.win(SW,t,0.95,1.0,2.6)
    s.win(((-9.5,-0.4),(-6.2,-0.4)),0.5,0.95,1.0,2.6)
    s.dormer(-0.2,2.3,'E',3.9,w=1.3,h=1.25,depth=1.5)
    s.brackets(((-9.5,5.0),(-0.2,5.0)),3.55,n=10)   # exposed rafter tails
    s.brackets(((-0.2,-5.1),(-0.2,5.0)),3.55,n=10)
    s.band(-9.5,-0.2,-0.4,5.0,0,0.45,mat='trim',off=0.08)  # concrete-over-brick foundation
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 5.8m from nomination stories/dimensions + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
