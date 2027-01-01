#!/usr/bin/env python3
"""Dade County Courthouse (80001009), Courthouse Sq., Trenton, Georgia.
Evidence: 1926 Dade County Courthouse, Trenton (Georgia Courthouses thematic nomination): Carpenter Style, brick/concrete facade, cross plan, two stories over basement, stepped gables at each end, paired rectangular windows encircling the structure with one brick-and-stone lintel per pair (striped effect, white stone end voussoirs/keystone emphasized), projecting square pillars emphasizing the ends, interior chimneys, knee-high rock wall around square (not modelled). Photos PDF not digitized; Mapillary panorama search 400 m returned none, so text-only evidence.
MATCH: Chosen score 90.0 point-in-footprint, dist 0.0 m, area 409.4 m2, margin 75.4 over Dade County Public Library candidate (explicitly rejected by name/distance); 24.7x17.2 m rotated rectangle fits cross-plan courthouse. Identity confidence high, form confidence lower (no photos).
Anchor = footprint ring vertex-mean (-85.50930428, 34.87222925), never the NRHP point.
Frame: u at 63.4 deg from east, v 90 deg CCW from u; explicit dimensions
from nomination/photos. No procedural generator; hand-sculpted for this building."""
import math, sys
from pathlib import Path
REF="80001009"; NAME='Dade County Courthouse'; GERS="2371964f-5cea-4e1d-bd68-93ac56a5200f"
ANG=63.4; EAVE=7.6; TOTAL=11.2
WALL=[0.5, 0.27, 0.21, 1]; ROOF=[0.3, 0.26, 0.24, 1]; ACCENT=[0.82, 0.78, 0.7, 1]; TEXTURE="brick"
ANCHOR=(-85.50930428,34.87222925)
FOOTPRINTS=[
 {'gersId': '2371964f-5cea-4e1d-bd68-93ac56a5200f', 'version': 1, 'outline': [[-85.5091635, 34.8722968], [-85.5093289, 34.8723615], [-85.509445, 34.8721617], [-85.5092797, 34.872097], [-85.5091635, 34.8722968]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000048348122966055c0e633ea6ba76f4140171a3ed8986055c00e65a88aa96f4140168733bf9a6055c071299dfea26f41401101e209986055c048f8dedfa06f414048348122966055c0e633ea6ba76f4140",-85.50930428,34.87222925)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-12.4,12.4,-8.6,8.6,0,7.6)
    s.roof_gable(-12.4,12.4,-8.6,8.6,7.6,11.2,axis='u',over=0.35)
    # Stage 5 fix: shallower, lower cross-plan centre projection (judge: large
    # triangular prism overwhelmed the block; text-only, keep form clean/readable)
    s.walls(-4.2,4.2,-9.4,9.4,0,7.6)  # cross-plan centre projection
    s.roof_gable(-4.2,4.2,-9.4,9.4,7.6,9.6,axis='v',over=0.25)
    s.box(-12.4,12.4,-8.6,8.6,0,1.1,mat='trim')  # raised basement
    # Stage 2: openings/features
    F=((12.4,-8.6),(-12.4,-8.6)); Bk=((-12.4,8.6),(12.4,8.6))
    Lf=((-12.4,-8.6),(-12.4,8.6)); Rt=((12.4,8.6),(12.4,-8.6))
    # paired windows encircling, one lintel per pair (band in stage 3)
    for seg in (F,Bk):
        for c in (0.14,0.30,0.70,0.86):
            for d in (-0.028,0.028):
                s.win(seg,c+d,0.95,2.0,4.0); s.win(seg,c+d,0.95,4.9,6.9)
    for seg in (Lf,Rt):
        for c in (0.32,0.68):
            for d in (-0.045,0.045):
                s.win(seg,c+d,0.95,2.0,4.0); s.win(seg,c+d,0.95,4.9,6.9)
    s.win(((4.2,-9.4),(-4.2,-9.4)),0.5,1.9,0.9,3.6,'door')
    s.win(((-4.2,9.4),(4.2,9.4)),0.5,1.4,0.9,3.3,'door')
    # Stage 3: materials/refinement
    # stepped gables at each end + projecting square end pillars
    # clean three-step gable profile inset from the gable triangle, plus cap
    for su in (-1,1):
        for hw,hh in ((6.8,8.6),(4.6,9.6),(2.4,10.6),(1.0,11.2)):
            s.box(su*12.4-0.25,su*12.4+0.25,-hw,hw,7.6,hh,mat='wall')
        for sv in (-1,1): s.box(su*12.4-0.45,su*12.4+0.45,sv*8.6-0.45,sv*8.6+0.45,0,7.9,mat='wall')
    s.band(-12.4,12.4,-8.6,8.6,4.05,4.35,mat='trim',off=0.08)  # striped lintel bands
    s.band(-12.4,12.4,-8.6,8.6,6.95,7.25,mat='trim',off=0.08)
    s.chimney(-6,0,9.6,12.0,0.9); s.chimney(6,0,9.6,12.0,0.9)
    s.steps(((4.2,-9.4),(-4.2,-9.4)),0.5,w=3.0,top=0.9,n=4)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.6 m / total 11.2 m from two stories over basement + stepped-gable proportion; no Overture height.',photo_credit="NRHP nomination Text/Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
