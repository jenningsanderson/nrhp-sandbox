#!/usr/bin/env python3
"""Stark, Gen. George, House (80000291), 22 Concord St., Nashua.
Evidence read/viewed: NPS nomination Section 7 text + Photos PDF (cache-hillsborough-3). Asymmetrical two-story Italian villa, fieldstone/granite foundation, four brick chimneys flaring caps, south facade dominated by three-story tower low hip bracketed cornice, arched entrance Corinthian portico, arched window above, flush-board third story paired arched windows all sides belvedere; east main block N-S low gable flush board, central arched window, balcony consoles/balustrade, tall arched door-window, east arcaded veranda; west two-section wing low hip/gable, semicircular arched 2nd windows, one-story arcaded veranda full south length glazed east bays. Photos south/west + south facade.
MATCH: confident: score56.3 dist0.4 area305 point-at-footprint, triangular-lot villa form. GERS 05b02b95-4ab0-47da-bb26-60ab8167cd75 v2 score56.3 dist0.4m area305.4m2, Overture 2026-12-16.0. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u at -19.6deg from east, dimensions explicit in build(). No procedural generator.
Heights eave 7.5m total 12.8m from nomination form/photo proportion.
"""
import math, sys
from pathlib import Path
REF="80000291"; NAME='Stark, Gen. George, House'; GERS="05b02b95-4ab0-47da-bb26-60ab8167cd75"
ANG=-19.6; EAVE=7.5; TOTAL=12.8
WALL=[0.94, 0.92, 0.87, 1]; ROOF=[0.34, 0.33, 0.34, 1]; ACCENT=[0.42, 0.26, 0.2, 1]; TEXTURE="clapboard"
ANCHOR=(-71.4673102625, 42.76804244375)
FOOTPRINTS=[{'gersId': '05b02b95-4ab0-47da-bb26-60ab8167cd75', 'version': 2, 'outline': [[-71.467435, 42.7680999], [-71.4674549, 42.7680282], [-71.4674326, 42.7680248], [-71.467437, 42.7680089], [-71.4673307, 42.767993], [-71.4673357, 42.7679752], [-71.4672, 42.767955], [-71.4671947, 42.7679743], [-71.4671617, 42.7679693], [-71.4671327, 42.7680739], [-71.4672633, 42.7680934], [-71.4672688, 42.7680737], [-71.4672991, 42.7680782], [-71.4672888, 42.7681153], [-71.4673596, 42.7681259], [-71.4673696, 42.7680901], [-71.467435, 42.7680999]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000110000005e807d74eadd51c0cb47f71851624540b8f6f4c7eadd51c0f0b380bf4e62454064856c6aeadd51c02b42fba24e6245402ffce07ceadd51c0ba449a1d4e624540ad3a06bfe8dd51c0494739984d62454036f0fed3e8dd51c0cd11e8024d6245403d2cd49ae6dd51c05ce674594c62454054579984e6dd51c091555bfb4c62454067dc2ffae5dd51c07fea69d14c62454019598d80e5dd51c0a1b4dc3e50624540bf0754a4e7dd51c000a370e2506245403c9c65bbe7dd51c078352f3d50624540d1fc7b3ae8dd51c0a1e2ee62506245406072480fe8dd51c05387269a516245402f5e3d38e9dd51c0f4da11f35162454041c92e62e9dd51c0d1f0c1c6506245405e807d74eadd51c0cb47f71851624540",-71.4673102625,42.76804244375)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-11,0,-5,7,0,7.0); s.roof_hip(-11,0,-5,7,7.0,9.2,4.0,over=0.45)
    s.walls(0,5,-7,4,0,11.0); s.roof_hip(0,5,-7,4,11.0,12.8,2.2,over=0.55)
    s.walls(5,14,-6,8,0,7.5); s.roof_gable(5,14,-6,8,7.5,10.0,axis='v',over=0.45)

    F=((-11,-5),(14,-5))
    for u in (-9,-6.5,-4,-1.5):
        s.win(((-11,-6.8),(0,-6.8)),(u+11)/11,1.5,0.7,3.3,'arch')
        s.win(((-11,-5),(0,-5)),(u+11)/11,0.9,4.1,6.3,'arch')
    s.win(((0,-7),(5,-7)),0.5,1.4,0.4,3.6,'arch'); s.win(((0,-7),(5,-7)),0.5,1.0,4.4,6.8,'arch')
    s.win(((0,-7),(5,-7)),0.32,0.75,8.4,10.5,'arch'); s.win(((0,-7),(5,-7)),0.68,0.75,8.4,10.5,'arch')
    s.win(((5,-6),(14,-6)),0.5,1.7,0.9,3.5,'arch'); s.win(((5,-6),(14,-6)),0.5,1.15,4.0,6.9,'arch')
    for v in (-3,0.5,4):
        s.win(((14,-6),(14,8)),(v+6)/14,0.95,1.0,3.4,'arch'); s.win(((14,-6),(14,8)),(v+6)/14,0.95,4.2,6.5,'arch')
        s.win(((-11,7),(-11,-5)),(7-v)/12,0.9,1.0,3.3); s.win(((-11,7),(-11,-5)),(7-v)/12,0.9,4.1,6.3)

    for u in (-10.5,-8,-5.5,-3,-0.5): s.column(u,-6.8,0.3,3.7,0.13)
    s.box(-11,0,-7.1,-5,3.7,4.0,mat='trim'); s.brackets(((-11,-7.1),(0,-7.1)),3.7,n=11)
    for u in (0.7,4.3): s.column(u,-8.0,0.3,3.9,0.16)
    s.box(0.2,4.8,-8.3,-7,3.9,4.2,mat='trim')
    s.box(7.2,11.8,-7.0,-6,3.75,4.0,mat='trim'); s.rail(((7.2,-6.95),(11.8,-6.95)),4.0,4.85,n=13)
    s.band(-11,14,-7,8,6.7,7.15,mat='trim',off=0.12)
    s.band(0,5,-7,4,10.55,11.0,mat='trim',off=0.16); s.brackets(((0,-7.5),(5,-7.5)),10.55,n=6)
    for u,v in [(-8,2),(-2,4),(8,5),(12,2)]: s.chimney(u,v,7.5,10.6,0.75,mat='accent')
    s.steps(((0,-7),(5,-7)),0.5,w=2.0,top=0.4,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.5m/total 12.8m from nomination form + photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
