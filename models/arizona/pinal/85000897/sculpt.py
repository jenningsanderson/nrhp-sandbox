#!/usr/bin/env python3
"""Vasquez House (85000897), 114 E. Florence Blvd., Casa Grande.
Evidence: Inventory form in Photos PDF (Text not digitized), photo viewed: single-story random-field-stone house basically U-shaped, irregular front (south) facade, principal+east wings flat roof/parapet Pueblo influence, clay-tile wing roof intersecting below parapet, flat stucco rear-east addition, lower shed rear addition horizontal siding, main entry under slight shed roof on west side of protruding east wing, west gable-end front central segmental flat-arched 12-light window, opposite facade bell-arched 21-light window + eight-pane sidelights, central recessed segmental-arch 16-light window + sidelights, attic vents above east/west front windows, tapered field-stone wall from entry.
MATCH: Rejected nearest cda3a9aa (score 38.0, L-shape missing SW quadrant, front width only 7.6m) for c4ef43db (score 36.5 dist 3.5m area 429.1m2) whose stepped south facade matches U-shaped irregular front with west/center/east masses; margin negative so identity_held. Footprint includes rear additions.
Frame: u at 0.1deg from east, v 90deg CCW; modelled walls/openings are explicit
segments inside the Overture footprint (never bbox openings). Anchor = footprint
ring vertex-mean, never NRHP point. No procedural generator; dimensions/features
above are hand-specified for this building."""
import math, sys
from pathlib import Path
REF="85000897"; NAME="Vasquez House"; GERS="c4ef43db-5ed4-41e9-ba8b-39c10cb0b0c8"
ANG=0.1; EAVE=3.8; TOTAL=4.6
WALL=[0.56, 0.46, 0.36, 1]; ROOF=[0.6, 0.3, 0.2, 1]; ACCENT=[0.2, 0.16, 0.12, 1]; TEXTURE="stone"
ANCHOR=(-111.75298213,32.87988584); CENTER=(0, 2)
FOOTPRINTS=[
 {'gersId': 'c4ef43db-5ed4-41e9-ba8b-39c10cb0b0c8', 'version': 1, 'outline': [[-111.7528714, 32.8800046], [-111.7531234, 32.8800042], [-111.7531231, 32.8798183], [-111.7530179, 32.8798185], [-111.753018, 32.8798462], [-111.752916, 32.8798464], [-111.7529161, 32.8798742], [-111.7528711, 32.8798743], [-111.7528714, 32.8800046]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, Builder
install_panelization(Builder,[True,1.5])  # panelize walls/openings (painter legibility + bay rhythm)
PTS=footprint_from_wkb("010300000001000000090000000046860b2ff05bc02faaa0fda37040408d367d2c33f05bc0dcab45faa37040402d173b2b33f05bc00e76d4e29d7040405e73fd7131f05bc038f581e49d70404028d3687231f05bc04441dfcc9e704040a62897c62ff05bc06dc08cce9e704040708802c72ff05bc00eccc0b79f704040a026440a2ff05bc0a28b97b89f7040400046860b2ff05bc02faaa0fda3704040",-111.75298213,32.87988584)
T,_th=uv_transform(ANG)
FW=((-13.2,-7.4),(-3.4,-7.4)); FC=((-3.4,-4.4),(6.2,-4.4)); FE=((6.2,-1.3),(10.4,-1.3)); Bk=((8.5,10.2),(-11.0,10.2)); Lf=((-13.2,6.0),(-13.2,-7.4)); Rt=((10.4,-1.3),(10.4,6.0))
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.5,shed_v_step=1.5); s.B.c=T(*CENTER)
    # Stage 1: massing (u=east, v=north; irregular front south stepped v-)
    s.walls(-13.2,-3.4,-7.4,6.0,0,3.8)  # west stone wing
    for i in range(7): s.roof_gable(-13.2,-3.4,-7.4+13.4*i/7,-7.4+13.4*(i+1)/7,3.8,5.05,axis='v',over=0.03)  # clay-tile wing clipped below parapets, panelled
    s.walls(-3.4,6.2,-4.4,6.0,0,4.1)  # central recessed principal wing
    for i in range(6): s.box(-3.4+9.6*i/6,-3.4+9.6*(i+1)/6,-4.4,6.0,4.1,4.38,mat='wall')  # flat parapet roof panelled
    s.walls(6.2,10.4,-1.3,6.0,0,4.3)  # east wing, flat parapet
    for i in range(4): s.box(6.2,10.4,-1.3+7.3*i/4,-1.3+7.3*(i+1)/4,4.3,4.58,mat='wall')
    s.walls(-11.0,8.5,6.0,10.2,0,2.9)  # rear additions SHRUNK to documented low shed, no striped tile mass
    for i in range(8): s.box(-11.0+19.5*i/8,-11.0+19.5*(i+1)/8,6.0,10.2,2.9,3.08,mat='accent')
    # Stage 2: defining arched front windows on modelled stepped walls
    s.win(FW,0.5,2.0,1.0,3.15,'arch')  # west segmental-arch 12-light
    s.win(FC,0.5,2.6,0.85,3.25,'arch')  # central recessed 16-light
    for t in (0.18,0.82):
        s.win(FC,t,0.85,1.0,2.9)
    s.win(FE,0.5,1.9,0.95,3.45,'arch')  # east bell-arch window
    for t in (0.14,0.86): s.win(FE,t,0.55,1.0,2.9)  # eight-pane sidelights
    s.win(((6.2,-1.3),(6.2,3.5)),0.35,1.15,0.15,2.6,'door')  # entry west side of east wing
    for t in (0.25,0.55,0.85):
        s.win(Lf,t,1.05,1.1,2.7); s.win(Rt,t,1.05,1.1,2.7); s.win(Bk,t,1.05,1.1,2.6)
    # Stage 3: vents, entry shed, tapered stone wall
    s.win(FW,0.5,0.55,3.35,3.75); s.win(FE,0.5,0.55,3.7,4.1)  # attic vents
    s.roof_shed_u(5.0,6.3,-0.7,1.7,2.72,2.95,over=0.03)  # slight shed over entry
    for i,(a,b,h) in enumerate([(5.3,6.15,1.15),(4.5,5.3,0.85),(3.7,4.5,0.55)]):
        s.box(a,b,-1.18,-0.78,0,h,mat='wall')  # tapered field-stone entry wall, descending steps
    s.band(-3.4,10.4,-4.4,6.0,3.85,4.1,mat='trim',off=0.04)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.8m/total 4.6m from nomination form stories + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
