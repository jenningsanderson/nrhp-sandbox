#!/usr/bin/env python3
"""Weare Town House (85003034), NH 114, Weare.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (text+photos).
1837 Weare Town Hall/meetinghouse: 2-story white clapboard, ~40x60ft, gable front west facing NH114, granite foundation, 1-story 14x40ft flat-roof rear stage addition + 10x10ft boiler room; two-stage 12x12ft square tower from facade/gable, shiplap base with corner pilasters, obelisk finials + stick balustrade, open belfry with pointed-arch openings, taller needle pinnacles; facade two contiguous double doorways with 5-light transoms, 3 tall 20/15 second-story windows, sign board; side elevations tall double-hung windows and side doors. Photo 1 (west+south) viewed.
MATCH: Chosen 48844ccb 246.8m2 score109.4 dist0 point-in-footprint, OSM name 'Weare Town Hall', 20.0x12.5m matching 60x40ft + additions. Confident.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 16.7deg.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="85003034"; NAME="Weare Town House"; GERS="48844ccb-ec32-41f7-a739-678822da7b72"
ANG=16.7; EAVE=6.8; TOTAL=14.6
WALL=[0.93, 0.92, 0.88, 1]; ROOF=[0.25, 0.25, 0.27, 1]; ACCENT=[0.35, 0.33, 0.3, 1]; TEXTURE="clapboard"
ANCHOR=(-71.730232325,43.095946999999995)
FOOTPRINTS=[
 {'gersId': '48844ccb-ec32-41f7-a739-678822da7b72', 'version': 2, 'outline': [[-71.7301372, 43.096027], [-71.7303723, 43.0959751], [-71.7303274, 43.095867], [-71.7300924, 43.0959189], [-71.7301372, 43.096027]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000f4e56091baee51c03944dc9c4a8c4540e099756bbeee51c07bdd7de9488c4540da9722afbdee51c000e2ae5e458c4540b94379d5b9ee51c0be480d12478c4540f4e56091baee51c03944dc9c4a8c4540",-71.730232325,43.095946999999995)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)

    s.walls(-10,5.7,-6.25,6.25,0,6.8)  # main hall, gable front west -u
    s.roof_gable(-10,5.7,-6.25,6.25,6.8,9.9,axis='u',over=0.35)
    s.walls(5.7,10,-6.25,6.25,0,3.6)  # rear stage addition
    s.box(5.6,10.1,-6.35,6.35,3.6,3.85,mat='roof')
    s.walls(-10,-6.35,-1.85,1.85,6.8,10.4)  # tower base stage over gable
    s.walls(-9.75,-6.6,-1.6,1.6,10.4,13.1)  # open belfry stage
    s.box(-10.05,-6.3,-1.95,1.95,13.1,13.45,mat='trim')

    F=((-10,-6.25),(-10,6.25))  # west front
    s.win(F,0.42,1.7,0.35,3.1,'door'); s.win(F,0.58,1.7,0.35,3.1,'door')
    for t in (0.25,0.5,0.75): s.win(F,t,1.05,4.1,6.3)
    for seg in (((-10,-6.25),(5.7,-6.25)),((5.7,6.25),(-10,6.25))):
        for t in (0.14,0.32,0.5,0.68,0.86): s.win(seg,t,1.05,3.9,6.2)
        for t in (0.14,0.86): s.win(seg,t,1.05,0.9,3.0)
        for t in (0.41,0.68): s.win(seg,t,1.15,0.25,2.75,'door')
    # belfry pointed arches, all four faces
    s.win(((-9.75,-1.6),(-9.75,1.6)),0.5,1.5,10.75,12.85,'gothic')
    s.win(((-6.6,1.6),(-6.6,-1.6)),0.5,1.5,10.75,12.85,'gothic')
    s.win(((-9.75,-1.6),(-6.6,-1.6)),0.5,1.5,10.75,12.85,'gothic')
    s.win(((-6.6,1.6),(-9.75,1.6)),0.5,1.5,10.75,12.85,'gothic')

    s.band(-10,5.7,-6.25,6.25,0,0.5,mat='accent',off=0.07)  # granite foundation
    s.band(-10,-6.35,-1.85,1.85,10.05,10.4,mat='trim',off=0.14)
    s.rail(((-10,-1.9),(-10,1.9)),10.4,11.15,n=8); s.rail(((-10,-1.9),(-6.35,-1.9)),10.4,11.15,n=8)
    s.rail(((-6.35,1.9),(-10,1.9)),10.4,11.15,n=8)
    for u,v in ((-9.9,-1.75),(-9.9,1.75),(-6.45,-1.75),(-6.45,1.75)):
        s.box(u-0.16,u+0.16,v-0.16,v+0.16,10.4,11.0,mat='trim'); s.cone(u,v,0.17,11.0,12.0)
        s.box(u-0.14,u+0.14,v-0.14,v+0.14,13.45,13.95,mat='trim'); s.cone(u,v,0.15,13.95,14.6)
    s.box(-10.25,-10.02,-1.5,1.5,3.55,4.05,mat='trim')  # sign board (lettering not modelled)
    s.steps(((-10,-6.25),(-10,6.25)),0.5,w=4.2,top=0.35,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.8m/ridge 9.9m/total 14.6m to belfry pinnacles, from 2-story form, tower stages and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
