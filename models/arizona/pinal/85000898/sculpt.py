#!/usr/bin/env python3
"""Ward's Variety Store (85000898), 112 N. Sacaton, Casa Grande.
Evidence: Inventory form in Photos PDF (Text not digitized), photo viewed: single-story stuccoed-adobe commercial, false front curvilinear parapet with cap, rectangular plan, later corrugated-metal porch roof across front on three slender columns, large fixed-glass window with wood panels below on narrow main facade plus single-leaf door with transom, identical structure once adjacent south.
MATCH: Score 35.9 dist 4.1m area 112.6m2 L-shaped 13.1x9.1m, margin 9.3 over 844.9m2 block rejected on size; narrow facade segment modelled with porch inside footprint front strip.
Frame: u at -33.4deg from east, v 90deg CCW; modelled walls/openings are explicit
segments inside the Overture footprint (never bbox openings). Anchor = footprint
ring vertex-mean, never NRHP point. No procedural generator; dimensions/features
above are hand-specified for this building."""
import math, sys
from pathlib import Path
REF="85000898"; NAME="Ward's Variety Store"; GERS="7dfd2824-6295-4ff8-bec1-4b15c5d49e62"
ANG=-33.4; EAVE=4.4; TOTAL=5.8
WALL=[0.94, 0.88, 0.76, 1]; ROOF=[0.6, 0.62, 0.64, 1]; ACCENT=[0.18, 0.2, 0.22, 1]; TEXTURE="stucco"
ANCHOR=(-111.75607555,32.87691797); CENTER=(2, 0)
FOOTPRINTS=[
 {'gersId': '7dfd2824-6295-4ff8-bec1-4b15c5d49e62', 'version': 1, 'outline': [[-111.7559744, 32.8769142], [-111.7560911, 32.8769794], [-111.7561236, 32.8769384], [-111.7561067, 32.876929], [-111.7561287, 32.8769013], [-111.7560288, 32.8768455], [-111.7559744, 32.8769142]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, Builder
install_panelization(Builder,[True,1.5])  # panelize walls/openings (painter legibility + bay rhythm)
PTS=footprint_from_wkb("010300000001000000070000003f2773e261f05bc0f23279b93e704040fdd2eccb63f05bc0032269dc40704040f66e3d5464f05bc0a44d7a843f70404056325b0d64f05bc0fdf49f353f7040404a84a16964f05bc0f2a8424d3e70404062b59ec662f05bc088122d793c7040403f2773e261f05bc0f23279b93e704040",-111.75607555,32.87691797)
T,_th=uv_transform(ANG)
F=((6.5,-4.3),(6.5,4.9)); Bk=((-5.0,4.9),(-5.0,-0.6)); Lf=((-5.0,-0.6),(6.5,-4.3)); Rt=((6.5,4.9),(-5.0,4.9))
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.5,shed_v_step=1.5); s.B.c=T(*CENTER)
    # Stage 1: massing (u=SE depth, v=NE frontage; narrow front SE at u+)
    s.walls(-5.0,6.5,-4.3,4.9,0,4.4)
    s.roof_gable(-5.0,6.15,-4.3,4.9,4.4,5.0,axis='u',over=0.12)  # low roof set back behind false front, panelled
    for i in range(6): s.box(6.5,8.1,-4.3+9.2*i/6,-4.3+9.2*(i+1)/6,0,0.3,mat='trim')  # porch deck panelled
    s.roof_shed_u(6.5,8.1,-4.3,4.9,3.35,2.95,over=0.03)  # corrugated porch roof attached to front wall
    # Stage 2: openings + three slender porch columns
    s.win(F,0.34,2.9,0.85,3.15)  # large fixed-glass window
    for i in range(3): s.box(6.45,6.62,-3.6+2.9*i/3,-3.6+2.9*(i+1)/3,0.15,0.85,mat='accent')  # wood panels below window
    s.win(F,0.74,1.15,0.15,2.75,'door')
    s.win(F,0.74,1.15,2.85,3.3)  # transom
    for v in (-3.9,0.3,4.5):
        s.column(7.85,v,0.3,2.95,0.075)
    for t in (0.3,0.65):
        s.win(Rt,t,1.0,1.2,2.9); s.win(Bk,t,1.0,1.2,2.9)
    # Stage 3: curvilinear false-front parapet (stepped) with cap
    for i in range(20):  # CURVILINEAR false-front parapet: fine cosine segments + following cap
        v0=-4.3+9.2*i/20; v1=-4.3+9.2*(i+1)/20; vm=(v0+v1)/2
        h=5.05+0.78*math.cos((vm-0.3)/4.6*math.pi/2)**2
        s.box(6.28,6.68,v0,v1,4.4,h,mat='wall'); s.box(6.18,6.78,v0,v1,h,h+0.16,mat='trim')
    s.band(-5.0,6.5,-4.3,4.9,4.15,4.4,mat='trim',off=0.05)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.4m/total 5.8m from nomination form stories + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
