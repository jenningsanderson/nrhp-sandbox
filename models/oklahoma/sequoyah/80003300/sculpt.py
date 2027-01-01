#!/usr/bin/env python3
"""Citizen's State Bank (80003300), Seminole and Main Sts., Marble City.
Evidence read/viewed: c.1902 two-story rectangular stone bank, 25ft east front x 60ft south side, random ashlar limestone east/south, red-brick shared north wall, coursed rubble rear, limestone water table, corbelled stone cornices between floors and at top, diagonal SE main entrance porch supported by single Doric limestone column carrying second-story corner, east front double window below/two single above, south side five windows up/four down + rear door, flat roof. Photos 1-2 viewed (SE front, rear/SW).
MATCH: score39.0 dist1.0m margin22.5; footprint 28.9x12.1m/350m2 vs bank 18.3x7.6m/139m2 = merged with adjacent building north of shared wall; bank modelled dominant SE portion, north strip subordinated plain brick, footprintProblem merged. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0deg from east, v perpendicular. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="80003300"; NAME="Citizen's State Bank"; GERS="92194aa1-414f-48dc-8008-3408c1300a56"
ANG=0; EAVE=7.0; TOTAL=7.7
WALL=[0.74, 0.68, 0.56, 1]; ROOF=[0.4, 0.38, 0.36, 1]; ACCENT=[0.2, 0.22, 0.25, 1]; TEXTURE="ashlar"
ANCHOR=(-94.83218240,35.58041545)
FOOTPRINTS=[{'gersId': '92194aa1-414f-48dc-8008-3408c1300a56', 'version': 1, 'outline': [[-94.8320215, 35.5804674], [-94.8323403, 35.5804731], [-94.8323433, 35.5803635], [-94.8320245, 35.5803578], [-94.8320215, 35.5804674]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000068041bd73fb557c074b279c14cca414024e93f1045b557c0975a4af14cca4140dd22d51c45b557c06325e65949ca4140213eb0e33fb557c0407d152a49ca414068041bd73fb557c074b279c14cca4140",-94.83218240,35.58041545)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-3.8,14.5,-6.0,1.6,0,7.0); s.box(-4.0,14.7,-6.2,1.8,7.0,7.7,mat='roof')  # bank proper 18.3x7.6m, flat roof/parapet
    # stage5: merged north strip removed - model bank proper only (25x60ft)
    E=((14.5,-6.0),(14.5,1.6))  # east front 25ft
    s.win(E,0.62,1.9,1.15,3.1); s.win(E,0.35,1.05,4.3,6.3); s.win(E,0.72,1.05,4.3,6.3)
    S=((14.5,-6.0),(-3.8,-6.0))  # south side 60ft
    for t in (0.16,0.34,0.52,0.7,0.88): s.win(S,t,1.05,4.3,6.3)
    for t in (0.22,0.44,0.66,0.86): s.win(S,t,1.05,1.15,3.1)
    s.win(S,0.07,1.15,0.25,2.7,'door')  # rear/side entrance west end approx
    s.win(E,0.14,1.7,0.25,2.9,'door')  # diagonal SE entry approximated on east face
    s.column(14.35,-5.85,0,3.55,0.3,mat='trim')  # single Doric column at SE corner
    s.box(12.6,14.65,-6.15,-3.9,3.45,3.75,mat='trim')  # entrance porch roof = floor band
    s.band(-3.8,14.5,-6.0,1.6,3.5,3.85,mat='trim',off=0.09); s.band(-3.8,14.5,-6.0,1.6,6.65,7.05,mat='trim',off=0.09)  # corbelled stone cornices
    s.box(-3.95,14.65,-6.15,1.75,0,0.55,mat='trim')  # water table/foundation
    s.steps(E,0.14,w=2.2,top=0.35,n=2)
    # Stage 5 fix (judge largest discrepancy)
    s.band(-3.8,14.5,-6.0,1.6,3.42,3.92,mat='trim',off=0.16); s.band(-3.8,14.5,-6.0,1.6,6.55,7.1,mat='trim',off=0.16)
    s.win(((14.5,-4.6),(12.7,-6.0)),0.5,1.65,0.2,2.95,'door'); s.column(14.15,-5.65,0,3.6,0.38,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.0m/total 7.7m from nomination storeys/dimensions + photo proportion; Overture height not used as truth.",photo_credit="NRHP nomination Photos PDF (see README for substitute/not-digitized cases)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
