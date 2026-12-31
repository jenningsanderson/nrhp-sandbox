#!/usr/bin/env python3
"""Hotel Vendome (83003495), 230 S. Cortez, Prescott.
Evidence: 1917 Colonial Revival 2-story brick hotel 36x123ft incl 2-story hipped veranda across east front, balustrades/box columns, triple-wythe red brick, stepped parapet, built-up roof, symmetrical coupled windows/central entries front+rear, 1/1 sash, corbelled brick cornice, applied Hotel Vendome sign over entry. Front photo viewed.
MATCH: point-in bce1a42d 147m2 rejected; named d5552316 score54.8, 37.9x11.5m matches 123x36ft. identity confident by name+dims; point-in small footprint rejected. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at -0.9deg from east, explicit modelled-wall ranges in build(); openings on those walls.
No procedural generator; dimensions/features hand-specified from nomination+photos."""
import math, sys
from pathlib import Path
REF="83003495"; NAME="Hotel Vendome"; GERS="d5552316-3b8b-48d0-8a51-1d25b886251d"
ANG=-0.9; EAVE=7.2; TOTAL=8.0
WALL=[0.45, 0.22, 0.18, 1]; ROOF=[0.3, 0.26, 0.24, 1]; ACCENT=[0.92, 0.9, 0.84, 1]; TEXTURE="brick"
ANCHOR=(-112.46913464,34.53880432)
FOOTPRINTS=[{'gersId': 'd5552316-3b8b-48d0-8a51-1d25b886251d', 'version': 2, 'outline': [[-112.4689687, 34.5388438], [-112.4693817, 34.5388489], [-112.4693836, 34.5387451], [-112.4689705, 34.53874], [-112.4689687, 34.5388438]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000040564b95031e5cc0815369d5f8444140d1b58a590a1e5cc0277e3100f9444140d7d182610a1e5cc0acb07499f54441407b12d89c031e5cc00586ac6ef544414040564b95031e5cc0815369d5f8444140",-112.46913464,34.53880432)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W_(seg,t,w,h0,h1,kind="rect"): s.win(seg,t,w,h0,h1,kind)
    # Stage 1: footprint lock + massing
    s.walls(-22.7,11.0,-6.9,4.6,0,EAVE); s.box(-22.7,11.0,-6.9,4.6,EAVE,7.55,mat='roof')
    s.box(11.0,15.2,-6.9,4.6,0,0.35,mat='trim'); s.box(11.0,15.2,-6.9,4.6,3.35,3.6,mat='trim')
    s.roof_hip(11.0,15.2,-6.9,4.6,6.9,8.0,inset=1.6,over=0.3)
    for v in (-6.4,-3.5,-0.9,1.8,4.1):
     s.column(14.9,v,0.35,3.35,0.14); s.column(14.9,v,3.6,6.9,0.14)
    # Stage 2: openings/features
    E=((11.0,-6.9),(11.0,4.6)); N=((-22.7,4.6),(11.0,4.6)); S=((11.0,-6.9),(-22.7,-6.9)); Wd=((-22.7,4.6),(-22.7,-6.9))
    W_(E,0.5,1.7,0.35,3.0,'door'); W_(E,0.5,1.5,3.6,6.2,'door')
    for t in (0.2,0.35,0.65,0.8): W_(E,t,0.95,0.9,2.9); W_(E,t,0.95,4.1,6.2)
    for t in (0.08,0.20,0.32,0.44,0.56,0.68,0.80,0.92):
     W_(N,t,0.95,0.9,2.9); W_(N,t,0.95,4.1,6.2); W_(S,t,0.95,0.9,2.9); W_(S,t,0.95,4.1,6.2)
    W_(Wd,0.5,1.4,0.35,2.9,'door')
    for t in (0.22,0.78): W_(Wd,t,0.95,0.9,2.9); W_(Wd,t,0.95,4.1,6.2)
    # Stage 3: materials/refinement
    s.rail(((15.15,-6.9),(15.15,4.6)),3.6,4.55,n=14); s.rail(((11.0,4.55),(15.15,4.55)),3.6,4.55,n=5); s.rail(((15.15,-6.85),(11.0,-6.85)),3.6,4.55,n=5)
    s.rail(((15.15,-6.9),(15.15,4.6)),0.35,1.25,n=14)
    s.band(-22.7,11.0,-6.9,4.6,6.75,7.2,mat='accent',off=0.1)
    s.box(15.05,15.3,-3.6,1.3,2.75,3.3,mat='accent'); s.steps(E,0.5,w=2.4,top=0.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.2m/total 8.0m from nomination storeys/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
