#!/usr/bin/env python3
"""Weeks House (75000131), Weeks Ave. off NH 101, Greenland.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (text+photos, cache-rockingham-5).
c.1710 two-story brick house, 5-bay facade, double-bay ends, square-pitch end-gable roof, central hall, two integral end chimneys (west smaller/square, east larger/rectangular), belt courses at 2nd-floor and attic gable levels, subtly asymmetric paired windows, segmental-arch first-floor openings, arched door with five lights above, 6/6 sash, small 4/2 gable windows adjoining chimneys. Photos: dark speckled brick, white shutters/trim, south front, west end.
MATCH: confident reassignment by name: chosen 5bc05593 named 'Weeks Brick House' score44.6 area112.3 gabled house, 126.5m from NRHP point (point/address offset NE on Weeks Ave); REJECTED nearer d828e6a8 47.8m2 outbuilding-size and 08f7a172 177.5m2 unnamed complex near point - neither is the named brick house; exact-name + rectangular 13.2x8.7m plan converges with text. Flag point offset.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 49deg.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="75000131"; NAME="Weeks House"; GERS="5bc05593-ddf4-4758-8e59-81384c80aabe"
ANG=49; EAVE=6.4; TOTAL=9.6
WALL=[0.52, 0.3, 0.24, 1]; ROOF=[0.3, 0.29, 0.28, 1]; ACCENT=[0.9, 0.88, 0.82, 1]; TEXTURE="brick"
ANCHOR=(-70.841386200,43.036962550)
FOOTPRINTS=[
 {'gersId': '5bc05593-ddf4-4758-8e59-81384c80aabe', 'version': 2, 'outline': [[-70.8413737, 43.0370329], [-70.8414794, 43.0369428], [-70.8413987, 43.0368922], [-70.841293, 43.0369823], [-70.8413737, 43.0370329]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000bb4d1311d9b551c022307b7ebd8445407ed069ccdab551c04de9aa8aba84454067d9ee79d9b551c01e3d34e2b8844540a35698bed7b551c0f38304d6bb844540bb4d1311d9b551c022307b7ebd844540",-70.841386200,43.036962550)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-6.6,6.6,-4.3,4.3,0,6.4); s.roof_gable(-6.6,6.6,-4.3,4.3,6.4,9.6,axis='u',over=0.3)
    F=((-6.6,-4.3),(6.6,-4.3)); Bk=((6.6,4.3),(-6.6,4.3)); Lf=((-6.6,4.3),(-6.6,-4.3)); Rt=((6.6,-4.3),(6.6,4.3))
    for t in (0.14,0.30,0.68,0.86):
        s.win(F,t,0.9,1.0,3.0,'arch'); s.win(F,t,0.9,3.9,5.9)
    s.win(F,0.47,1.1,0.5,3.1,'door'); s.win(F,0.47,0.9,3.9,5.9)
    for t in (0.14,0.3,0.47,0.68,0.86): s.win(Bk,t,0.9,1.0,3.0); s.win(Bk,t,0.9,3.9,5.9)
    for seg in (Lf,Rt):
        for t in (0.18,0.82): s.win(seg,t,0.85,1.0,3.0); s.win(seg,t,0.85,3.9,5.9)
        s.win(seg,0.5,0.6,7.2,8.4)
    s.band(-6.6,6.6,-4.3,4.3,3.45,3.7,mat='accent',off=0.07); s.band(-6.6,6.6,-4.3,4.3,6.15,6.4,mat='trim',off=0.08)
    s.chimney(-6.3,0,8.2,11.0,w=1.1,mat='wall'); s.chimney(6.3,0,8.2,11.2,w=1.35,mat='wall')
    s.steps(F,0.47,w=1.6,top=0.5,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.4m/total 9.6m from nomination form/storeys + photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
