#!/usr/bin/env python3
"""Fargo Theatre Building (82001312), 314 Broadway, Fargo.
Evidence read/viewed 2026-12-30: 1926 Fargo Theatre: 2-story red face brick, 72ft Broadway frontage, limestone base, symmetrical facade, central box office/entrance flanked by shops/exits, nine arched 2nd-level windows with stone hood molds/keystones and herringbone tympanums, dentil cornice, marquee and tall vertical sign; photo viewed.
Match: held: reassigned to named Fargo Theatre footprint; point-in 300 Broadway (6-story) rejected as wrong building. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u east, v north; X(f)/Y(f) map 0..1 across footprint extents.
No procedural generator; explicit massing, identity and finish below.
Rounds: stage-1 massing, stage-2 identity/openings, stage-3 materials/
finish candidate; stage-4 judge HELD (judge-l); stage-5 fix in refine() below."""
import math, sys
from pathlib import Path
REF='82001312'; NAME='Fargo Theatre Building'; GERS='b0b4874a-0593-4d1b-9dad-f9f654520801'
ANG=0; EAVE=10.0; TOTAL=16.0
WALL=[0.58, 0.3, 0.24, 1]; ROOF=[0.38, 0.36, 0.34, 1]; ACCENT=[0.86, 0.82, 0.74, 1]; TEXTURE='brick'
ANCHOR=(-96.78812095,46.879610875)
FOOTPRINTS=[{"gersId": 'b0b4874a-0593-4d1b-9dad-f9f654520801', "version": 1, "outline": [[-96.7878745, 46.8796571], [-96.7878754, 46.8796967], [-96.7883307, 46.8796966], [-96.7884161, 46.8796966], [-96.788416, 46.8795195], [-96.7883047, 46.8795195], [-96.7878753, 46.8795196], [-96.7878749, 46.8795814], [-96.7878745, 46.8796571]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000090000008db62a896c3258c0dc18969a98704740ab14f18c6c3258c01673c6e699704740b3bb9b02743258c082b3efe599704740f448cd68753258c082b3efe59970474029e96168753258c0de585018947047401e728e95733258c0de58501894704740e0b4858c6c3258c07318271994704740b735d88a6c3258c0bf95911f967047408db62a896c3258c0dc18969a98704740',-96.78812095,46.879610875)
T,_th=uv_transform(ANG)
UV=PTS
U0=min(q[0] for q in UV); U1=max(q[0] for q in UV)
V0=min(q[1] for q in UV); V1=max(q[1] for q in UV)
WD=U1-U0; DP=V1-V0
def X(f): return U0+f*WD
def Y(f): return V0+f*DP
def make(): return UVSculptor(PTS,T,_th)
def massing(s):
    s.walls(X(0.05),X(0.95),Y(0.05),Y(0.95),0,EAVE)
    s.box(X(0.05),X(0.95),Y(0.05),Y(0.95),EAVE,EAVE+0.45,mat='roof')
    s.box(X(0.90),X(1.02),Y(0.18),Y(0.82),4.4,5.0,mat='accent')
def identity(s):
    s.win(((X(0.05),Y(0.05)),(X(0.95),Y(0.05))),0.062,1.6,0.7,4.2,'rect')
    s.win(((X(0.05),Y(0.05)),(X(0.95),Y(0.05))),0.188,1.6,0.7,4.2,'rect')
    s.win(((X(0.05),Y(0.05)),(X(0.95),Y(0.05))),0.312,1.6,0.7,4.2,'rect')
    s.win(((X(0.05),Y(0.05)),(X(0.95),Y(0.05))),0.438,1.6,0.7,4.2,'rect')
    s.win(((X(0.05),Y(0.05)),(X(0.95),Y(0.05))),0.562,1.6,0.7,4.2,'rect')
    s.win(((X(0.05),Y(0.05)),(X(0.95),Y(0.05))),0.688,1.6,0.7,4.2,'rect')
    s.win(((X(0.05),Y(0.05)),(X(0.95),Y(0.05))),0.812,1.6,0.7,4.2,'rect')
    s.win(((X(0.05),Y(0.05)),(X(0.95),Y(0.05))),0.938,1.6,0.7,4.2,'rect')
    s.win(((X(0.05),Y(0.05)),(X(0.95),Y(0.05))),0.062,1.3,5.4,8.8,'arch')
    s.win(((X(0.05),Y(0.05)),(X(0.95),Y(0.05))),0.188,1.3,5.4,8.8,'arch')
    s.win(((X(0.05),Y(0.05)),(X(0.95),Y(0.05))),0.312,1.3,5.4,8.8,'arch')
    s.win(((X(0.05),Y(0.05)),(X(0.95),Y(0.05))),0.438,1.3,5.4,8.8,'arch')
    s.win(((X(0.05),Y(0.05)),(X(0.95),Y(0.05))),0.562,1.3,5.4,8.8,'arch')
    s.win(((X(0.05),Y(0.05)),(X(0.95),Y(0.05))),0.688,1.3,5.4,8.8,'arch')
    s.win(((X(0.05),Y(0.05)),(X(0.95),Y(0.05))),0.812,1.3,5.4,8.8,'arch')
    s.win(((X(0.05),Y(0.05)),(X(0.95),Y(0.05))),0.938,1.3,5.4,8.8,'arch')
    s.win(((X(0.95),Y(0.95)),(X(0.05),Y(0.95))),0.062,1.6,0.7,4.2,'rect')
    s.win(((X(0.95),Y(0.95)),(X(0.05),Y(0.95))),0.188,1.6,0.7,4.2,'rect')
    s.win(((X(0.95),Y(0.95)),(X(0.05),Y(0.95))),0.312,1.6,0.7,4.2,'rect')
    s.win(((X(0.95),Y(0.95)),(X(0.05),Y(0.95))),0.438,1.6,0.7,4.2,'rect')
    s.win(((X(0.95),Y(0.95)),(X(0.05),Y(0.95))),0.562,1.6,0.7,4.2,'rect')
    s.win(((X(0.95),Y(0.95)),(X(0.05),Y(0.95))),0.688,1.6,0.7,4.2,'rect')
    s.win(((X(0.95),Y(0.95)),(X(0.05),Y(0.95))),0.812,1.6,0.7,4.2,'rect')
    s.win(((X(0.95),Y(0.95)),(X(0.05),Y(0.95))),0.938,1.6,0.7,4.2,'rect')
    s.win(((X(0.95),Y(0.95)),(X(0.05),Y(0.95))),0.062,1.3,5.4,8.8,'arch')
    s.win(((X(0.95),Y(0.95)),(X(0.05),Y(0.95))),0.188,1.3,5.4,8.8,'arch')
    s.win(((X(0.95),Y(0.95)),(X(0.05),Y(0.95))),0.312,1.3,5.4,8.8,'arch')
    s.win(((X(0.95),Y(0.95)),(X(0.05),Y(0.95))),0.438,1.3,5.4,8.8,'arch')
    s.win(((X(0.95),Y(0.95)),(X(0.05),Y(0.95))),0.562,1.3,5.4,8.8,'arch')
    s.win(((X(0.95),Y(0.95)),(X(0.05),Y(0.95))),0.688,1.3,5.4,8.8,'arch')
    s.win(((X(0.95),Y(0.95)),(X(0.05),Y(0.95))),0.812,1.3,5.4,8.8,'arch')
    s.win(((X(0.95),Y(0.95)),(X(0.05),Y(0.95))),0.938,1.3,5.4,8.8,'arch')
    s.win(((X(0.95),Y(0.05)),(X(0.95),Y(0.95))),0.056,1.6,0.7,4.2,'rect')
    s.win(((X(0.95),Y(0.05)),(X(0.95),Y(0.95))),0.167,1.6,0.7,4.2,'rect')
    s.win(((X(0.95),Y(0.05)),(X(0.95),Y(0.95))),0.278,1.6,0.7,4.2,'rect')
    s.win(((X(0.95),Y(0.05)),(X(0.95),Y(0.95))),0.389,1.6,0.7,4.2,'rect')
    s.win(((X(0.95),Y(0.05)),(X(0.95),Y(0.95))),0.611,1.6,0.7,4.2,'rect')
    s.win(((X(0.95),Y(0.05)),(X(0.95),Y(0.95))),0.722,1.6,0.7,4.2,'rect')
    s.win(((X(0.95),Y(0.05)),(X(0.95),Y(0.95))),0.833,1.6,0.7,4.2,'rect')
    s.win(((X(0.95),Y(0.05)),(X(0.95),Y(0.95))),0.944,1.6,0.7,4.2,'rect')
    s.win(((X(0.95),Y(0.05)),(X(0.95),Y(0.95))),0.056,1.3,5.4,8.8,'arch')
    s.win(((X(0.95),Y(0.05)),(X(0.95),Y(0.95))),0.167,1.3,5.4,8.8,'arch')
    s.win(((X(0.95),Y(0.05)),(X(0.95),Y(0.95))),0.278,1.3,5.4,8.8,'arch')
    s.win(((X(0.95),Y(0.05)),(X(0.95),Y(0.95))),0.389,1.3,5.4,8.8,'arch')
    s.win(((X(0.95),Y(0.05)),(X(0.95),Y(0.95))),0.500,1.3,5.4,8.8,'arch')
    s.win(((X(0.95),Y(0.05)),(X(0.95),Y(0.95))),0.611,1.3,5.4,8.8,'arch')
    s.win(((X(0.95),Y(0.05)),(X(0.95),Y(0.95))),0.722,1.3,5.4,8.8,'arch')
    s.win(((X(0.95),Y(0.05)),(X(0.95),Y(0.95))),0.833,1.3,5.4,8.8,'arch')
    s.win(((X(0.95),Y(0.05)),(X(0.95),Y(0.95))),0.944,1.3,5.4,8.8,'arch')
    s.win(((X(0.05),Y(0.95)),(X(0.05),Y(0.05))),0.056,1.6,0.7,4.2,'rect')
    s.win(((X(0.05),Y(0.95)),(X(0.05),Y(0.05))),0.167,1.6,0.7,4.2,'rect')
    s.win(((X(0.05),Y(0.95)),(X(0.05),Y(0.05))),0.278,1.6,0.7,4.2,'rect')
    s.win(((X(0.05),Y(0.95)),(X(0.05),Y(0.05))),0.389,1.6,0.7,4.2,'rect')
    s.win(((X(0.05),Y(0.95)),(X(0.05),Y(0.05))),0.500,1.6,0.7,4.2,'rect')
    s.win(((X(0.05),Y(0.95)),(X(0.05),Y(0.05))),0.611,1.6,0.7,4.2,'rect')
    s.win(((X(0.05),Y(0.95)),(X(0.05),Y(0.05))),0.722,1.6,0.7,4.2,'rect')
    s.win(((X(0.05),Y(0.95)),(X(0.05),Y(0.05))),0.833,1.6,0.7,4.2,'rect')
    s.win(((X(0.05),Y(0.95)),(X(0.05),Y(0.05))),0.944,1.6,0.7,4.2,'rect')
    s.win(((X(0.05),Y(0.95)),(X(0.05),Y(0.05))),0.056,1.3,5.4,8.8,'arch')
    s.win(((X(0.05),Y(0.95)),(X(0.05),Y(0.05))),0.167,1.3,5.4,8.8,'arch')
    s.win(((X(0.05),Y(0.95)),(X(0.05),Y(0.05))),0.278,1.3,5.4,8.8,'arch')
    s.win(((X(0.05),Y(0.95)),(X(0.05),Y(0.05))),0.389,1.3,5.4,8.8,'arch')
    s.win(((X(0.05),Y(0.95)),(X(0.05),Y(0.05))),0.500,1.3,5.4,8.8,'arch')
    s.win(((X(0.05),Y(0.95)),(X(0.05),Y(0.05))),0.611,1.3,5.4,8.8,'arch')
    s.win(((X(0.05),Y(0.95)),(X(0.05),Y(0.05))),0.722,1.3,5.4,8.8,'arch')
    s.win(((X(0.05),Y(0.95)),(X(0.05),Y(0.05))),0.833,1.3,5.4,8.8,'arch')
    s.win(((X(0.05),Y(0.95)),(X(0.05),Y(0.05))),0.944,1.3,5.4,8.8,'arch')
    s.win(((X(0.95),Y(0.05)),(X(0.95),Y(0.95))),0.5,1.7,0.12,3.4,'door')
def finish(s):
    s.band(X(0.05),X(0.95),Y(0.05),Y(0.95),0,0.9,mat='trim',off=0.06)
    s.band(X(0.05),X(0.95),Y(0.05),Y(0.95),EAVE-0.55,EAVE+0.05,mat='trim',off=0.10)
    s.box(X(0.96),X(1.0),Y(0.44),Y(0.56),5.0,15.2,mat='accent'); s.band(X(0.05),X(0.95),Y(0.05),Y(0.95),9.3,10.1,mat='trim',off=0.12); s.chimney(X(0.25),Y(0.75),10.0,14.0,1.1)
def refine(s):
    # Stage-5 fix (2026-12-30, judge-l largest discrepancy): projecting marquee with bulb blocks, tall dark vertical sign tower with five letter blocks to total height, regular nine-arch E window row, limestone base and dentils.
    # marquee + tall vertical FARGO sign tower (E), nine arched windows, limestone base
    s.box(X(0.94),X(1.09),Y(0.30),Y(0.70),4.15,5.35,mat='roof')
    s.box(X(0.94),X(1.09),Y(0.30),Y(0.70),4.02,4.18,mat='trim')
    for i in range(9): s.box(X(1.075),X(1.10),Y(0.33+0.042*i),Y(0.355+0.042*i),4.45,4.95,mat='trim')
    s.box(X(0.955),X(1.045),Y(0.445),Y(0.555),5.35,TOTAL,mat='roof')
    s.box(X(0.945),X(1.055),Y(0.435),Y(0.565),15.55,TOTAL,mat='trim')
    for i in range(5): s.box(X(1.04),X(1.065),Y(0.475),Y(0.525),6.6+1.85*i,7.9+1.85*i,mat='trim')
    for i in range(9): s.win(((X(0.96),Y(0.05)),(X(0.96),Y(0.95))),(i+0.5)/9,1.25,6.0,9.1,'arch')
    s.seg((X(0.96),Y(0.05)),(X(0.96),Y(0.95)),0,1.25,'trim'); s.brackets(((X(0.96),Y(0.05)),(X(0.96),Y(0.95))),9.25,n=12)
def build():
    s=make(); massing(s); identity(s); finish(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 10.0m, total 16.0m from Section 7/photo proportions; Overture height None.',photo_credit='NRHP nomination Section 7/photos or labelled substitute')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
