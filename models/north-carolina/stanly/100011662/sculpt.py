#!/usr/bin/env python3
"""Gladstone Academy (100011662), 48210 Wesley Chapel Road, Misenheimer.
Evidence: c.1894 Gladstone Academy school (later church), double-hung replacement windows matching originals documented; no architectural description in sources found. NPS PDFs 1965-byte placeholders. One-story front-gable frame form, porch, colors and bay rhythm are INFERENCE from footprint (173.7m2, Overture height 3.87m) and period school type - flagged held.
MATCH: Score 39.3, dist 0.7m, 173.7m2, margin 26.3 over 247.6m2 neighbour north. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 6deg; rects/windows/features hand-specified below. No procedural generator."""
import math, sys
from pathlib import Path
REF="100011662"; NAME='Gladstone Academy'; GERS="1f6d9379-b231-43fb-80d8-bb52c0aa8f88"
ANG=6; EAVE=4.1; TOTAL=7.8
WALL=[0.93, 0.9, 0.82, 1]; ROOF=[0.36, 0.36, 0.38, 1]; ACCENT=[0.55, 0.36, 0.29, 1]; TEXTURE="wood"
ANCHOR=(-80.28821673,35.48208903)
FOOTPRINTS=[
 {'gersId': '1f6d9379-b231-43fb-80d8-bb52c0aa8f88', 'version': 4, 'outline': [[-80.2882361, 35.4820266], [-80.2881406, 35.4820187], [-80.2881241, 35.4821505], [-80.2882808, 35.4821635], [-80.2882899, 35.48209], [-80.2882289, 35.4820849], [-80.2882361, 35.4820266]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000b4c1d375721254c0aa66310cb3bd4140976945e5701254c0bc47ecc9b2bd414020ac10a0701254c002a08a1bb7bd414024045031731254c096e99788b7bd414018117b57731254c044dd0720b5bd4140c5d0a057721254c09db23ff5b4bd4140b4c1d375721254c0aa66310cb3bd4140",-80.28821673,35.48208903)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing (hand-specified rects from footprint plan)
    s.walls(-7,7,-7.5,7.5,0,4.1)
    s.roof_gable(-7,7,-7.5,7.5,4.1,7.3,axis='v',over=0.35)
    # Stage 2: openings / bay rhythm
    s.win(((-7,-7.5),(7,-7.5)),0.5,1.3,0.2,3.0,'door')
    s.win(((-7,-7.5),(7,-7.5)),0.2,1.05,1.2,3.4,'rect')
    s.win(((-7,-7.5),(7,-7.5)),0.8,1.05,1.2,3.4,'rect')
    s.win(((7,-7.5),(7,7.5)),0.2,1.05,1.2,3.4,'rect')
    s.win(((7,-7.5),(7,7.5)),0.42,1.05,1.2,3.4,'rect')
    s.win(((7,-7.5),(7,7.5)),0.64,1.05,1.2,3.4,'rect')
    s.win(((7,-7.5),(7,7.5)),0.86,1.05,1.2,3.4,'rect')
    s.win(((-7,-7.5),(-7,7.5)),0.2,1.05,1.2,3.4,'rect')
    s.win(((-7,-7.5),(-7,7.5)),0.42,1.05,1.2,3.4,'rect')
    s.win(((-7,-7.5),(-7,7.5)),0.64,1.05,1.2,3.4,'rect')
    s.win(((-7,-7.5),(-7,7.5)),0.86,1.05,1.2,3.4,'rect')
    s.win(((-7,7.5),(7,7.5)),0.35,1.0,1.2,3.4,'rect')
    s.win(((-7,7.5),(7,7.5)),0.65,1.0,1.2,3.4,'rect')
    # Stage 3: materials / documented features / refinement
    s.box(-2.4,2.4,-9.3,-7.5,3.3,3.48,mat='roof')  # entry porch, inferred
    [s.column(u,-9.0,0,3.3,0.09) for u in (-2.1,2.1)]
    s.win(((-7,-7.55),(7,-7.55)),0.5,0.9,5.2,6.4,'arch')  # gable window inferred
    s.chimney(4.5,4,5.6,7.8,0.75,mat='accent')  # chimney inferred
    s.steps(((-7,-7.5),(7,-7.5)),0.5,w=2.2,top=0.4,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Heights from documented stories + footprint/Overture height where present; inference flagged in README.",photo_credit="No NPS photo viewed (not digitized); see README evidence")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
