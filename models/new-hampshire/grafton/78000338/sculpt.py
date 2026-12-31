#!/usr/bin/env python3
"""Whipple House (78000338), 4 Pleasant St., Ashland.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (see README).
1837 1.5-story brick Cape, American bond, cut-granite foundation, 5x4 bays, central 4-panel door recessed behind 3-centered arch with transom/sidelights, 12/8 sash granite lintels wood sills louvered shutters, 2 gable dormers front slope (1916), interior end chimneys each slope, frame rear ell (2-story), frame sheds N+S. Photo: dark brick 5-bay front, paired-window dormers, 4 chimneys, white ell left/rear.
MATCH: REJECTED top 0a1fb360 (0.2m to NRHP point, unnamed 170m2) and 29fc645c: NRHP point is displaced north. Chosen a9c010cf named 'Whipple House' 60.5m, complex outline = brick main (E) + rear ell + S shed; Ashland Historical Society museum at 14 Pleasant St coords match this footprint. identity_held flag in report only for point displacement.
Frame: u at -11deg from east; explicit dimensions in build(); no generator.
Anchor = footprint ring vertex-mean, never NRHP point."""
import math, sys
from pathlib import Path
REF="78000338"; NAME='Whipple House'; GERS="a9c010cf-aa4a-4ea1-b8e4-01f986c5f543"
ANG=-11; EAVE=3.4; TOTAL=7.7
WALL=[0.55, 0.28, 0.22, 1]; ROOF=[0.25, 0.24, 0.24, 1]; ACCENT=[0.16, 0.16, 0.16, 1]; TEXTURE="brick"
ANCHOR=(-71.6322421,43.6943961)
FOOTPRINTS=[
 {'gersId': 'a9c010cf-aa4a-4ea1-b8e4-01f986c5f543', 'version': 1, 'outline': [[-71.632184, 43.6945286], [-71.6322518, 43.6945381], [-71.6323015, 43.6943519], [-71.6323853, 43.6943636], [-71.6324014, 43.6943032], [-71.632251, 43.6942823], [-71.6322326, 43.6943513], [-71.6321203, 43.6943356], [-71.632091, 43.6944454], [-71.6322021, 43.6944609], [-71.632184, 43.6945286]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b0000007c43e1b375e851c07e912b50e6d8454094f540d076e851c0baa9dc9fe6d845408dedb5a077e851c02e35e785e0d84540277e310079e851c034c40ce8e0d8454075bcb84379e851c00bc160edded8454040f7e5cc76e851c088580e3eded84540c31db97f76e851c0b1b7de80e0d84540d0e8b3a874e851c06a392bfddfd845402446cf2d74e851c0c7ed3c96e3d845409afdcbff75e851c0e5ec4218e4d845407c43e1b375e851c07e912b50e6d84540",-71.6322421,43.6943961)
T,_th=uv_transform(ANG)
F=((10.9,-4.7),(10.9,7.7)); Bk=((-3.8,7.7),(-3.8,-4.7))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(1.7,10.9,-4.7,7.7,0.0,3.4)
    s.roof_gable(1.7,10.9,-4.7,7.7,3.4,6.9,axis='v',over=0.35)
    s.walls(-3.8,1.7,-1.0,7.7,0.0,4.6,mat='trim')
    s.roof_gable(-3.8,1.7,-1.0,7.7,4.6,6.4,axis='v',over=0.3)
    s.walls(-10.4,1.5,-12.3,-6.0,0.0,2.8,mat='trim')
    s.roof_gable(-10.4,1.5,-12.3,-6.0,2.8,4.8,axis='u',over=0.3)
    s.band(1.7,10.9,-4.7,7.7,0.0,0.55,mat='accent',off=0.07)
    for t in (0.12,0.31,0.69,0.88):
        s.win(F,t,0.95,0.95,2.65)
        s.box(10.9,11.06,-4.7+12.4*t-0.62,-4.7+12.4*t-0.48,0.9,2.7,mat='accent')
        s.box(10.9,11.06,-4.7+12.4*t+0.48,-4.7+12.4*t+0.62,0.9,2.7,mat='accent')
    s.win(F,0.5,1.25,0.05,2.75,'arch')
    for v in (-3.2,6.2):
        s.win(((1.7,v),(10.9,v)),0.5,0.9,0.95,2.65)
        s.win(((1.7,v),(10.9,v)),0.5,0.8,3.9,5.2)
    for t in (0.25,0.55,0.85): s.win(Bk,t,0.85,1.0,2.6); s.win(Bk,t,0.85,3.2,4.4)
    s.dormer(9.2,-1.2,'E',3.9,w=2.2,h=1.5,depth=1.9)
    s.dormer(9.2,4.4,'E',3.9,w=2.2,h=1.5,depth=1.9)
    for v in (-3.9,6.9):
        s.chimney(3.6,v,5.4,7.7,w=0.75,mat='wall'); s.chimney(8.8,v,5.4,7.7,w=0.75,mat='wall')
    s.band(1.7,10.9,-4.7,7.7,3.1,3.4,mat='trim',off=0.08)
    s.steps(F,0.5,w=1.8,top=0.4,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.4m/total 7.7m from nomination form, photo proportion and Overture height where present.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
