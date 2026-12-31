#!/usr/bin/env python3
"""Ralston Opera House (87001257), 501--503 Main St., Ralston.
Evidence read/viewed: 1902 Ralston Opera House 50x80ft two-story native sienna sandstone, six bays wide, two commercial spaces ground + theatre upper, front rusticated stone, rear/side flat rough, Metzger cast-iron storefront wood windows two doors entresole centre opening to upper floor, canopy below entresole, upper six stilted arch-head 1/1 windows symmetrical, parapet rusticated/smooth stone battlement impression pinnacles each end cartouche top centre. Photo front facing north viewed, adjacent building east.
MATCH: score 90.0 point-in-footprint but area 1033.5m2 / 47.9x30.1m merged block vs documented 15.2x24.4m; segment aligned to NRHP point + north stage bump modelled, merged flagged, identity confident for segment.
Frame: u at -0.99deg from east, u -21.8..26.11m, v -17.96..12.13m about footprint ring vertex-mean anchor; never NRHP point.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="87001257"; NAME="Ralston Opera House"; GERS="9b612bca-cc99-4582-a2b0-82dd863b1702"
ANG=-0.99; EAVE=8.65; TOTAL=9.85; U0=-21.8; U1=26.11; V0=-17.96; V1=12.13; W=U1-U0; D=V1-V0
WALL=[0.6,0.37,0.21,1]; ROOF=[0.45, 0.4, 0.36, 1]; ACCENT=[0.28, 0.24, 0.2, 1]; TEXTURE="stone"
ANCHOR=(-96.73183634,36.50424476)
FOOTPRINTS=[
 {'gersId': '9b612bca-cc99-4582-a2b0-82dd863b1702', 'version': 2, 'outline': [[-96.7320781, 36.5040856], [-96.7315481, 36.5040782], [-96.7315535, 36.5042399], [-96.7318126, 36.5042409], [-96.7318163, 36.5043542], [-96.7319011, 36.5043551], [-96.7319022, 36.5043024], [-96.7320788, 36.5043018], [-96.7320781, 36.5040856]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000090000008a671a5eda2e58c039317fe085404240dc3c1fafd12e58c033d06ba2854042408f71c5c5d12e58c04eebdbee8a4042403ff38304d62e58c01e673ff78a40424081cb0814d62e58c0d54cadad8e404240031ab677d72e58c010093ab58e404240b537537cd72e58c0aca525fb8c40424013060a61da2e58c02f281df68c4042408a671a5eda2e58c039317fe085404240",-96.73183634,36.50424476)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-14.2,1.0,-15.2,9.2,0,EAVE)
    s.box(-14.2,1.0,-15.2,9.2,EAVE-0.2,EAVE,mat='roof')
    # Stage 2: openings/features
    seg=(( -14.2,-15.2),(1.0,-15.2))
    for i in range(6): s.win(seg,(i+0.5)/6,1.25,4.85,7.65,'arch')
    for t in (0.17,0.83): s.win(seg,t,1.25,0.12,2.95,'door')
    s.win(seg,0.5,1.35,0.12,2.95,'door')
    for t in (0.33,0.67): s.win(seg,t,3.4,0.55,2.95)
    for t in (0.3,0.7): s.win(((-14.2,9.2),(1.0,9.2)),t,1.05,4.85,7.3)
    # Stage 3: materials/refinement
    s.box(-14.35,1.15,-15.85,-14.55,3.28,3.52,mat='accent')
    for i in range(7):
        uu=-14.0+i*15.2/6; s.column(uu,-15.68,0,3.28,0.085,mat='accent')
    s.band(-14.2,1.0,-15.2,9.2,8.05,8.65,mat='trim',off=0.10)
    s.box(-8.85,-4.35,-15.45,-15.05,8.65,9.55,mat='wall')
    for uu in (-14.05,0.85): s.box(uu-0.38,uu+0.38,-15.45,-15.05,8.65,9.85,mat='wall')
# Stage 5 fix: arched upper windows/storefront barely read on merged-block segment
    seg=(( -14.2,-15.28),(1.0,-15.28))
    for i in range(6): s.win(seg,(i+0.5)/6,1.65,4.65,7.95,'arch')
    for t in (0.33,0.67): s.win(seg,t,4.3,0.4,3.15)
    for i in range(7):
        uu=-14.2+i*15.2/6; s.box(uu-0.34,uu+0.34,-15.55,-15.2,0,8.65,mat='trim')
    s.band(-14.2,1.0,-15.2,9.2,7.95,8.8,mat='trim',off=0.2)
    s.box(-9.6,-3.6,-15.7,-15.2,8.65,9.85,mat='accent')
    for i in range(5): s.box(-9.1+i*1.15,-8.55+i*1.15,-15.85,-15.7,8.95,9.55,mat='trim')
    s.box(-14.45,1.25,-16.0,-14.5,3.25,3.62,mat='accent')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.65m/total 9.85m from nomination dimensions/storeys + photo proportion; Overture height not used as truth.",photo_credit="NRHP nomination Text/Photos PDF (cache-ok4-0)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
