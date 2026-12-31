#!/usr/bin/env python3
"""Navajo County Courthouse (78000556), Courthouse Sq., Holbrook.
Evidence: Two-story local-brick courthouse, hipped roof, tower with belled pyramidal roof + arched openings, denticulated cornices, arched 2nd-floor windows, stone lintels/lugsills below, arched south entry with stone voussoirs, petrified-wood pedestals, rear brick additions. Photo looking NW viewed.
MATCH: score90 point-in-footprint area745.9 but bbox33.7x44.5m irregular = merged courthouse+additions/jail complex; main block modelled as subset within footprint, identity/footprint merged flagged. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 33.7m at 0deg, v depth 44.5m. No procedural generator; explicit dimensions from evidence."""
import math, sys
from pathlib import Path
REF="78000556"; NAME="Navajo County Courthouse"; GERS="50a7fd19-c522-4b79-b0c7-16670bcefc4b"
ANG=0; EAVE=7.6; TOTAL=10.6; W=33.7; D=44.5
WALL=[0.55, 0.3, 0.24, 1]; ROOF=[0.38, 0.34, 0.32, 1]; ACCENT=[0.92, 0.9, 0.85, 1]; TEXTURE="brick"
ANCHOR=(-110.15736683,34.90342548)
FOOTPRINTS=[{'gersId': '50a7fd19-c522-4b79-b0c7-16670bcefc4b', 'version': 3, 'outline': [[-110.1573567, 34.9032245], [-110.1572475, 34.9032123], [-110.1571871, 34.9035758], [-110.1575337, 34.9036146], [-110.1575567, 34.9034761], [-110.1573193, 34.9034496], [-110.1573567, 34.9032245]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000070000009d13d621128a5bc0153944dc9c7341402d78d157108a5bc027ecec759c73414099767b5a0f8a5bc0803a2f5fa873414025613a08158a5bc01498a9a4a97341400171b268158a5bc0db1bd71aa5734140e521f884118a5bc0caca8a3ca47341409d13d621128a5bc0153944dc9c734140",-110.15736683,34.90342548)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 5 fix: every opening/steps placed on the modelled main-block and
    # tower walls, not the merged-complex bbox frame; tower enlarged.
    s.walls(-11,11,-13,9,0,EAVE)
    s.roof_hip(-11,11,-13,9,EAVE,TOTAL,6.0,over=0.45)
    s.walls(-15,-9,-16.5,-10.5,0,11.0)  # tower SW
    s.pyramid(-12,-13.5,3.3,3.3,11.0,14.2)
    north=((-11,9),(11,9)); south=((11,-13),(-11,-13))
    west=((-11,-13),(-11,9)); east=((11,9),(11,-13))
    for t in (0.12,0.28,0.44,0.62,0.78,0.92):
     s.win(south,t,1.05,1.1,3.2); s.win(south,t,1.05,4.4,6.9,'arch')
     s.win(north,t,1.05,1.1,3.2); s.win(north,t,1.05,4.4,6.9,'arch')
    for t in (0.2,0.4,0.6,0.8):
     s.win(west,t,1.05,4.4,6.9,'arch'); s.win(east,t,1.05,4.4,6.9,'arch')
     s.win(east,t,1.05,1.1,3.2); s.win(west,t,1.05,1.1,3.2)
    s.win(south,0.53,1.8,0.2,3.6,'arch')  # arched south entry
    # tower arched openings on tower walls
    s.win(((-9,-16.5),(-15,-16.5)),0.5,1.3,7.8,10.2,'arch')
    s.win(((-15,-16.5),(-15,-10.5)),0.5,1.3,7.8,10.2,'arch')
    s.band(-11,11,-13,9,7.25,7.6,mat='trim',off=0.1)
    s.band(-15,-9,-16.5,-10.5,10.6,11.0,mat='trim',off=0.1)
    s.steps(south,0.53,w=3.4,top=0.7,n=4)
    s.box(-4.5,-3.7,-15.2,-14.4,0,1.5,mat='accent'); s.box(4.8,5.6,-15.2,-14.4,0,1.5,mat='accent')
    s.chimney(6,2,9.4,11.2,0.9)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.6m/total 10.6m from nomination form, photo proportion and footprint scale; Overture height not used as eave.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
