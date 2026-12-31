#!/usr/bin/env python3
"""Templeton, Benjamin, House (02000739), 923 N. Center Ave., Casa Grande.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-az4-0). Benjamin Templeton House: Spanish Colonial Revival adobe, white stucco, flat parapet roof with canales and stepped corner caps, L-plan with projecting front wing, covered front porch with red-tile shed roof, low stucco wall and wood posts, chimney exterior on north side flanked by windows, rear addition nearly as large as original. Photo: white parapet mass, tile porch, chimney right.
MATCH: score 90.0 point-in-footprint, area 282.3m2 = original 1000-2000sqft + rear addition; margin 65.5. Polygon decomposed west block + east/rear wing. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0.0deg from footprint longest edge; modelled walls are the
decomposed footprint rectangles/polygon in build(), openings only on those walls.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="02000739"; NAME="Templeton, Benjamin, House"; GERS="06401762-5c2d-45f4-aa83-2ac171a720ab"
ANG=0.0; EAVE=3.6; TOTAL=4.8
WALL=[0.94, 0.91, 0.85]; ROOF=[0.62, 0.28, 0.18]; ACCENT=[0.16, 0.18, 0.2]; TEXTURE="stucco"
ANCHOR=(-111.75391362,32.88252277)
FOOTPRINTS=[{'gersId': '06401762-5c2d-45f4-aa83-2ac171a720ab', 'version': 2, 'outline': [[-111.7539086, 32.8825808], [-111.7540495, 32.8825808], [-111.7540495, 32.8824989], [-111.7539722, 32.8824989], [-111.7539722, 32.8824682], [-111.7537242, 32.8824682], [-111.7537242, 32.8825432], [-111.7539086, 32.8825432], [-111.7539086, 32.8825808]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000154bdb0940f05bc0ec095c68f87040402b84d55842f05bc0ec095c68f87040402b84d55842f05bc0c42055b9f5704040f7459d1441f05bc0c42055b9f5704040f7459d1441f05bc04761cdb7f47040400a4d6d043df05bc04761cdb7f47040400a4d6d043df05bc052a7f22cf7704040154bdb0940f05bc052a7f22cf7704040154bdb0940f05bc0ec095c68f8704040",-111.75391362,32.88252277)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def _box(u0,u1,v0,v1,h0,h1,mat='trim'):
        s.prism([(u0,v0),(u1,v0),(u1,v1),(u0,v1)],h0,h1,mat=mat,cap=mat)
    s.box=_box  # uv-aligned boxes (lib box yaw misaligns on angled frames)
    def rect(u0,u1,v0,v1,h,cap='accent'):
        s.walls(u0,u1,v0,v1,0,h); s.prism([(u0,v0),(u1,v0),(u1,v1),(u0,v1)],h-0.02,h,mat='wall',cap=cap)

    rect(-12.7,0.5,-2.6,6.4,3.6)
    rect(-5.5,17.7,-6.0,2.3,3.3)
#STAGE2
    E=((17.7,-6.0),(17.7,2.3)); Nf=((-5.5,2.3),(17.7,2.3)); Sf=((17.7,-6.0),(-5.5,-6.0))
    s.win(E,0.55,1.1,0.2,2.4,'door'); s.win(E,0.20,1.2,1.0,2.5); s.win(E,0.85,1.2,1.0,2.5)
    for t in (0.18,0.42,0.82): s.win(Nf,t,1.1,1.0,2.5)
    for t in (0.25,0.55,0.85): s.win(Sf,t,1.1,1.0,2.5)
#STAGE3
    s.band(-12.7,0.5,-2.6,6.4,3.45,3.75,mat='wall',off=0.09)
    s.band(-5.5,17.7,-6.0,2.3,3.15,3.45,mat='wall',off=0.09)
    for u,v in ((-12.7,6.4),(0.5,6.4),(17.7,2.3),(17.7,-6.0)): s.box(u-0.35,u+0.35,v-0.35,v+0.35,3.3,4.0,mat='wall')
    s.roof_shed_u(17.7,19.5,-4.6,0.9,3.2,2.65,mat='roof')  # attached tile entry porch
    for v in (-4.4,0.7): s.column(19.3,v,0,2.65,0.11)
    s.box(19.25,19.45,-4.6,0.9,0,0.9,mat='wall')  # low porch wall
    s.chimney(10.0,2.55,2.4,4.8,0.85,mat='wall')  # documented north chimney
    for u in (0,6,14): s.box(u-0.15,u+0.15,2.3,2.85,3.0,3.2,mat='accent')  # canales
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 4.8m from nomination form + photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
