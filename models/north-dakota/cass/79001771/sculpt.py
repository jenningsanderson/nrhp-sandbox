#!/usr/bin/env python3
"""Masonic Block (79001771), 11 S. 8th St., Fargo.
Evidence read/viewed 2026-12-30: 1884 Masonic Block, 3 stories, red brick, six ground bays (five storefront windows + door), tall 2nd/3rd windows with colored-glass transoms, recessed Gothic arch with tin name plate, gabled parapet/finial, 1916 Main Ave wing; photo viewed. Principal 8th St block modelled.
Match: held: reassigned to named Masonic Block footprint at 11 S 8th St; GIS point ~1km S in housing rejected. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u east, v north; X(f)/Y(f) map 0..1 across footprint extents.
No procedural generator; explicit massing, identity and finish below.
Rounds: stage-1 massing, stage-2 identity/openings, stage-3 materials/
finish candidate; stage-4 judge HELD (judge-l); stage-5 fix in refine() below."""
import math, sys
from pathlib import Path
REF='79001771'; NAME='Masonic Block'; GERS='ba523466-ad44-408b-9f43-5460b6bc3e09'
ANG=0; EAVE=11.0; TOTAL=13.6
WALL=[0.55, 0.28, 0.22, 1]; ROOF=[0.34, 0.32, 0.3, 1]; ACCENT=[0.86, 0.82, 0.74, 1]; TEXTURE='brick'
ANCHOR=(-96.79146735,46.87417678333333)
FOOTPRINTS=[{"gersId": 'ba523466-ad44-408b-9f43-5460b6bc3e09', "version": 3, "outline": [[-96.7912676, 46.8740894], [-96.7912532, 46.8742017], [-96.7915056, 46.8742169], [-96.7915471, 46.874219], [-96.7916081, 46.874223], [-96.7916225, 46.8741107], [-96.7912676, 46.8740894]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000070000009a18dc20a43258c0e0635529e26f4740be3676e4a33258c0c6cd5fd7e56f474074a61a07a83258c0258ee156e66f474098ef2ab5a83258c05a457f68e66f4740eb2f05b5a93258c09c340d8ae66f4740c7116bf1a93258c0b6ca02dce26f47409a18dc20a43258c0e0635529e26f4740',-96.79146735,46.87417678333333)
T,_th=uv_transform(ANG)
UV=PTS
U0=min(q[0] for q in UV); U1=max(q[0] for q in UV)
V0=min(q[1] for q in UV); V1=max(q[1] for q in UV)
WD=U1-U0; DP=V1-V0
def X(f): return U0+f*WD
def Y(f): return V0+f*DP
def make(): return UVSculptor(PTS,T,_th)
def massing(s):
    s.walls(X(0.05),X(0.95),Y(0.05),Y(0.95),0,EAVE)
    s.box(X(0.05),X(0.95),Y(0.05),Y(0.95),EAVE,EAVE+0.45,mat='roof')
    s.pyramid(X(0.88),Y(0.5),WD*0.07,DP*0.20,11.0,13.0)
def identity(s):
    s.win(((X(0.05),Y(0.05)),(X(0.95),Y(0.05))),0.083,1.4,0.7,3.8,'rect')
    s.win(((X(0.05),Y(0.05)),(X(0.95),Y(0.05))),0.250,1.4,0.7,3.8,'rect')
    s.win(((X(0.05),Y(0.05)),(X(0.95),Y(0.05))),0.417,1.4,0.7,3.8,'rect')
    s.win(((X(0.05),Y(0.05)),(X(0.95),Y(0.05))),0.583,1.4,0.7,3.8,'rect')
    s.win(((X(0.05),Y(0.05)),(X(0.95),Y(0.05))),0.750,1.4,0.7,3.8,'rect')
    s.win(((X(0.05),Y(0.05)),(X(0.95),Y(0.05))),0.917,1.4,0.7,3.8,'rect')
    s.win(((X(0.05),Y(0.05)),(X(0.95),Y(0.05))),0.083,1.2,4.8,7.4,'arch')
    s.win(((X(0.05),Y(0.05)),(X(0.95),Y(0.05))),0.250,1.2,4.8,7.4,'arch')
    s.win(((X(0.05),Y(0.05)),(X(0.95),Y(0.05))),0.417,1.2,4.8,7.4,'arch')
    s.win(((X(0.05),Y(0.05)),(X(0.95),Y(0.05))),0.583,1.2,4.8,7.4,'arch')
    s.win(((X(0.05),Y(0.05)),(X(0.95),Y(0.05))),0.750,1.2,4.8,7.4,'arch')
    s.win(((X(0.05),Y(0.05)),(X(0.95),Y(0.05))),0.917,1.2,4.8,7.4,'arch')
    s.win(((X(0.05),Y(0.05)),(X(0.95),Y(0.05))),0.083,1.2,8.2,10.6,'arch')
    s.win(((X(0.05),Y(0.05)),(X(0.95),Y(0.05))),0.250,1.2,8.2,10.6,'arch')
    s.win(((X(0.05),Y(0.05)),(X(0.95),Y(0.05))),0.417,1.2,8.2,10.6,'arch')
    s.win(((X(0.05),Y(0.05)),(X(0.95),Y(0.05))),0.583,1.2,8.2,10.6,'arch')
    s.win(((X(0.05),Y(0.05)),(X(0.95),Y(0.05))),0.750,1.2,8.2,10.6,'arch')
    s.win(((X(0.05),Y(0.05)),(X(0.95),Y(0.05))),0.917,1.2,8.2,10.6,'arch')
    s.win(((X(0.95),Y(0.95)),(X(0.05),Y(0.95))),0.083,1.4,0.7,3.8,'rect')
    s.win(((X(0.95),Y(0.95)),(X(0.05),Y(0.95))),0.250,1.4,0.7,3.8,'rect')
    s.win(((X(0.95),Y(0.95)),(X(0.05),Y(0.95))),0.417,1.4,0.7,3.8,'rect')
    s.win(((X(0.95),Y(0.95)),(X(0.05),Y(0.95))),0.583,1.4,0.7,3.8,'rect')
    s.win(((X(0.95),Y(0.95)),(X(0.05),Y(0.95))),0.750,1.4,0.7,3.8,'rect')
    s.win(((X(0.95),Y(0.95)),(X(0.05),Y(0.95))),0.917,1.4,0.7,3.8,'rect')
    s.win(((X(0.95),Y(0.95)),(X(0.05),Y(0.95))),0.083,1.2,4.8,7.4,'arch')
    s.win(((X(0.95),Y(0.95)),(X(0.05),Y(0.95))),0.250,1.2,4.8,7.4,'arch')
    s.win(((X(0.95),Y(0.95)),(X(0.05),Y(0.95))),0.417,1.2,4.8,7.4,'arch')
    s.win(((X(0.95),Y(0.95)),(X(0.05),Y(0.95))),0.583,1.2,4.8,7.4,'arch')
    s.win(((X(0.95),Y(0.95)),(X(0.05),Y(0.95))),0.750,1.2,4.8,7.4,'arch')
    s.win(((X(0.95),Y(0.95)),(X(0.05),Y(0.95))),0.917,1.2,4.8,7.4,'arch')
    s.win(((X(0.95),Y(0.95)),(X(0.05),Y(0.95))),0.083,1.2,8.2,10.6,'arch')
    s.win(((X(0.95),Y(0.95)),(X(0.05),Y(0.95))),0.250,1.2,8.2,10.6,'arch')
    s.win(((X(0.95),Y(0.95)),(X(0.05),Y(0.95))),0.417,1.2,8.2,10.6,'arch')
    s.win(((X(0.95),Y(0.95)),(X(0.05),Y(0.95))),0.583,1.2,8.2,10.6,'arch')
    s.win(((X(0.95),Y(0.95)),(X(0.05),Y(0.95))),0.750,1.2,8.2,10.6,'arch')
    s.win(((X(0.95),Y(0.95)),(X(0.05),Y(0.95))),0.917,1.2,8.2,10.6,'arch')
    s.win(((X(0.95),Y(0.05)),(X(0.95),Y(0.95))),0.083,1.4,0.7,3.8,'rect')
    s.win(((X(0.95),Y(0.05)),(X(0.95),Y(0.95))),0.250,1.4,0.7,3.8,'rect')
    s.win(((X(0.95),Y(0.05)),(X(0.95),Y(0.95))),0.750,1.4,0.7,3.8,'rect')
    s.win(((X(0.95),Y(0.05)),(X(0.95),Y(0.95))),0.917,1.4,0.7,3.8,'rect')
    s.win(((X(0.95),Y(0.05)),(X(0.95),Y(0.95))),0.083,1.2,4.8,7.4,'arch')
    s.win(((X(0.95),Y(0.05)),(X(0.95),Y(0.95))),0.250,1.2,4.8,7.4,'arch')
    s.win(((X(0.95),Y(0.05)),(X(0.95),Y(0.95))),0.417,1.2,4.8,7.4,'arch')
    s.win(((X(0.95),Y(0.05)),(X(0.95),Y(0.95))),0.583,1.2,4.8,7.4,'arch')
    s.win(((X(0.95),Y(0.05)),(X(0.95),Y(0.95))),0.750,1.2,4.8,7.4,'arch')
    s.win(((X(0.95),Y(0.05)),(X(0.95),Y(0.95))),0.917,1.2,4.8,7.4,'arch')
    s.win(((X(0.95),Y(0.05)),(X(0.95),Y(0.95))),0.083,1.2,8.2,10.6,'arch')
    s.win(((X(0.95),Y(0.05)),(X(0.95),Y(0.95))),0.250,1.2,8.2,10.6,'arch')
    s.win(((X(0.95),Y(0.05)),(X(0.95),Y(0.95))),0.417,1.2,8.2,10.6,'arch')
    s.win(((X(0.95),Y(0.05)),(X(0.95),Y(0.95))),0.583,1.2,8.2,10.6,'arch')
    s.win(((X(0.95),Y(0.05)),(X(0.95),Y(0.95))),0.750,1.2,8.2,10.6,'arch')
    s.win(((X(0.95),Y(0.05)),(X(0.95),Y(0.95))),0.917,1.2,8.2,10.6,'arch')
    s.win(((X(0.05),Y(0.95)),(X(0.05),Y(0.05))),0.083,1.4,0.7,3.8,'rect')
    s.win(((X(0.05),Y(0.95)),(X(0.05),Y(0.05))),0.250,1.4,0.7,3.8,'rect')
    s.win(((X(0.05),Y(0.95)),(X(0.05),Y(0.05))),0.417,1.4,0.7,3.8,'rect')
    s.win(((X(0.05),Y(0.95)),(X(0.05),Y(0.05))),0.583,1.4,0.7,3.8,'rect')
    s.win(((X(0.05),Y(0.95)),(X(0.05),Y(0.05))),0.750,1.4,0.7,3.8,'rect')
    s.win(((X(0.05),Y(0.95)),(X(0.05),Y(0.05))),0.917,1.4,0.7,3.8,'rect')
    s.win(((X(0.05),Y(0.95)),(X(0.05),Y(0.05))),0.083,1.2,4.8,7.4,'arch')
    s.win(((X(0.05),Y(0.95)),(X(0.05),Y(0.05))),0.250,1.2,4.8,7.4,'arch')
    s.win(((X(0.05),Y(0.95)),(X(0.05),Y(0.05))),0.417,1.2,4.8,7.4,'arch')
    s.win(((X(0.05),Y(0.95)),(X(0.05),Y(0.05))),0.583,1.2,4.8,7.4,'arch')
    s.win(((X(0.05),Y(0.95)),(X(0.05),Y(0.05))),0.750,1.2,4.8,7.4,'arch')
    s.win(((X(0.05),Y(0.95)),(X(0.05),Y(0.05))),0.917,1.2,4.8,7.4,'arch')
    s.win(((X(0.05),Y(0.95)),(X(0.05),Y(0.05))),0.083,1.2,8.2,10.6,'arch')
    s.win(((X(0.05),Y(0.95)),(X(0.05),Y(0.05))),0.250,1.2,8.2,10.6,'arch')
    s.win(((X(0.05),Y(0.95)),(X(0.05),Y(0.05))),0.417,1.2,8.2,10.6,'arch')
    s.win(((X(0.05),Y(0.95)),(X(0.05),Y(0.05))),0.583,1.2,8.2,10.6,'arch')
    s.win(((X(0.05),Y(0.95)),(X(0.05),Y(0.05))),0.750,1.2,8.2,10.6,'arch')
    s.win(((X(0.05),Y(0.95)),(X(0.05),Y(0.05))),0.917,1.2,8.2,10.6,'arch')
    s.win(((X(0.95),Y(0.05)),(X(0.95),Y(0.95))),0.5,1.7,0.12,3.4,'door')
def finish(s):
    s.band(X(0.05),X(0.95),Y(0.05),Y(0.95),0,0.9,mat='trim',off=0.06)
    s.band(X(0.05),X(0.95),Y(0.05),Y(0.95),EAVE-0.55,EAVE+0.05,mat='trim',off=0.10)
    s.box(X(0.92),X(0.96),Y(0.10),Y(0.90),4.0,4.7,mat='accent'); s.cone(X(0.88),Y(0.5),0.35,13.0,TOTAL,mat='accent',seg=6)
def refine(s):
    # Stage-5 fix (2026-12-30, judge-l largest discrepancy): gabled E parapet with finial, recessed Gothic arch with name plate, and six regular storefront bays with piers.
    # gabled parapet + finial (E), recessed Gothic arch + name plate, six storefront bays
    s.pyramid(X(0.94),Y(0.5),WD*0.05,DP*0.30,11.0,13.1,mat='wall')
    s.cone(X(0.94),Y(0.5),0.32,13.1,TOTAL,mat='accent',seg=6)
    s.win(((X(0.96),Y(0.05)),(X(0.96),Y(0.95))),0.5,2.5,5.0,10.6,'gothic')
    s.box(X(0.95),X(0.985),Y(0.36),Y(0.64),4.35,5.0,mat='accent')
    for i in range(6): s.win(((X(0.96),Y(0.05)),(X(0.96),Y(0.95))),(i+0.5)/6,1.7,0.35,3.9,'rect')
    for i in range(7): s.box(X(0.945),X(0.975),Y(0.05+0.15*i)-0.2,Y(0.05+0.15*i)+0.2,0,4.35,mat='trim')
def build():
    s=make(); massing(s); identity(s); finish(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 11.0m, total 13.6m from Section 7/photo proportions; Overture height 8.006026268005371.',photo_credit='NRHP nomination Section 7/photos or labelled substitute')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
