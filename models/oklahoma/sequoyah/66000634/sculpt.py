#!/usr/bin/env python3
"""Sequoyah's Cabin (66000634), OK 101, in Sequoyah's Cabin State Park, Akins.
Evidence read/viewed: 1829 hewn-log cabin on original site, later enclosed by state brick shelter (shelter not the named footprint); minor roof/floor restoration. Photo 1 viewed: actual cabin under shelter, horizontal log walls, door at right of front, small window left; photo 2 is the separate 1855 addition (porch, north end chimney) and is NOT modelled. Gable roof form/orientation inferred from cabin type + footprint; no dimensions in nomination.
MATCH: named footprint 'Sequoyah\'s Cabin' score55.0 (polygon-overlap 1.00 + name-sim 1.00), dist141.4m to park point; 6.9x4.8m/32m2 cabin, larger 256m2 cand1 rejected as shelter/caretaker complex. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0deg from east, v perpendicular. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="66000634"; NAME="Sequoyah's Cabin"; GERS="80f1f9af-0861-4290-98a8-88b571d718b8"
ANG=0; EAVE=2.6; TOTAL=4.3
WALL=[0.42, 0.3, 0.2, 1]; ROOF=[0.4, 0.34, 0.26, 1]; ACCENT=[0.16, 0.14, 0.12, 1]; TEXTURE="wood"
ANCHOR=(-94.65183558,35.51429940)
FOOTPRINTS=[{'gersId': '80f1f9af-0861-4290-98a8-88b571d718b8', 'version': 1, 'outline': [[-94.6518607, 35.5143314], [-94.6518629, 35.5142698], [-94.6518101, 35.5142674], [-94.6518086, 35.514329], [-94.6518607, 35.5143314]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000000d03f115b8a957c028277f9cd5c14140723e2b1fb8a957c00529c297d3c14140f6acb541b7a957c01133a083d3c1414019106b3bb7a957c033315d88d5c141400d03f115b8a957c028277f9cd5c14140",-94.65183558,35.51429940)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-2.4,2.4,-3.4,3.4,0,2.6); s.roof_gable(-2.4,2.4,-3.4,3.4,2.6,4.3,axis='v',over=0.4)  # hewn-log cabin, gable inferred
    S=((2.4,-3.4),(-2.4,-3.4))  # front inferred south
    s.win(S,0.72,0.95,0.15,2.15,'door'); s.win(S,0.28,0.8,1.05,1.95)
    s.win(((2.4,3.4),(2.4,-3.4)),0.5,0.8,1.05,1.95); s.win(((-2.4,-3.4),(-2.4,3.4)),0.5,0.8,1.05,1.95)
    for h in (0.55,1.05,1.55,2.05): s.band(-2.4,2.4,-3.4,3.4,h,h+0.09,mat='accent',off=0.045)  # log courses
    s.chimney(0,3.15,2.8,4.7,0.65,mat='trim')  # stone end chimney inferred, flagged
    s.box(-2.55,2.55,-3.55,3.55,0,0.3,mat='trim')  # foundation sill
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 2.6m/total 4.3m from nomination storeys/dimensions + photo proportion; Overture height not used as truth.",photo_credit="NRHP nomination Photos PDF (see README for substitute/not-digitized cases)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
