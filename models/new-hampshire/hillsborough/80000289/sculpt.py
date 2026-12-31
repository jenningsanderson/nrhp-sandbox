#!/usr/bin/env python3
"""Abbot House (80000289), 1 Abbott Sq., Nashua.
Evidence read/viewed: NPS nomination Section 7 text + Photos PDF (cache-hillsborough-3). Two-story hipped-roof Federal house, brick east/west ends with integrated chimneys, clapboard elsewhere, five-bay facade, central portico four fluted Roman Doric columns + balustrade, matching roof balustrade, fanlight/sidelights, 6/6 sash with blinds and wide crowns; two-story clapboard L Greek Revival rear/north addition doubling mass, two ridge chimneys, east two-story porch four Doric columns. Photos front/side.
MATCH: confident: score90 dist0 area242 point-in-footprint. GERS bf514ada-4aa4-4d38-836d-305212848e71 v2 score90.0 dist0.0m area241.9m2, Overture 2026-12-16.0. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u at 7.0deg from east, dimensions explicit in build(). No procedural generator.
Heights eave 7.0m total 9.8m from nomination form/photo proportion.
"""
import math, sys
from pathlib import Path
REF="80000289"; NAME='Abbot House'; GERS="bf514ada-4aa4-4d38-836d-305212848e71"
ANG=7.0; EAVE=7.0; TOTAL=9.8
WALL=[0.93, 0.91, 0.86, 1]; ROOF=[0.3, 0.3, 0.32, 1]; ACCENT=[0.16, 0.2, 0.18, 1]; TEXTURE="clapboard"
ANCHOR=(-71.46830241, 42.76605961)
FOOTPRINTS=[{'gersId': 'bf514ada-4aa4-4d38-836d-305212848e71', 'version': 2, 'outline': [[-71.468313, 42.7659511], [-71.4681712, 42.7659826], [-71.4682196, 42.7661001], [-71.4682601, 42.7660911], [-71.4682962, 42.7661787], [-71.4683626, 42.7661639], [-71.4683298, 42.7660843], [-71.4683894, 42.7660711], [-71.4683534, 42.7659839], [-71.4683288, 42.7659893], [-71.468313, 42.7659511]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b000000aad216d7f8dd51c0e96a86af0a624540763b5684f6dd51c00c27c4b70b6245402856574ff7dd51c02e7b6d910f62454063e135f9f7dd51c0da20ee450f624540d4f59f90f8dd51c026b2c52412624540da6a20a7f9dd51c01bf09ea81162454081af8d1df9dd51c0523de30c0f624540c2b28817fadd51c09374289e0e6245401bfe8980f9dd51c09be1abc20b62454098f15b19f9dd51c0004bf8ef0b624540aad216d7f8dd51c0e96a86af0a624540",-71.46830241,42.76605961)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-5,9.6,-11,3,0,7.0); s.roof_hip(-5,9.6,-11,3,7.0,9.8,4.5,over=0.4)
    s.walls(-3.5,3.9,3,13,0,6.5); s.roof_hip(-3.5,3.9,3,13,6.5,8.6,2.8,over=0.35)
    s.walls(-6.9,-3.5,0,3,0,5.5); s.roof_shed_v(-6.9,-3.5,0,3,5.5,6.2,over=0.25)

    F=((-5,-11),(9.6,-11))
    for u in (-3.2,0.2,4.6,7.8):
        s.win(F,(u+5)/14.6,0.95,1.1,3.4); s.win(F,(u+5)/14.6,0.95,4.2,6.4)
    s.win(F,(2.3+5)/14.6,1.25,0.4,3.6,'arch'); s.win(F,(2.3+5)/14.6,0.95,4.2,6.4)
    for v in (-8,-4,0):
        s.win(((-5,-11),(-5,3)),(v+11)/14,0.9,1.1,3.3); s.win(((-5,-11),(-5,3)),(v+11)/14,0.9,4.2,6.3)
        s.win(((9.6,3),(9.6,-11)),(3-v)/14,0.9,1.1,3.3); s.win(((9.6,3),(9.6,-11)),(3-v)/14,0.9,4.2,6.3)
    for v in (5.5,8.5,11.5):
        s.win(((3.9,3),(3.9,13)),(v-3)/10,0.9,1.0,3.1); s.win(((3.9,3),(3.9,13)),(v-3)/10,0.9,3.9,5.9)
        s.win(((-3.5,13),(-3.5,3)),(13-v)/10,0.9,1.0,3.1); s.win(((-3.5,13),(-3.5,3)),(13-v)/10,0.9,3.9,5.9)

    for u in (0.2,1.6,3.0,4.4): s.column(u,-12.6,0.4,4.1,0.17)
    s.box(-0.2,4.8,-13.0,-11.0,4.1,4.45,mat='trim'); s.rail(((-0.2,-12.9),(4.8,-12.9)),4.45,5.25,n=13)
    s.rail(((-2.5,-8.5),(7,-8.5)),8.35,9.05,n=19); s.rail(((7,-8.5),(7,0.5)),8.35,9.05,n=15)
    s.chimney(-4.6,-4,7.0,10.2,0.9,mat='accent'); s.chimney(9.2,-4,7.0,10.2,0.9,mat='accent')
    s.chimney(0.2,6.5,6.5,9.2,0.8,mat='accent'); s.chimney(0.2,11,6.5,9.2,0.8,mat='accent')
    s.band(-5,9.6,-11,3,6.55,7.0,mat='trim',off=0.1)
    for v in (4.5,7.5,10.5,12.5): s.column(5.6,v,0,6.2,0.15)
    s.box(3.9,5.9,3.8,13,3.15,3.4,mat='trim'); s.box(3.9,5.9,3.8,13,6.2,6.5,mat='trim')
    s.steps(F,(2.3+5)/14.6,w=2.2,top=0.4,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.0m/total 9.8m from nomination form + photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
