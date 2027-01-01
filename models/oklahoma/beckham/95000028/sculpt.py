#!/usr/bin/env python3
"""Magnolia Service Station (95000028), Jct. of Elm St. and US 66, SW corner, Texola.
Evidence read/viewed: c.1930 Magnolia Service Station, vernacular house-style, small rectangular box ornamental cast-stone concrete block rock-faced pattern, front centred paneled wood door flanked by double-hung wood windows (right boarded), large plywood canopy over office and pump island supported by two round metal pipes, west side single window+door, attached east one-story single-bay clapboard garage wood garage door + fixed window east elevation, asphalt roof. Photo looking SE viewed: deep flat canopy with sign parapet band.
MATCH: score 35.1, dist 4.9m, area 133.9m2, 14.1x9.5m incl. garage/canopy; identity confident.
Frame: u at 0.0deg from east, u -7.04..7.04m, v -4.75..4.75m about footprint ring vertex-mean anchor; never NRHP point.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="95000028"; NAME="Magnolia Service Station"; GERS="bca4540c-758f-48c5-a753-370888d05303"
ANG=0.0; EAVE=3.55; TOTAL=4.45; U0=-7.04; U1=7.04; V0=-4.75; V1=4.75; W=U1-U0; D=V1-V0
WALL=[0.82, 0.78, 0.7, 1]; ROOF=[0.55, 0.5, 0.44, 1]; ACCENT=[0.3, 0.28, 0.25, 1]; TEXTURE="stone"
ANCHOR=(-99.99184915,35.2189492)
FOOTPRINTS=[
 {'gersId': 'bca4540c-758f-48c5-a753-370888d05303', 'version': 1, 'outline': [[-99.9917717, 35.2189922], [-99.9919266, 35.2189922], [-99.9919266, 35.2189062], [-99.9917717, 35.2189062], [-99.9917717, 35.2189922]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000004b26023079ff58c0208ab8ef079c414014c2b4b97bff58c0208ab8ef079c414014c2b4b97bff58c021f24c1e059c41404b26023079ff58c021f24c1e059c41404b26023079ff58c0208ab8ef079c4140",-99.99184915,35.2189492)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U0+8.6,V0+1.2,V1,0,EAVE)
    s.walls(U0+8.6,U1,V0+1.8,V1-0.4,0,3.05)
    s.box(U0,U1,V0+1.0,V1,EAVE-0.16,EAVE,mat='roof')
    # Stage 2: openings/features
    s.win(Bk,0.30,1.15,0.1,2.55,'door')
    s.win(Bk,0.16,1.0,1.0,2.45); s.win(Bk,0.44,1.0,1.0,2.45)
    s.win(((U0+8.6,V0+1.79),(U1,V0+1.79)),0.5,2.75,0.05,2.55,'door')
    s.win(Lf,0.62,1.0,1.0,2.45); s.win(Lf,0.34,1.05,0.1,2.5,'door')
    s.win(Rt,0.5,0.95,1.15,2.35)
    # Stage 3: materials/refinement
    s.box(U0-0.25,U0+8.9,V0-2.55,V0+1.35,3.28,3.62,mat='trim')
    s.box(U0-0.25,U0+8.9,V0-2.62,V0-2.48,3.62,4.42,mat='wall')
    for uu in (U0+0.75,U0+7.9): s.column(uu,V0-2.25,0,3.28,0.09,mat='accent')
    s.band(U0,U0+8.6,V0+1.2,V1,3.30,3.55,mat='trim',off=0.07)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.55m/total 4.45m from nomination dimensions/storeys + photo proportion; Overture height not used as truth.",photo_credit="NRHP nomination Text/Photos PDF (cache-ok4-0)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
