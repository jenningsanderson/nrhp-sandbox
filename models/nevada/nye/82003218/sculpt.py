#!/usr/bin/env python3
"""Board and Batten Cottage (Prospect St., Tonopah).
Evidence: Single-story frame T-plan five-room cottage, intersecting hipped roof, moderate boxed overhangs, moulded cornices, board-and-batten main body, shiplap rear extension, symmetrical east main facade about single entry with two windows each side (boarded 1980), full-width open porch removed, second porch at T intersection removed (rear photo 1980 viewed).
MATCH: Nearest 7.1 m assumptive, 227 m2 - large for cottage, may include rear extension/lot merge; flagged.
Frame u at -36.9 deg from east (footprint long edge), v 90 deg CCW; anchor =
footprint ring vertex-mean, never the NRHP point. Explicit dimensions
U -8.27..9.83 m, V -8.02..7.13 m from the Overture footprint extents in that
frame; unseen elevations follow the documented bay rhythm. No procedural
generator; form/features hand-specified from nomination text/photos."""
import math, sys
from pathlib import Path
REF="82003218"; NAME='Board and Batten Cottage'; GERS="bd4a9f5b-d29c-4b98-b039-33ca494032f3"
ANG=-36.9; EAVE=3.5; TOTAL=5.9
U0,U1,V0,V1=-8.27,9.83,-8.02,7.13
WALL=[0.66, 0.58, 0.46, 1]; ROOF=[0.36, 0.31, 0.27, 1]; ACCENT=[0.44, 0.38, 0.32, 1]; TEXTURE="board"
ANCHOR=(-117.23047985, 38.0646874)
FOOTPRINTS=[
 {'gersId': 'bd4a9f5b-d29c-4b98-b039-33ca494032f3', 'version': 1, 'outline': [[-117.2304466, 38.0646622], [-117.2303925, 38.0647185], [-117.2304808, 38.0647711], [-117.2305219, 38.0647283], [-117.2305475, 38.0647435], [-117.2306143, 38.0646739], [-117.2304445, 38.0645728], [-117.2303907, 38.0646289], [-117.2304466, 38.0646622]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000090000005c9e18a3bf4e5dc0ca24d9d946084340982f2fc0be4e5dc01c7920b248084340c7968a32c04e5dc0ec1c5e6b4a084340c160eddec04e5dc016d05504490843402c2b4d4ac14e5dc07590d783490843405b1f7b62c24e5dc0d0b3fe3b47084340c2c2499abf4e5dc0071be8eb430843405d73a2b8be4e5dc030f081c2450843405c9e18a3bf4e5dc0ca24d9d946084340",-117.23047985,38.0646874)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # stage 1: footprint lock + massing
    s.box(-6.2,6.2,-4.2,1.8,0,0.45,mat='accent')  # stage-5: cottage inside merged trace
    # stage 2: openings / identity features
    W(((-6.2,1.8),(6.2,1.8)),[0.25,0.75],1.0,1.1,2.7); W(((6.2,-4.2),(6.2,1.8)),[0.5],1.0,1.1,2.7); W(((-6.2,1.8),(-6.2,-4.2)),[0.5],1.0,1.1,2.7)
    # stage 3: materials / refinement
    pass  # stage-5 band below

    # stage 5 fix: T-plan read inside merged trace - main board-and-batten body,
    # shiplap rear stem, intersecting hips, symmetrical main facade
    s.walls(-6.2,6.2,-4.2,1.8,0.45,3.5); s.roof_hip(-6.2,6.2,-4.2,1.8,3.5,5.9,2.6,over=0.45)
    s.walls(-2.6,2.6,1.8,7.0,0,3.2,mat='accent'); s.roof_hip(-2.6,2.6,1.8,7.0,3.2,5.0,1.9,over=0.4)
    for _i in range(14):
        _u=-5.85+_i*0.9; s.box(_u-0.05,_u+0.05,-4.32,-4.2,0.45,3.5,mat='trim')
    for _t in [0.14,0.32,0.68,0.86]: s.win(((-6.2,-4.2),(6.2,-4.2)),_t,1.05,1.1,2.7,mat='roof')
    s.win(((-6.2,-4.2),(6.2,-4.2)),0.5,1.15,0.05,2.65,'door'); s.steps(((-6.2,-4.2),(6.2,-4.2)),0.5,w=1.8,top=0.4,n=2)
    for _h in [1.1,1.9,2.7]: s.band(-2.6,2.6,1.8,7.0,_h,_h+0.09,mat='trim',off=0.05)
    s.win(((-2.6,7.0),(2.6,7.0)),0.5,1.0,1.0,2.5,mat='roof')
    s.band(-6.2,6.2,-4.2,1.8,3.22,3.5,mat='trim',off=0.14)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'One story; hip ridge inferred.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
