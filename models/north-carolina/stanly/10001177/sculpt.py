#!/usr/bin/env python3
"""Denning, Thomas Marcellus, House (10001177), 415 N Second St, Albermarle.
Evidence: 1924-25 two-story double-pile Spanish Colonial Revival brick dwelling by Louis H. Asbury: bracketed tiled pent cornices, full-facade porch with parapet roof, side/sun porch with porte cochere, brick garage not modelled; terra-cotta roof material. NPS PDFs not digitized; NC HPO nomination extract read, no photo viewed; front (west to N Second St) inferred.
MATCH: Nearest 19.9m, score 20.1, 240.5m2; next candidate is Hall House neighbour south (211m2) rejected. Address sequence 343/407/415 N Second supports this footprint. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0deg; rects/windows/features hand-specified below. No procedural generator."""
import math, sys
from pathlib import Path
REF="10001177"; NAME='Denning, Thomas Marcellus, House'; GERS="bc3f2975-9b41-4007-b20c-bfb1997caf52"
ANG=0; EAVE=6.8; TOTAL=9.0
WALL=[0.62, 0.4, 0.32, 1]; ROOF=[0.68, 0.36, 0.24, 1]; ACCENT=[0.92, 0.89, 0.82, 1]; TEXTURE="brick"
ANCHOR=(-80.19805735,35.35609385)
FOOTPRINTS=[
 {'gersId': 'bc3f2975-9b41-4007-b20c-bfb1997caf52', 'version': 4, 'outline': [[-80.1980888, 35.3560397], [-80.1979414, 35.3560371], [-80.1979379, 35.3561639], [-80.1981429, 35.3561676], [-80.1981453, 35.3560779], [-80.1980878, 35.3560769], [-80.1980888, 35.3560397]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000070000000c6da57cad0c54c0f0c979b592ad414091e16712ab0c54c0d354aa9f92ad4140e4c8b903ab0c54c0064257c796ad4140d0db8e5fae0c54c089f260e696ad4140cad69f69ae0c54c008aaebf593ad414024af7378ad0c54c0372e88ed93ad41400c6da57cad0c54c0f0c979b592ad4140",-80.19805735,35.35609385)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing (hand-specified rects from footprint plan)
    s.walls(-8,10.6,-6.3,8,0,6.8)
    s.box(-8,10.6,-6.3,8,6.8,7.6,mat='roof')  # flat/parapet roof
    # Stage 2: openings / bay rhythm
    s.win(((-8,-6.3),(-8,8)),0.2,1.05,1.0,3.1,'rect')
    s.win(((-8,-6.3),(-8,8)),0.5,1.05,1.0,3.1,'rect')
    s.win(((-8,-6.3),(-8,8)),0.8,1.05,1.0,3.1,'rect')
    s.win(((-8,-6.3),(-8,8)),0.2,1.05,4.2,6.3,'rect')
    s.win(((-8,-6.3),(-8,8)),0.5,1.05,4.2,6.3,'rect')
    s.win(((-8,-6.3),(-8,8)),0.8,1.05,4.2,6.3,'rect')
    s.win(((-8,-6.3),(-8,8)),0.5,1.4,0.25,3.1,'door')
    s.win(((-8,-6.3),(10.6,-6.3)),0.25,1.0,1.0,3.1,'rect')
    s.win(((-8,-6.3),(10.6,-6.3)),0.55,1.0,1.0,3.1,'rect')
    s.win(((-8,-6.3),(10.6,-6.3)),0.85,1.0,1.0,3.1,'rect')
    s.win(((-8,8),(10.6,8)),0.25,1.0,4.2,6.3,'rect')
    s.win(((-8,8),(10.6,8)),0.55,1.0,4.2,6.3,'rect')
    s.win(((-8,8),(10.6,8)),0.85,1.0,4.2,6.3,'rect')
    s.win(((10.6,-6.3),(10.6,8)),0.3,1.0,4.2,6.3,'rect')
    s.win(((10.6,-6.3),(10.6,8)),0.7,1.0,4.2,6.3,'rect')
    # Stage 3: materials / documented features / refinement
    s.box(-10.6,-8,-6.3,8,3.35,3.55,mat='roof')  # full-facade porch, parapet roof
    [s.column(-10.3,v,0,3.35,0.14) for v in (-5.5,-2.8,0,2.8,5.5)]
    s.band(-8,10.6,-6.3,8,6.45,7.05,mat='roof',off=0.16)  # bracketed tiled pent cornice
    s.brackets(((-8,-6.3),(-8,8)),6.45,n=10)
    s.box(2,10.6,8,11.2,2.9,3.1,mat='roof')  # side sun porch / porte cochere roof (north, inferred side)
    [s.column(u,10.9,0,2.9,0.11) for u in (2.4,6.3,10.2)]
    s.chimney(6,2,7.4,9.0,0.85,mat='accent')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Heights from documented stories + footprint/Overture height where present; inference flagged in README.",photo_credit="No NPS photo viewed (not digitized); see README evidence")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
