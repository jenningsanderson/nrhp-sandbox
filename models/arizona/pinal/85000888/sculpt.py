#!/usr/bin/env python3
"""Lehmberg, Dr. H. B., House (85000888), 929 N. Lehmberg, Casa Grande.
Evidence: Inventory form in Photos PDF (Text not digitized), photo looking southwest viewed (palms obscure): single-story irregular adobe Spanish Colonial Revival, red tile intersecting gables, stucco, rectangular casements with wood lintels, square southeast tower with pyramidal roof, open-eaved flat wood porch northeast, Pueblo Revival flat-roof parapet addition + flat garage north, large central Mexican adobe fireplace/stucco chimney.
MATCH: Point-in-footprint score 90.0, area 476.0m2, L-shaped 24.7x24.0m, margin 69.4; footprint includes north addition/garage, modelled as distinct masses inside outline.
Frame: u at -89.2deg from east, v 90deg CCW; modelled walls/openings are explicit
segments inside the Overture footprint (never bbox openings). Anchor = footprint
ring vertex-mean, never NRHP point. No procedural generator; dimensions/features
above are hand-specified for this building."""
import math, sys
from pathlib import Path
REF="85000888"; NAME="Lehmberg, Dr. H. B., House"; GERS="9b5b7f3f-ca2d-42e5-a88b-3a5c7de8c666"
ANG=-89.2; EAVE=3.6; TOTAL=5.6
WALL=[0.94, 0.89, 0.78, 1]; ROOF=[0.62, 0.26, 0.17, 1]; ACCENT=[0.2, 0.16, 0.12, 1]; TEXTURE="stucco"
ANCHOR=(-111.74364015,32.88294728); CENTER=(-2, 2)
FOOTPRINTS=[
 {'gersId': '9b5b7f3f-ca2d-42e5-a88b-3a5c7de8c666', 'version': 1, 'outline': [[-111.7435067, 32.8830628], [-111.7437635, 32.8830598], [-111.7437615, 32.882941], [-111.743654, 32.8829422], [-111.7436522, 32.8828381], [-111.743503, 32.8828398], [-111.7435067, 32.8830628]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, Builder
install_panelization(Builder,[True,1.5])  # panelize walls/openings (painter legibility + bay rhythm)
PTS=footprint_from_wkb("01030000000100000007000000d736209d95ef5bc03728ab3308714040581d39d299ef5bc0c6b4801a0871404088a1d5c999ef5bc016a6ef35047140408962f20698ef5bc010a10040047140404da665ff97ef5bc0d694bfd600714040965e9b8d95ef5bc0b84d02e500714040d736209d95ef5bc03728ab3308714040",-111.74364015,32.88294728)
T,_th=uv_transform(ANG)
F=((12.1,-1.3),(12.1,12.7)); Bk=((-12.6,12.7),(-12.6,-11.4)); Lf=((-12.6,-11.4),(0.5,-11.4)); Rt=((12.1,12.7),(-12.6,12.7)); NF=((-12.6,-11.4),(-12.6,12.7))
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.5,shed_v_step=1.5); s.B.c=T(*CENTER)
    # Stage 1: massing (u=south, v=east; L footprint: north block + southeast wing)
    s.walls(-12.6,0.5,-2.0,12.7,0,3.6)  # east main block
    s.walls(-8.2,0.5,-11.4,-2.0,0,3.6)  # west main block south of north addition
    s.roof_gable(-12.6,0.5,-2.0,12.7,3.6,5.3,axis='u',over=0.25)  # east intersecting gable, ridge N-S
    for i in range(6): s.roof_gable(-8.2,0.5,-11.4+9.4*i/6,-11.4+9.4*(i+1)/6,3.6,4.95,axis='v',over=0.03)  # west cross-gable clipped at east block valley, panelled
    s.walls(0.5,12.1,-1.3,8.5,0,3.4)
    s.roof_gable(0.5,12.1,-1.3,8.5,3.4,4.85,axis='u',over=0.2)
    s.walls(7.6,12.1,8.5,12.7,0,4.6)  # square southeast tower
    s.pyramid(9.85,10.6,2.55,2.4,4.6,6.2)
    s.walls(-12.6,-8.2,-11.4,-2.0,0,3.1)  # north Pueblo addition, flat parapet
    for i in range(6):  # north flat parapet roof + NE porch, panelled strips, abutting main walls
        s.box(-12.6,-8.2,-11.4+9.4*i/6,-11.4+9.4*(i+1)/6,3.1,3.32,mat='wall')
        s.box(-14.7,-12.6,5.5+7.2*i/6,5.5+7.2*(i+1)/6,0,0.35,mat='trim')
        s.box(-14.7,-12.6,5.5+7.2*i/6,5.5+7.2*(i+1)/6,2.95,3.15,mat='roof')
    # Stage 2: openings
    for t in (0.22,0.78):
        s.win(F,t,1.15,1.0,2.6)
    for t in (0.18,0.42,0.66,0.88):
        s.win(Rt,t,1.15,1.0,2.6)
    s.win(F,0.5,1.15,0.15,2.5,'door')
    for t in (0.2,0.45,0.7,0.9):
        s.win(Lf,t,1.1,1.0,2.6); s.win(Bk,t,1.1,1.0,2.6)
    s.win(((7.6,12.7),(12.1,12.7)),0.5,0.9,1.6,3.2)
    s.win(((12.1,8.5),(12.1,12.7)),0.5,0.9,1.6,3.2); s.win(((7.6,8.5),(7.6,12.7)),0.5,0.9,1.6,3.2); s.win(((7.6,8.5),(12.1,8.5)),0.5,0.9,1.6,3.2)  # tower casements, modelled tower walls
    for v in (6.0,9.0,12.2):
        s.column(-14.5,v,0.35,2.95,0.11)
    # Stage 3: refinement
    s.chimney(-5.5,4.5,4.2,6.4,1.15,mat='wall')  # large central stucco fireplace chimney (documented)
    s.band(-12.6,0.5,-11.4,12.7,3.35,3.6,mat='trim',off=0.05)
    for t in (0.22,0.5,0.78):
        s.box(11.95,12.35,-1.3+14.0*t-0.75,-1.3+14.0*t+0.75,2.68,2.86,mat='trim')  # wood lintels, front
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 5.6m from nomination form stories + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
