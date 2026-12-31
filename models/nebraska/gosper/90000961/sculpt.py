#!/usr/bin/env python3
"""Gosper County Courthouse (90000961), 507 Smith Ave., Elwood.
Evidence: 1939 Art Deco County Citadel: rectangular two stories + basement, 100x55 ft, flat roof, red brick with limestone trim/coping/sills/foundation, recessed brick row every nine rows, slightly projecting west entry pavilion with raised facade, stone panel 'Gosper County Court House', three-part stair window, secondary north/south entrances with faceted stone surrounds, three-bay sections stepped forward from corner bays (also N/S), decorated concrete panels between 12-pane windows, large stone disks above second-story windows. Photo 1 (S+W facades) viewed.
MATCH: Chosen score 115.0, dist 0.0 m point-in-footprint, name-sim 1.00, area 468.8 m2, 15.6x29.9 m vs nomination 16.8x30.5 m. Margin huge.
Frame: u east / v north (footprint axes, ANG=0), bbox 15.8x30.0 m. Anchor = footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="90000961"; NAME="Gosper County Courthouse"; GERS="737d5e4a-cd98-445e-9a06-b671e86f55c5"
ANG=0.0; EAVE=8.2; TOTAL=8.9; W=15.77; D=29.99
WALL=[0.55, 0.3, 0.24, 1]; ROOF=[0.45, 0.43, 0.4, 1]; ACCENT=[0.82, 0.78, 0.68, 1]; TEXTURE="brick"
ANCHOR=(-99.86096020,40.58782002)
FOOTPRINTS=[
 {'gersId': '737d5e4a-cd98-445e-9a06-b671e86f55c5', 'version': 1, 'outline': [[-99.8608669, 40.5879548], [-99.8610514, 40.5879557], [-99.8610535, 40.5876852], [-99.860869, 40.5876844], [-99.8608669, 40.5879548]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000005f6d7b7118f758c05bc3561a424b444033cb54771bf758c0977fe321424b4440cea623801bf758c0ef2bc544394b4440f9484a7a18f758c0482f0f3e394b44405f6d7b7118f758c05bc3561a424b4440",-99.86096020,40.58782002)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-7.8,7.8,-14.95,14.95,0,EAVE)
    s.box(-8.05,8.05,-15.2,15.2,EAVE,TOTAL,mat='roof')  # flat roof + parapet slab
    s.box(-8.7,-7.8,-3.4,3.4,0,8.7,mat='wall')  # projecting west entry pavilion, raised
    for v0,v1 in ((-11.5,-3.4),(3.4,11.5)):
        s.box(-8.25,-7.8,v0,v1,0,EAVE,mat='wall')  # stepped-forward three-bay sections, west
        s.box(7.8,8.25,v0,v1,0,EAVE,mat='wall')
    # Stage 2: openings/features
    Wf=((-8.7,-3.4),(-8.7,3.4)); s.win(Wf,0.5,1.9,0.3,3.2,'door')
    s.win(Wf,0.5,2.2,4.2,7.4)  # three-part stair window
    for vc in (-7.45,7.45):
        seg=((-8.25,vc-4.05),(-8.25,vc+4.05))
        for t in (0.18,0.5,0.82):
            s.win(seg,t,1.25,1.1,3.3); s.win(seg,t,1.25,4.6,6.9)
    for vc in (-13.2,13.2):
        seg=((-7.8,vc-1.7),(-7.8,vc+1.7)); s.win(seg,0.5,1.15,1.1,3.3); s.win(seg,0.5,1.15,4.6,6.9)
    for seg in (((-7.8,14.95),(7.8,14.95)),((7.8,-14.95),(-7.8,-14.95))):  # N/S secondary entrances
        s.win(seg,0.5,1.5,0.3,3.1,'door')
        for t in (0.16,0.32,0.68,0.84):
            s.win(seg,t,1.15,1.1,3.3); s.win(seg,t,1.15,4.6,6.9)
    E=((7.8,14.95),(7.8,-14.95))
    for t in (0.12,0.28,0.44,0.60,0.76,0.90):
        s.win(E,t,1.15,1.1,3.3); s.win(E,t,1.15,4.6,6.9)
    # Stage 3: materials/refinement
    for z in (3.55,7.15): s.band(-7.8,7.8,-14.95,14.95,z,z+0.28,mat='trim',off=0.08)  # limestone bands
    s.band(-7.8,7.8,-14.95,14.95,0,0.75,mat='trim',off=0.07)  # stone foundation
    s.box(-8.78,-8.62,-2.6,2.6,7.55,8.35,mat='trim')  # name panel (lettering not modelled)
    for vc in (-10.1,-7.45,-4.8,4.8,7.45,10.1):
        s.win(((-8.3,vc-0.8),(-8.3,vc+0.8)),0.5,0.85,7.25,8.05,'disc',mat='trim')  # stone disks
        s.box(-8.38,-8.22,vc-0.55,vc+0.55,3.35,4.55,mat='trim')  # decorated spandrel panels
    s.steps(((-8.7,-3.4),(-8.7,3.4)),0.5,w=3.0,top=0.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.2m/total 8.9m from nomination form, stories and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
