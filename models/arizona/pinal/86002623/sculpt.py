#!/usr/bin/env python3
"""Arballo, Ramon, House (86002623), 405 Park St., Florence.
Evidence: Florence form in Photos PDF (Text not digitized), photo looking southeast viewed: one-story Sonoran-transformed Early Transitional adobe house c.1880, 36x36ft, stucco, stone foundation, hip wood-shingle roof box cornice, wrap-around veranda turned wood columns, off-center wood entry with glazing, leaded wood double-hung windows, sensitive rear bedroom addition, intact adobe interior.
MATCH: Point-in-footprint score 90.0 but area 1493.0m2 merged block 62.8x27.5m vs documented 11x11m house; modelled house+veranda segment around NRHP point (u -25..-14, v -1..10) inside merged footprint, identity_held merged. Next candidate 27.1m long-thin 208m2 rejected on shape.
Frame: u at 0.6deg from east, v 90deg CCW; modelled walls/openings are explicit
segments inside the Overture footprint (never bbox openings). Anchor = footprint
ring vertex-mean, never NRHP point. No procedural generator; dimensions/features
above are hand-specified for this building."""
import math, sys
from pathlib import Path
REF="86002623"; NAME="Arballo, Ramon, House"; GERS="e96b6747-a2f3-4c7a-95dc-12c6956bee00"
ANG=0.6; EAVE=3.7; TOTAL=5.8
WALL=[0.94, 0.9, 0.81, 1]; ROOF=[0.42, 0.32, 0.22, 1]; ACCENT=[0.2, 0.17, 0.12, 1]; TEXTURE="stucco"
ANCHOR=(-111.3825593,33.03565097); CENTER=(-19.5, 4.5)
FOOTPRINTS=[
 {'gersId': 'e96b6747-a2f3-4c7a-95dc-12c6956bee00', 'version': 4, 'outline': [[-111.3826413, 33.0355318], [-111.3821798, 33.0355356], [-111.3821827, 33.0357842], [-111.3828556, 33.0357787], [-111.3828539, 33.0356369], [-111.3826425, 33.0356386], [-111.3826413, 33.0355318]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, Builder
install_panelization(Builder,[True,1.5])  # panelize walls/openings (painter legibility + bay rhythm)
PTS=footprint_from_wkb("010300000001000000070000005566ef317dd85bc0e87b574e8c844040478c43a275d85bc000ec376e8c84404035666dae75d85bc0555ba09394844040ca45c6b480d85bc05b327d659484404059e9a4ad80d85bc0f203fcbf8f844040d2e3f7367dd85bc0d4bc3ece8f8440405566ef317dd85bc0e87b574e8c844040",-111.3825593,33.03565097)
T,_th=uv_transform(ANG)
F=((-23.0,1.0),(-16.0,1.0)); Bk=((-16.0,8.0),(-23.0,8.0)); Lf=((-23.0,8.0),(-23.0,1.0)); Rt=((-16.0,1.0),(-16.0,8.0))
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.5,shed_v_step=1.5); s.B.c=T(*CENTER)
    # Stage 1: massing (u=east, v=north; front south at v-)
    s.walls(-23.0,-16.0,1.0,8.0,0,3.7)
    s.pyramid(-19.5,4.5,3.85,3.85,3.7,5.65)  # hip roof, box cornice below, documented 36x36ft house+veranda
    for i in range(8): s.box(-25.0+11.0*i/8,-25.0+11.0*(i+1)/8,-1.0,1.0,0,0.4,mat='trim')  # front veranda deck panelled
    s.roof_shed_v(-25.0,-14.0,-1.0,1.0,2.8,3.42,over=0.03)  # clean shed slope
    for i in range(5):  # side wraps corner-clipped at front shed, panelled decks
        s.box(-25.0,-23.0,1.0+7.0*i/5,1.0+7.0*(i+1)/5,0,0.4,mat='trim')
        s.box(-16.0,-14.0,1.0+7.0*i/5,1.0+7.0*(i+1)/5,0,0.4,mat='trim')
    s.roof_shed_u(-25.0,-23.0,1.0,8.0,2.8,3.42,over=0.03); s.roof_shed_u(-16.0,-14.0,1.0,8.0,3.42,2.8,over=0.03)
    s.walls(-22.0,-17.0,8.0,10.0,0,3.1)  # rear addition
    s.roof_gable(-22.0,-17.0,8.0,10.0,3.1,3.95,axis='u',over=0.12)  # rear addition clipped at house wall
    # Stage 2: openings + turned veranda columns
    s.win(F,0.38,1.15,0.15,2.6,'door')
    for t in (0.14,0.66,0.9):
        s.win(F,t,1.05,1.05,2.7)  # leaded double-hung, clear of off-centre entry
    for t in (0.3,0.7):
        s.win(Lf,t,1.1,1.05,2.7); s.win(Rt,t,1.1,1.05,2.7); s.win(Bk,t,1.1,1.05,2.6)
    for u in (-24.6,-22.2,-19.8,-17.4,-14.6):
        s.column(u,-0.65,0.4,2.8,0.09)
    for v in (2.0,5.0,7.6):
        s.column(-24.65,v,0.4,2.8,0.09); s.column(-14.35,v,0.4,2.8,0.09)
    # Stage 3: box cornice / foundation
    s.band(-23.0,-16.0,1.0,8.0,3.42,3.7,mat='trim',off=0.07)
    s.band(-23.0,-16.0,1.0,8.0,0,0.45,mat='accent',off=0.05)
    s.steps(((-25.0,-1.0),(-14.0,-1.0)),0.45,w=1.9,top=0.4,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.7m/total 5.8m from nomination form stories + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
