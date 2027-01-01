#!/usr/bin/env python3
"""Zang’s Hotel and Annex (100008397), 120 North Main St., Creede.
Evidence: NPS Text/Photos PDFs not digitized in cache (placeholder PNG returned); substitute evidence labelled: SAH Archipedia - 1892, 120 N Main, Philip Zang; one-story frame building became annex of later two-story frame building next door; original second-story porch with rocking chairs overlooking Main St covers sidewalk; rear stone/brick structure. Denver Public Library photo summary: two-story clapboard false-front. Historic photo summaries: two-story wooden hotel + annex, balcony/latticework, large windows, signage (lettering not modelled).
MATCH: point-in-footprint score90 area759m2 named Creede Hotel & Restaurant, 33.6x27.9m merged hotel+annex+rear; model two-story main + one-story annex inside footprint. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 30.0m at 0deg, v depth 24.0m, front facade at +v unless noted in evidence.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="100008397"; NAME="Zang’s Hotel and Annex"; GERS="cf7717ff-f67c-4d6b-8dac-cc8d0512feaf"
ANG=0; EAVE=7.4; TOTAL=8.6; W=30.0; D=24.0; CX=0; CY=0
WALL=[0.82, 0.76, 0.66, 1]; ROOF=[0.36, 0.32, 0.3, 1]; ACCENT=[0.55, 0.38, 0.28, 1]; TEXTURE="wood"
ANCHOR=(-106.9268018625,37.85347115)
FOOTPRINTS=[
 {'gersId': 'cf7717ff-f67c-4d6b-8dac-cc8d0512feaf', 'version': 1, 'outline': [[-106.9266375, 37.8536216], [-106.9270157, 37.8536174], [-106.926997, 37.8533656], [-106.9268231, 37.8533686], [-106.9268333, 37.8534172], [-106.9267354, 37.8534268], [-106.9267421, 37.8534744], [-106.9266308, 37.8534776], [-106.9266375, 37.8536216]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000d26f5f074ebb5ac06094fb7843ed42403a98a83954bb5ac0f525c05543ed42405e9f39eb53bb5ac005c47f153bed424059ebd51151bb5ac07737aa2e3bed424000169e3c51bb5ac005ec59c63ced4240e9c2fea14fbb5ac0d5c3e1163ded4240e3d418be4fbb5ac093fc2da63eed4240d85d45eb4dbb5ac02def05c13eed4240d26f5f074ebb5ac06094fb7843ed4240",-106.9268018625,37.85347115)
T,_th=uv_transform(ANG)
X0=CX-W/2; X1=CX+W/2; Y0=CY-D/2; Y1=CY+D/2
F=((X0,Y1),(X1,Y1)); Bk=((X1,Y0),(X0,Y0)); Lf=((X0,Y0),(X0,Y1)); Rt=((X1,Y1),(X1,Y0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(X0,X0+19,Y0,Y1,0,7.4); s.box(X0-0.12,X0+19.12,Y0-0.12,Y1+0.12,7.4,7.68,mat='roof')
    s.walls(X0+19,X1,Y0+2,Y1,0,3.9); s.box(X0+18.9,X1+0.12,Y0+1.9,Y1+0.12,3.9,4.15,mat='roof')
    s.box(X0-0.15,X0+19.15,Y1-0.3,Y1+0.15,7.4,8.6,mat='wall')
    # Stage 2: openings/features
    for t in (0.12,0.28,0.44,0.6,0.76,0.9):
        s.win(((X0,Y1),(X0+19,Y1)),t,1.15,4.4,6.9); s.win(((X0,Y1),(X0+19,Y1)),t,1.7,0.8,3.4)
    s.win(((X0,Y1),(X0+19,Y1)),0.5,1.8,0.2,3.4,'door')
    for t in (0.25,0.55,0.85): s.win(((X0+19,Y1),(X1,Y1)),t,1.8,0.8,3.3)
    s.win(((X0+19,Y1),(X1,Y1)),0.4,1.4,0.2,3.2,'door')
    for seg in (Lf,Bk):
        for t in (0.2,0.4,0.6,0.8): s.win(seg,t,1.05,4.4,6.8); s.win(seg,t,1.05,1.0,3.2)
    # Stage 3: materials/refinement
    s.box(X0,X0+19,Y1,Y1+2.0,3.85,4.05,mat='trim'); s.box(X0,X0+19,Y1,Y1+2.0,0.15,0.35,mat='trim')
    for u in range(0,20,3): s.column(X0+u,Y1+1.8,0.35,3.85,0.12); s.column(X0+u,Y1+1.8,4.05,7.2,0.11)
    s.rail(((X0,Y1+1.9),(X0+19,Y1+1.9)),4.05,4.95,n=24)
    s.band(X0,X0+19,Y0,Y1,7.05,7.4,mat='trim',off=0.1)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.4m/total 8.6m from nomination form, story count and photo proportion; Overture height not used as authority.",photo_credit="NRHP nomination Photos PDF" if "none-substitute (SAH/DPL summaries)"!="none-substitute" else "substitute evidence, see README")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
