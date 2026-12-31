#!/usr/bin/env python3
"""Hawarden City Hall, Fire Station and Auditorium, 715 Central Ave. Hawarden (09000107).
1918 William L. Steele, 2-story (first floor semi-basement front, grade rear) brick veneer over hollow clay tile, cast-concrete trim, flat roofs. Main block about 50x90 ft, entrance wing projects east front, main floor 10 ft above grade reached by divided outside double stairs; east facade Central Ave with 'Hawarden City Hall' + '1918' plaques, five arched main-floor windows (later foreshortened/casements, modelled original arches), brick cornice, header-brick water table/panels; north facade 7th St fire doors (2 vehicular, east lower) with 'Fire Station' plaque; auditorium 73x48 ft stage west; towering roof flagpole. Photos PDF not digitized. Match 74c21ea1 34.2x15.8m=112x52ft fits 90ft block+entrance wing/stairs. footprintProblem: outline merges main block+entrance wing (+stairs?); split estimated; Overture height 3.09m wrong.
u east, v north (m); sculpt origin = footprint ring vertex-mean anchor.
No arguments; writes candidate.gltf beside itself. No generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': '74c21ea1-c991-4554-8c83-3e42f4b93bed', 'version': 2, 'outline': [[-96.4846281, 42.9935989], [-96.4846306, 42.9937383], [-96.4850476, 42.9937344], [-96.4850452, 42.993595], [-96.4846281, 42.9935989]]},
]
import math, sys
from pathlib import Path
REF="09000107"; NAME="Hawarden City Hall, Fire Station and Auditorium"; GERS="74c21ea1-c991-4554-8c83-3e42f4b93bed"
ANG=0; EAVE=9.6; TOTAL=10.4
WALL=[0.55, 0.33, 0.27, 1]; ROOF=[0.32, 0.3, 0.29, 1]; ACCENT=[0.38, 0.48, 0.55, 1]; TEXTURE="brick"
ANCHOR=(-96.48483787, 42.99366665)
WKB="010300000001000000050000003f0e9425041f58c0b96bae3f2e7f454004691030041f58c02da40dd1327f454036c016050b1f58c0817456b0327f45403cc505fb0a1f58c00c3cf71e2e7f45403f0e9425041f58c0b96bae3f2e7f4540"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4)
    s.B.c=s.T(0,0)
    s.walls(-17,12.5,-7.6,7.6,0,EAVE); s.box(-17.2,12.7,-7.8,7.8,EAVE,EAVE+0.4,mat='roof')
    s.walls(12.5,17,-5,5,0,8.6,sides='NES'); s.box(12.3,17.2,-5.2,5.2,8.6,9.0,mat='roof')  # entrance wing, lower flat roof
    E=((17,-5),(17,5)); N=((-17,7.6),(12.5,7.6)); S=((12.5,-7.6),(-17,-7.6)); W=((-17,7.6),(-17,-7.6))
    for t in (0.14,0.32,0.5,0.68,0.86): s.win(E,t,1.4,5.6,8.3,kind='arch')  # five arched main-floor windows
    s.win(E,0.5,2.2,3.05,5.4,kind='door'); s.steps(E,0.5,w=4.5,top=3.05,n=8)  # main floor 10ft up, divided stairs (simplified flight)
    for t in (0.2,0.8): s.win(E,t,1.2,0.8,2.6)
    s.win(N,0.10,3.4,0,4.4,kind='door'); s.win(N,0.26,3.4,0,5.2,kind='door')  # fire doors, east lower (west taller)
    for t in (0.45,0.58,0.71,0.84,0.95): s.win(N,t,1.3,1.0,3.4); s.win(N,t,1.3,5.8,8.4,kind='arch')
    for t in (0.15,0.35,0.55,0.75,0.92): s.win(S,t,1.3,5.8,8.4,kind='arch')
    s.win(W,0.5,1.4,0,3.0,kind='door'); s.win(W,0.25,1.2,5.8,8.2,kind='arch'); s.win(W,0.75,1.2,5.8,8.2,kind='arch')
    s.band(-17,17,-7.6,7.6,3.3,3.65,mat='trim',off=0.1); s.band(-17,12.5,-7.6,7.6,9.15,9.6,mat='wall',off=0.14)
    s.box(16.9,17.25,-2.2,2.2,8.55,9.15,mat='trim'); s.box(16.9,17.25,-1.1,1.1,9.2,9.65,mat='trim')  # CITY HALL / 1918 plaques
    s.box(-16.5,-10.5,7.45,7.8,5.5,6.15,mat='trim')  # FIRE STATION plaque
    s.cyl(-2,0,0.09,EAVE,24.0,mat='trim',seg=8)  # towering roof flagpole (45-50ft est.)
    return s.B.g
if __name__=="__main__":
    spec=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"hand-sculpted from nomination/photos; see README",photo_credit="NRHP nomination Photos PDF")
    print(write_model(spec,build(),HERE,"candidate",stage=3,texture_from_stage=3,wall_color_from_stage=3,extras={"held":True,"stage":3,"status":"pending-judge","heldReason":"pending-judge; footprintProblem evidence in README; anchor unverified"}))
