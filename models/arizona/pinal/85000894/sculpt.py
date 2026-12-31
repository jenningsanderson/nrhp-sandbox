#!/usr/bin/env python3
"""Shonessy House (85000894), 115 W. Main Ave., Casa Grande.
Evidence: Inventory form in Photos PDF (Text not digitized), photo viewed with two-story store behind: single-story rectangular adobe house, stuccoed, corrugated-metal gable roof, shed-roof rear (south in form) addition integral with single door + two small double-hung windows, veranda full length of main facade with corrugated-metal shed roof on slender posts attaching below eave, center single-leaf door flanked by rectangular double-hung windows.
MATCH: DUPLICATE GERS with 85000893: same point-in-footprint score 90.0 footprint 268.8m2 contains both (merged). House segment modelled u -11.8..-5.2 around its NRHP point, store segment in its own script. identity_held merged/shared.
Frame: u at 56.0deg from east, v 90deg CCW; modelled walls/openings are explicit
segments inside the Overture footprint (never bbox openings). Anchor = footprint
ring vertex-mean, never NRHP point. No procedural generator; dimensions/features
above are hand-specified for this building."""
import math, sys
from pathlib import Path
REF="85000894"; NAME="Shonessy House"; GERS="707085e6-8c48-427f-98b8-461fe7196247"
ANG=56.0; EAVE=3.4; TOTAL=5.0
WALL=[0.94, 0.88, 0.76, 1]; ROOF=[0.6, 0.62, 0.64, 1]; ACCENT=[0.2, 0.18, 0.14, 1]; TEXTURE="stucco"
ANCHOR=(-111.7560248,32.87548605); CENTER=(-8.5, 0)
FOOTPRINTS=[
 {'gersId': '707085e6-8c48-427f-98b8-461fe7196247', 'version': 4, 'outline': [[-111.7560052, 32.8756029], [-111.7561461, 32.8754265], [-111.7560444, 32.8753692], [-111.7559035, 32.8755456], [-111.7560052, 32.8756029]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, Builder
install_panelization(Builder,[True,1.5])  # panelize walls/openings (painter legibility + bay rhythm)
PTS=footprint_from_wkb("01030000000100000005000000c866a26362f05bc031e47dc113704040de9f9cb264f05bc0a0c6bdf90d704040bb140d0863f05bc07df612190c704040a5db12b960f05bc00f14d3e011704040c866a26362f05bc031e47dc113704040",-111.7560248,32.87548605)
T,_th=uv_transform(ANG)
F=((-11.8,-4.1),(-5.2,-4.1)); Bk=((-5.2,4.2),(-11.8,4.2)); Lf=((-11.8,4.2),(-11.8,-4.1)); Rt=((-5.2,-4.1),(-5.2,4.2))
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.5,shed_v_step=1.5); s.B.c=T(*CENTER)
    # Stage 1: massing (u=NE frontage, v=NW depth; front SE at v-)
    s.walls(-11.8,-5.2,-4.1,4.2,0,3.4)
    s.roof_gable(-11.8,-5.2,-4.1,4.2,3.4,4.55,axis='u',over=0.25)  # shallower corrugated gable per photo, panelled
    s.walls(-11.8,-5.2,4.2,5.7,0,2.7)  # rear shed addition inside footprint depth
    s.roof_shed_v(-11.8,-5.2,4.2,5.7,3.15,2.7,over=0.03)
    for i in range(5): s.box(-11.8+6.6*i/5,-11.8+6.6*(i+1)/5,-5.7,-4.1,0,0.35,mat='trim')  # veranda deck panelled
    s.roof_shed_v(-11.8,-5.2,-5.7,-4.1,2.65,3.2,over=0.03)  # veranda shed roof below eave
    # Stage 2: openings + slender veranda posts (porch legible on front)
    s.win(F,0.5,1.1,0.15,2.5,'door')
    for t in (0.2,0.8):
        s.win(F,t,1.15,1.0,2.6)
    for u in (-11.55,-9.55,-7.45,-5.45):  # posts in gaps, centre door + flanking windows unobscured
        s.column(u,-5.45,0.35,2.65,0.07)
    s.win(Bk,0.5,1.0,0.15,2.4,'door')
    for t in (0.22,0.78):
        s.win(Bk,t,0.75,1.2,2.2)
    for t in (0.35,0.7):
        s.win(Lf,t,1.0,1.0,2.5); s.win(Rt,t,1.0,1.0,2.5)
    # Stage 3: refinement
    s.band(-11.8,-5.2,-4.1,4.2,3.15,3.4,mat='trim',off=0.05)
    s.steps(((-11.8,-5.7),(-5.2,-5.7)),0.5,w=1.8,top=0.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.4m/total 5.0m from nomination form stories + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
