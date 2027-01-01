#!/usr/bin/env python3
"""Thief River Falls Public Library (83003763), 102 N. Main Ave., Thief River Falls.
Evidence: 1914-15 Carnegie library, one-story Twin City tapestry brick, Bedford stone trim/base/sills/keystones, projecting entrance pavilion with double doors, leaded sidelights/transom, stone surround and 'public library' name plate, entrance stair flanked by two light standards, symmetrical three-part sash with leaded transoms front, shorter two-part sash other facades, modillioned cornice encircling, hipped roof (orig. metal tile-imitating shingles, now asphalt; later angled steel), small central cupola and rear chimney in photo. Section 7 + Photos viewed (front). Note: current public library building south is a different, larger building - explicitly rejected.
MATCH: score 110.5 point-in-footprint, name-sim 0.82 'Thief River Falls Carnegie Library', margin 80.6; footprint main block 19.2m N-S x 12.6m E-W plus west entrance pavilion protrusion, 256.5m2, Overture height 4.70m (low). Identity confident. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 89.7deg, U (-9.6, 9.6), V (-10.0, 4.9) (m rel. anchor). No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="83003763"; NAME="Thief River Falls Public Library"; GERS="6d41fad4-c044-47dc-85fe-9e3c878436c2"
ANG=89.7; EAVE=5.4; TOTAL=7.7; U0,U1=(-9.6, 9.6); V0,V1=(-10.0, 4.9); W=U1-U0; D=V1-V0
WALL=[0.5, 0.28, 0.22, 1]; ROOF=[0.3, 0.34, 0.3, 1]; ACCENT=[0.85, 0.82, 0.74, 1]; TEXTURE="brick"
ANCHOR=(-96.181228, 48.1172640125)
FOOTPRINTS=[{'gersId': '6d41fad4-c044-47dc-85fe-9e3c878436c2', 'version': 2, 'outline': [[-96.1810931, 48.1173492], [-96.181262, 48.1173497], [-96.1812624, 48.1172932], [-96.1812928, 48.1172933], [-96.1812933, 48.1172371], [-96.1812628, 48.117237], [-96.1812633, 48.1171766], [-96.1810943, 48.117176], [-96.1810931, 48.1173492]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000900000000828307970b58c01b1b704c050f48407c80eecb990b58c003d9a150050f4840a5ff9bcd990b58c08705ad76030f484004c01d4d9a0b58c01cc58377030f4840f89e364f9a0b58c05e3013a0010f4840cf7e49cf990b58c0ca703c9f010f4840c35d62d1990b58c0a16d90a4ff0e48407dff8b0c970b58c024f0879fff0e484000828307970b58c01b1b704c050f4840",-96.181228,48.1172640125)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1-2.3,0,EAVE)  # main block; pavilion west (+v) in stage 3
    s.roof_hip(U0,U1,V0,V1-2.3,EAVE,TOTAL,inset=5.2,over=0.5)
    s.box(U0,U1,V0,V1-2.3,0,1.25,mat='trim')  # Bedford stone base/raised basement
    # Stage 2: openings/features
    # west front (F at v=V1-2.3): two triple windows each side of pavilion
    for t in (0.13,0.30,0.70,0.87): s.win(F,t,1.9,2.15,4.75)
    for t in (0.20,0.42,0.58,0.80):
        s.win(Bk,t,1.25,2.3,4.55)
    for seg in (Lf,Rt):
        for t in (0.28,0.5,0.72): s.win(seg,t,1.25,2.3,4.55)
    for t in (0.16,0.84): s.win(F,t,1.0,0.35,1.1)  # basement windows
    # Stage 3: materials/refinement
    # entrance pavilion protruding west, segmental pediment, name plate, stair, lamps
    s.walls(-2.7,2.7,V1-2.3,V1,0,5.15)
    s.box(-3.0,3.0,V1-2.3,V1+0.25,5.15,5.55,mat='trim')
    s.pyramid(0,V1-1.0,2.9,1.45,5.55,6.35,mat='wall')
    s.win((( -2.7,V1),(2.7,V1)),0.5,2.0,1.25,4.15,'door')
    s.box(-1.9,1.9,V1,V1+0.1,4.35,4.95,mat='trim')  # name plate, lettering not modelled
    s.steps(((-2.7,V1),(2.7,V1)),0.5,w=3.4,top=1.25,n=6)
    for u in (-2.35,2.35):
        s.column(u,V1+0.55,1.25,3.1,0.07,mat='accent'); s.box(u-0.22,u+0.22,V1+0.33,V1+0.77,3.1,3.5,mat='trim')
    s.band(U0,U1,V0,V1-2.3,4.95,5.4,mat='trim',off=0.14)  # modillioned cornice
    s.brackets(F,4.95,n=14)
    s.cyl(0,-2.6,0.85,TOTAL-0.55,TOTAL+0.35,mat='trim'); s.cone(0,-2.6,1.05,TOTAL+0.35,TOTAL+1.15,mat='roof')
    s.chimney(U1-1.6,V0+1.4,6.2,8.35,0.8,mat='wall')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.4/total 7.7m from photo proportion (raised basement + tall one story + hip); Overture 4.70m appears low.",photo_credit="NRHP nomination Text/Photos PDFs (see README evidence quality)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
