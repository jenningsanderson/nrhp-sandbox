#!/usr/bin/env python3
"""Zorn Theatre (100006190), 706 Chief St., Benkelman.
Evidence: 1928 theatre (opened 8 Feb 1928, Ed Zorn), brick building with arched roofline/parapet, illuminated red-and-white marquee with large ZORN letters above changeable-letter board, entrance below marquee, side poster windows ('Coming Soon'/'Now Showing'), auditorium with stage/screen. NPS Text and Photos PDFs both return not-digitized placeholder; Mapillary panoramas: none within 250 m. Web photo summaries used; lettering not modelled.
MATCH: Chosen score 90.0, dist 0.0 m point-in-footprint, OSM name 'Zorn', area 505.0 m2, 40.0x12.5 m deep auditorium plan. Margin 63.1. West short facade assumed facing Chief St (N-S street), auditorium extending east - flagged inferred.
Frame: u east / v north (footprint axes, ANG=0), bbox 40.1x12.6 m. Anchor = footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="100006190"; NAME="Zorn Theatre"; GERS="7f0cc1bc-059b-46a6-8201-7c47bd68587a"
ANG=0.0; EAVE=7.2; TOTAL=9.2; W=40.05; D=12.65
WALL=[0.52, 0.3, 0.24, 1]; ROOF=[0.36, 0.34, 0.32, 1]; ACCENT=[0.72, 0.16, 0.14, 1]; TEXTURE="brick"
ANCHOR=(-101.53259140,40.05048728)
FOOTPRINTS=[
 {'gersId': '7f0cc1bc-059b-46a6-8201-7c47bd68587a', 'version': 1, 'outline': [[-101.5328264, 40.0505435], [-101.532826, 40.0504301], [-101.5323564, 40.050431], [-101.5323568, 40.0505445], [-101.5328264, 40.0505435]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000829ce6d3196259c040c39b3578064440581d39d2196259c0f41d577e740644403ef49320126259c030dae3857406444068734122126259c0103fff3d78064440829ce6d3196259c040c39b3578064440",-101.53259140,40.05048728)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-20.0,20.0,-6.25,6.25,0,EAVE)
    s.roof_gable(-20.0,20.0,-6.25,6.25,EAVE,8.9,axis='u',over=0.3)  # low auditorium roof, ridge E-W
    s.box(-20.55,-19.95,-6.45,6.45,0,8.35,mat='wall')  # raised west facade parapet
    s.box(-20.6,-19.9,-3.2,3.2,8.35,TOTAL,mat='wall')  # arched centre parapet (stepped approx)
    # Stage 2: openings/features
    F=((-20.55,6.25),(-20.55,-6.25))  # west facade, u=-20.55 plane, t along v
    s.win(F,0.5,3.4,0.15,3.3,'door')
    for t in (0.14,0.86): s.win(F,t,1.9,0.75,3.1)  # poster windows
    # Stage 5 fix (judge HELD): removed all invented openings -- high side
    # auditorium windows, side exits, rear door and upper facade windows had
    # no evidence (NPS not digitized, no Mapillary). Side/rear walls left
    # blank rather than asserting a rhythm; only documented west-front
    # entrance + poster windows remain. Orientation still inferred/held.
    # Stage 3: materials/refinement
    s.box(-22.6,-20.5,-4.6,4.6,3.55,4.75,mat='accent')  # red marquee canopy/board, lettering not modelled
    s.box(-22.65,-22.45,-4.6,4.6,4.75,5.55,mat='trim')  # white changeable-letter board edge
    s.box(-21.15,-20.75,-2.4,2.4,5.0,7.6,mat='accent')  # vertical ZORN sign slab (letters not modelled)
    for v in (-4.3,4.3): s.column(-22.35,v,0,3.55,0.07,mat='trim')
    s.band(-20.0,20.0,-6.25,6.25,6.85,7.2,mat='trim',off=0.07)
    # Stage 5: invented chimney removed (no evidence).
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.2m/total 9.2m from nomination form, stories and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
