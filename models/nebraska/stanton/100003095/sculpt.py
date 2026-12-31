#!/usr/bin/env python3
"""Stanton Carnegie Library (100003095), 1009 Jackpine St., Stanton.
Evidence: 1915 Prairie School, single story over raised basement, red brick, limestone sills/detailing/belt course above first-floor windows, exposed rafter tails, hipped-ridge asphalt-shingle roof, centered projecting north entrance with limestone pediment inscribed 'C'/'Public Library', glass door+sidelights+transom, three double-hung windows each side of entrance (main + short basement), east/west three windows each level, south window groups + central ground-to-ridge brick chimney + narrow windows, two concrete steps flanked by brick cheek walls. Text Section 7 read; Photos PDF is placeholder, Figures 1-2 in Text viewed.
MATCH: Chosen score 90.0, dist 0.0 m point-in-footprint, area 175.7 m2, 16.7x10.4 m, Overture height 8.13 m. Margin 89.5 over middle-school footprint.
Frame: u east / v north (footprint axes, ANG=0), bbox 16.8x10.5 m. Anchor = footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="100003095"; NAME="Stanton Carnegie Library"; GERS="9d59d4e4-a7f5-4978-a88d-1e40643ee87f"
ANG=0.0; EAVE=5.4; TOTAL=7.9; W=16.76; D=10.48
WALL=[0.52, 0.26, 0.2, 1]; ROOF=[0.35, 0.32, 0.3, 1]; ACCENT=[0.85, 0.8, 0.7, 1]; TEXTURE="brick"
ANCHOR=(-97.22470500,41.95110000)
FOOTPRINTS=[
 {'gersId': '9d59d4e4-a7f5-4978-a88d-1e40643ee87f', 'version': 4, 'outline': [[-97.2246038, 41.951053], [-97.2246041, 41.9511474], [-97.2248062, 41.951147], [-97.2248059, 41.9510526], [-97.2246038, 41.951053]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000abe39de85f4e58c0a0e1cd1abcf944400a03e0e95f4e58c07556b032bff94440093c8b39634e58c02158552fbff94440aa1c4938634e58c04ce37217bcf94440abe39de85f4e58c0a0e1cd1abcf94440",-97.22470500,41.95110000)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-8.35,8.35,-5.2,5.2,0,EAVE)
    s.roof_hip(-8.35,8.35,-5.2,5.2,EAVE,TOTAL,3.4,over=0.55)  # hipped-ridge, wide eaves
    s.walls(-1.7,1.7,5.2,6.35,0,4.35)  # projecting north entrance
    s.box(-1.95,1.95,5.1,6.6,4.35,4.62,mat='trim')  # limestone-ringed entrance top
    # Stage 2: openings/features
    F=((-8.35,5.2),(8.35,5.2)); Bk=((8.35,-5.2),(-8.35,-5.2))
    Lf=((-8.35,-5.2),(-8.35,5.2)); Rt=((8.35,5.2),(8.35,-5.2))
    for t in (0.09,0.20,0.31,0.69,0.80,0.91):
        s.win(F,t,1.05,1.85,4.15); s.win(F,t,1.05,0.45,1.35)
    s.win(((-1.7,6.35),(1.7,6.35)),0.5,1.7,0.55,3.35,'door')
    for seg in (Lf,Rt):
        for t in (0.22,0.5,0.78):
            s.win(seg,t,1.05,1.85,4.15); s.win(seg,t,1.05,0.45,1.35)
    for t in (0.10,0.20,0.30,0.70,0.80,0.90):
        s.win(Bk,t,1.0,1.95,4.05); s.win(Bk,t,1.0,0.45,1.35)
    for t in (0.44,0.56): s.win(Bk,t,0.7,1.95,4.05)  # narrow windows flanking chimney
    # Stage 3: materials/refinement
    s.band(-8.35,8.35,-5.2,5.2,4.28,4.52,mat='trim',off=0.08)  # limestone belt course
    s.band(-8.35,8.35,-5.2,5.2,1.62,1.82,mat='trim',off=0.06)  # continuous sill course
    s.brackets(((-8.35,5.75),(8.35,5.75)),5.35,n=14)  # exposed rafter tails, north
    s.brackets(((8.35,-5.75),(-8.35,-5.75)),5.35,n=14)
    s.box(-1.55,1.55,6.35,6.52,4.62,5.35,mat='trim')  # arched pediment slab, 'C/Public Library' not lettered
    s.win(((-1.7,6.56),(1.7,6.56)),0.5,0.6,4.72,5.22,'disc',mat='accent')
    s.chimney(0,-5.35,0,7.6,0.85)  # ground-to-ridge south chimney
    for u in (-1.85,1.85): s.box(u-0.22,u+0.22,6.35,7.55,0,0.95,mat='wall')  # step cheek walls
    s.steps(((-1.7,6.35),(1.7,6.35)),0.5,w=2.6,top=0.55,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.4m/total 7.9m from nomination form, stories and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
