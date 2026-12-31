#!/usr/bin/env python3
"""Harvey--Niemeyer House (86002627), 1613 Main St., Florence.
Evidence: Text Section 7 + Florence form + photo looking northwest viewed: c.1874 one-story T-plan adobe core 42x45ft, originally flat then 1892 fired-brick veneer north/south/east + hipped shingle roof, front porch turned posts, rear frame/board-batten addition 1936 across back, two masonry chimneys (NW living-room corner + between bedroom/dining), tall narrow single doors/windows well surrounded by wall, four-panel doors, 6/6 double-hung windows, zaguan entry hall, corner fireplace.
MATCH: Score 38.8 dist 1.2m area 184.8m2 13.7x13.5m matching documented 12.8x13.7m, margin 24.4.
Frame: u at -89.4deg from east, v 90deg CCW; modelled walls/openings are explicit
segments inside the Overture footprint (never bbox openings). Anchor = footprint
ring vertex-mean, never NRHP point. No procedural generator; dimensions/features
above are hand-specified for this building."""
import math, sys
from pathlib import Path
REF="86002627"; NAME="Harvey--Niemeyer House"; GERS="2d687c36-e7db-4690-bbbc-ded02d3c6c80"
ANG=-89.4; EAVE=3.8; TOTAL=5.9
WALL=[0.66, 0.36, 0.28, 1]; ROOF=[0.44, 0.34, 0.24, 1]; ACCENT=[0.2, 0.16, 0.12, 1]; TEXTURE="brick"
ANCHOR=(-111.387752,33.02934785); CENTER=(0, 1)
FOOTPRINTS=[
 {'gersId': '2d687c36-e7db-4690-bbbc-ded02d3c6c80', 'version': 4, 'outline': [[-111.3878236, 33.0292853], [-111.3876788, 33.0292867], [-111.3876804, 33.0294104], [-111.3878252, 33.029409], [-111.3878236, 33.0292853]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000007da7131ad2d85bc074e0e69ebf83404090d6bdbacfd85bc0985aa5aabf83404036d373c1cfd85bc0c61451b8c383404023a4c920d2d85bc0a29a92acc38340407da7131ad2d85bc074e0e69ebf834040",-111.387752,33.02934785)
T,_th=uv_transform(ANG)
F=((-6.8,4.5),(3.0,4.5)); Bk=((6.8,-6.8),(-6.8,-6.8)); Lf=((-6.8,-6.8),(-6.8,4.5)); Rt=((3.0,4.5),(3.0,-6.8))
def build():
    s=UVSculptor(PTS,T,_th); s.B.c=T(*CENTER)
    # Stage 1: massing (u=south, v=east; front east at v+, rear addition south u+)
    s.walls(-6.8,3.0,-6.8,4.5,0,3.8)  # adobe core, brick veneer
    s.roof_hip(-6.8,3.0,-6.8,4.5,3.8,5.9,inset=4.6,over=0.4)  # complex core hip read
    s.box(-2.5,3.0,4.5,6.8,0,0.4,mat='trim')  # front porch deck, attached east wall
    s.roof_hip(-2.5,3.0,4.5,6.8,2.95,3.75,inset=1.05,over=0.2)  # porch hip roof
    s.walls(3.0,6.8,-6.8,6.8,0,3.2)  # rear 1936 addition across back
    s.roof_hip(3.0,6.8,-6.8,6.8,3.2,4.6,inset=1.8,over=0.3)
    # Stage 2: tall narrow openings + turned porch posts
    s.win(F,0.42,1.05,0.15,2.75,'door')
    for t in (0.12,0.72,0.92):
        s.win(F,t,0.9,0.95,2.8)
    for t in (0.22,0.5,0.78):
        s.win(Lf,t,0.9,0.95,2.8); s.win(Bk,t,0.9,0.95,2.7)
    for t in (0.3,0.7):
        s.win(((6.8,-6.8),(6.8,6.8)),t,0.9,0.95,2.6)
    for u in (-2.2,-0.4,1.4,2.8):
        s.column(u,6.5,0.4,2.95,0.09)
    # Stage 3: two documented chimneys + board-batten rear read
    s.chimney(-5.9,-5.9,4.6,6.7,0.8,mat='wall')  # NW living-room corner chimney
    s.chimney(1.8,-1.0,5.0,6.9,0.8,mat='wall')  # between bedroom/dining
    for v in (-5.5,-3.5,-1.5,0.5,2.5,4.5):
        s.box(6.8,6.95,v-0.08,v+0.08,0,3.2,mat='trim')  # board-and-batten south rear
    s.band(-6.8,3.0,-6.8,4.5,3.52,3.8,mat='trim',off=0.06)
    s.steps(((-2.5,6.8),(3.0,6.8)),0.45,w=1.8,top=0.4,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.8m/total 5.9m from nomination form stories + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
