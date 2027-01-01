#!/usr/bin/env python3
"""Calhoun Depot (82002422), Between Court and Oothcalooga Sts., Calhoun.
Evidence: 1852-53 one-story brick depot (painted from original red brick), passenger + freight, brick corner/interval piers, indented brick arches for freight entrances, flat stone lintels, rebuilt ticket window with two Queen Anne windows, overhanging flat roof with tongue-and-groove soffit and no brackets, loading platform mainly track side + small street platform, stone foundation, large sliding freight doors on three sides. Photo 1 track side viewed.
MATCH: Chosen score 111.7 point-in-footprint, name-sim 0.87 'The Calhoun Depot', dist 0, area 692.5m2, margin 98.6. Rectangle 42.6x16.4m. Anchor = footprint ring vertex-mean, never NRHP point [-84.95322620599995, 34.50186553800006].
Frame: u at 83.6deg (front-facade direction), v depth; main rect u -21.3..21.3, v -8.1..8.3 m from outline.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="82002422"; NAME='Calhoun Depot'; GERS="4fdcfb65-c061-4521-9b61-5e2ec003e6fb"
ANG=83.6; EAVE=5.4; TOTAL=6.1
WALL=[0.86, 0.8, 0.72, 1]; ROOF=[0.38, 0.37, 0.36, 1]; ACCENT=[0.3, 0.28, 0.26, 1]; TEXTURE="brick"
ANCHOR=(-84.95316695,34.50194685)
FOOTPRINTS=[{'gersId': '4fdcfb65-c061-4521-9b61-5e2ec003e6fb', 'version': 1, 'outline': [[-84.9530529, 34.5021298], [-84.953228, 34.5021461], [-84.9532823, 34.5017639], [-84.9531046, 34.5017476], [-84.9530529, 34.5021298]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000e93697d1fe3c55c06bac0eca454041406a6803b0013d55c02fa8ca5246404140c396c393023d55c01e68aacc39404140b3aa6faaff3c55c05a6cee4339404140e93697d1fe3c55c06bac0eca45404140",-84.95316695,34.50194685)
T,_th=uv_transform(ANG)
F=((-21.3, -8.1), (21.3, -8.1)); Bk=((21.3, 8.3), (-21.3, 8.3)); Lf=((-21.3, -8.1), (-21.3, 8.3)); Rt=((21.3, 8.3), (21.3, -8.1))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-21.3,21.3,-8.1,8.3,0,EAVE); s.box(-22.3,22.3,-9.1,9.3,EAVE,TOTAL,mat='roof')
    # Stage 2: openings/features
    for t in (0.10,0.24,0.38):  # indented freight arches + sliding doors inside
        s.win(F,t,3.7,0.65,4.65,'arch',mat='wall'); s.win(Bk,t,3.7,0.65,4.65,'arch',mat='wall')
        s.win(F,t,3.15,0.7,4.25,'door'); s.win(Bk,t,3.15,0.7,4.25,'door')
    for t in (0.55,0.66):  # rebuilt ticket window, Queen Anne pair + stone lintels
        s.win(F,t,1.35,1.45,4.0,'arch'); s.win(Bk,t,1.25,1.5,3.9)
        s.B.poly(s.T(*F[0]),s.T(*F[1]),t,1.75,[(-.5,4.05),(.5,4.05),(.5,4.32),(-.5,4.32)],"trim",0.09)
    for t in (0.80,0.90): s.win(F,t,1.35,0.6,3.4,'door'); s.win(Bk,t,1.25,1.5,3.9)
    s.win(Lf,0.5,3.6,0.65,4.65,'arch',mat='wall'); s.win(Lf,0.5,3.0,0.7,4.25,'door')  # end freight arch/door; s.win(Rt,0.35,1.4,0.6,3.4,'door'); s.win(Rt,0.68,1.25,1.5,3.9)
    # Stage 3: materials/refinement
    for u in (-21,-14,-7,0,7,14,21):  # corner/interval brick piers, proud of wall
        s.box(u-0.55,u+0.55,-8.62,-8.02,0,EAVE,mat='wall'); s.box(u-0.55,u+0.55,8.22,8.82,0,EAVE,mat='wall')
        s.box(u-0.68,u+0.68,-8.68,-8.02,4.85,5.18,mat='trim'); s.box(u-0.68,u+0.68,8.22,8.88,4.85,5.18,mat='trim')
    for v in (-8.1,8.3): s.box(-21.85,-21.15,v-0.55,v+0.55,0,EAVE,mat='wall'); s.box(21.15,21.85,v-0.55,v+0.55,0,EAVE,mat='wall')
    s.box(-21.3,8.0,-10.6,-8.1,0,0.85,mat='trim'); s.box(10.0,21.3,8.3,10.0,0,0.7,mat='trim')
    s.band(-21.3,21.3,-8.1,8.3,4.95,5.35,mat='trim',off=0.09)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.4m/total 6.1m from nomination form, photo proportion and footprint height 8.2; see README.",photo_credit="NRHP nomination Photos PDF" if "82002422" not in ("80000965","80000984") else "NRHP nomination Text PDF (photos not digitized)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
