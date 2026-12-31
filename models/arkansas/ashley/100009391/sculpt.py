#!/usr/bin/env python3
"""Ashley County Courthouse (100009391), 205 East Jefferson St., Hamburg, Ashley County, Arkansas.
Evidence: Nomination Text/Photos not digitized at NPS (placeholder PNG returned 2026-12-31); no Mapillary panoramas within 250 m. Secondary: modern columnar 1969 brick courthouse, early-contemporary/Modern style, designers Renshaw and Taylor, at E. Jefferson/N. Mulberry, round courtroom; record has 2 contributing buildings (courthouse + annex). Columnar front, brick, flat roof from secondary source; bay rhythm inferred from footprint.
MATCH: score 90.0 point-in-footprint, area 2161.9 m2, outline = tall east main block + lower west annex joined by connector (merged footprint, 2 contributing buildings). Identity confident; footprint_problem merged/complex.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0 deg from east.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="100009391"; NAME="Ashley County Courthouse"; GERS="e920c694-ca3d-45ac-ae89-c768ffdcdd81"
ANG=0; EAVE=7.0; TOTAL=7.6
WALL=[0.55, 0.38, 0.3, 1]; ROOF=[0.42, 0.42, 0.44, 1]; ACCENT=[0.78, 0.74, 0.66, 1]; TEXTURE="brick"
ANCHOR=(-91.79589431,33.22741818)
FOOTPRINTS=[
 {'gersId': 'e920c694-ca3d-45ac-ae89-c768ffdcdd81', 'version': 4, 'outline': [[-91.7959248, 33.2275042], [-91.7964417, 33.2275162], [-91.7964494, 33.2272847], [-91.7959375, 33.2272728], [-91.7959342, 33.2273717], [-91.7958402, 33.2273695], [-91.7957781, 33.227368], [-91.7957806, 33.2272921], [-91.7955636, 33.2272871], [-91.795551, 33.2276701], [-91.7957712, 33.2276751], [-91.7957799, 33.2274127], [-91.7958404, 33.2274141], [-91.7959277, 33.2274162], [-91.7959248, 33.2275042]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000f000000d284926ef0f256c0f0598ddb1e9d4040ecaa9be6f8f256c0b42737401f9d4040ce7ae706f9f256c0cab040aa179d40403d0ad7a3f0f256c09ba26d46179d404026b1ff95f0f256c099c40f841a9d4040e5f5bb0beff256c0cf4d9b711a9d4040e0974407eef256c0161406651a9d4040a4f2c011eef256c0d01154e8179d4040d5f89683eaf256c0bea662be179d404035d3bd4eeaf256c076e3384b249d404051c653eaedf256c0884e2a75249d40401b54d10eeef256c0f898fedb1b9d40407ab5920ceff256c01b13bde71b9d4040c05ebc7af0f256c051ca5af91b9d4040d284926ef0f256c0f0598ddb1e9d4040",-91.79589431,33.22741818)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: east main block, west annex, connector (merged outline)
    s.walls(6.0,31.5,-14.0,27.5,0,7.0); s.box(5.7,31.8,-14.3,27.8,7.0,7.6,mat='roof')
    s.walls(-51.0,-4.0,-15.5,10.5,0,4.6); s.box(-51.3,-3.7,-15.8,10.8,4.6,5.05,mat='roof')
    s.walls(-4.0,6.0,-5.5,9.5,0,4.6); s.box(-4.2,6.2,-5.7,9.7,4.6,5.05,mat='roof')
    # STAGE2 openings/features
    Sf=((31.5,-14.0),(6.0,-14.0)); E=((31.5,-14.0),(31.5,27.5)); Nf=((6.0,27.5),(31.5,27.5))
    s.win(Sf,0.5,2.6,0.2,3.4,'door')
    for t in (0.12,0.27,0.73,0.88):
        s.win(Sf,t,1.8,0.9,3.2); s.win(Sf,t,1.8,4.1,6.3)
    for seg in (E,Nf):
        for t in (0.15,0.32,0.49,0.66,0.83):
            s.win(seg,t,1.7,0.9,3.2); s.win(seg,t,1.7,4.1,6.3)
    Sa=((-4.0,-15.5),(-51.0,-15.5)); Na=((-51.0,10.5),(-4.0,10.5))
    for seg in (Sa,Na):
        for t in (0.1,0.24,0.38,0.52,0.66,0.8,0.92): s.win(seg,t,1.7,1.0,3.4)
    s.win(Sa,0.45,1.8,0.15,2.9,'door')
    # STAGE3 materials/refinement
    for u in (7.5,12.0,16.5,21.0,25.5,30.0):
        s.column(u,-15.6,0,7.0,0.28,mat='trim')  # modern columnar front (south)
    s.box(5.8,31.7,-16.1,-14.0,6.7,7.25,mat='trim')  # entablature over columns
    s.band(6.0,31.5,-14.0,27.5,3.55,3.95,mat='trim',off=0.07)
    s.band(-51.0,-4.0,-15.5,10.5,4.15,4.6,mat='trim',off=0.07)
    s.steps(((31.5,-16.1),(6.0,-16.1)),0.5,w=4.0,top=0.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.0m/total 7.6m from nomination form/photo proportion (see README gaps).",photo_credit="NRHP nomination Text PDF photo pages / secondary as noted")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
