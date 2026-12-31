#!/usr/bin/env python3
"""Hassayampa Hotel (79000429), 122 E. Gurley St, Prescott.
Evidence: 1927 Mission/Italian Renaissance Revival 3-story brick hotel, L plan with SE garden court, flat roof with mission-tile parapet slopes + moulded cornice, offset 4-story east tower with pyramidal tile roof on 4 brick columns, 1-story east extension, 2-story curvilinear-parapet balcony, porte-cochere, round-arch entries, Gurley storefront bays with medallions, uniform 3/3 windows, band courses. South/east photo viewed.
MATCH: score90 point-in-footprint, 1211.8m2 L plan matches text. identity confident: point-in-footprint. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0deg from east, explicit modelled-wall ranges in build(); openings on those walls.
No procedural generator; dimensions/features hand-specified from nomination+photos."""
import math, sys
from pathlib import Path
REF="79000429"; NAME="Hassayampa Hotel"; GERS="6afd46f9-ad94-4890-8b7a-f5ece56114b9"
ANG=0; EAVE=10.2; TOTAL=16.0
WALL=[0.52, 0.3, 0.24, 1]; ROOF=[0.62, 0.32, 0.22, 1]; ACCENT=[0.88, 0.8, 0.66, 1]; TEXTURE="brick"
ANCHOR=(-112.467709,34.54221184)
FOOTPRINTS=[{'gersId': '6afd46f9-ad94-4890-8b7a-f5ece56114b9', 'version': 2, 'outline': [[-112.4675217, 34.5422028], [-112.4675213, 34.5423351], [-112.4677874, 34.5423357], [-112.4677875, 34.542313], [-112.4679685, 34.5423134], [-112.4679696, 34.5420007], [-112.467652, 34.542], [-112.4676513, 34.5422031], [-112.4675217, 34.5422028]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000e7ea22e0eb1d5cc05ae6bee666454140bd6b75deeb1d5cc088fc8e3c6b454140c71e903af01d5cc0057a97416b454140917efb3af01d5cc00b992b836a454140b9c32632f31d5cc05e9786866a4541406ce1c336f31d5cc05e746847604541402d7aa702ee1d5cc04c37894160454140a4dbb7ffed1d5cc0192543e966454140e7ea22e0eb1d5cc05ae6bee666454140",-112.467709,34.54221184)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W_(seg,t,w,h0,h1,kind="rect"): s.win(seg,t,w,h0,h1,kind)
    # Stage 5 fix: enlarged offset east tower/belvedere; flat roof pale and inset,
    # mission tile only on parapet slopes/bands + moulded cornice.
    s.walls(-23.9,5.3,-23.4,11.2,0,EAVE); s.walls(-7.2,17.2,-1.0,13.7,0,EAVE)
    for (u0,u1,v0,v1) in ((-23.9,5.3,-23.4,11.2),(-7.2,17.2,-1.0,13.7)):
        s.box(u0+0.05,u1-0.05,v0+0.05,v1-0.05,EAVE,10.45,mat='trim')          # flat roof field
        s.band(u0,u1,v0,v1,10.2,10.95,mat='roof',off=0.16)                 # tiled parapet slope band
        s.band(u0+0.55,u1-0.55,v0+0.55,v1-0.55,10.45,10.8,mat='roof',off=0.05)
        s.band(u0,u1,v0,v1,9.55,9.85,mat='trim',off=0.2)                   # moulded cornice
        s.band(u0,u1,v0,v1,9.85,10.2,mat='trim',off=0.11)
        s.band(u0,u1,v0,v1,3.9,4.25,mat='trim',off=0.09)
    # enlarged 4-storey east tower, proud of east wall, open belvedere on columns
    s.walls(12.3,17.7,1.1,7.9,0,13.0)
    s.band(12.3,17.7,1.1,7.9,10.2,10.55,mat='trim',off=0.14)
    s.band(12.3,17.7,1.1,7.9,12.65,13.0,mat='trim',off=0.14)
    for u,v in ((12.8,1.6),(17.2,1.6),(12.8,7.4),(17.2,7.4)): s.column(u,v,13.0,14.35,0.34,mat='wall')
    s.rail(((17.2,1.6),(17.2,7.4)),13.0,13.85,n=9)
    s.rail(((12.8,7.4),(17.2,7.4)),13.0,13.85,n=7); s.rail(((12.8,1.6),(17.2,1.6)),13.0,13.85,n=7)
    s.pyramid(15.0,4.5,3.25,3.95,14.35,16.0)
    s.walls(17.2,19.0,-1.0,4.0,0,3.6); s.box(17.2,19.1,-1.1,4.1,3.6,3.9,mat='roof')
    s.box(15.5,18.6,4.2,7.2,3.9,7.2,mat='wall')
    s.box(5.3,15.0,-3.2,-1.0,3.4,3.7,mat='roof')
    for u in (6.0,9.0,12.0,14.6): s.column(u,-3.0,0,3.4,0.22,mat='wall')
    S=((5.3,-23.4),(-23.9,-23.4)); E=((17.2,-1.0),(17.2,13.7)); N=((-23.9,11.2),(-7.2,11.2)); W=((-23.9,11.2),(-23.9,-23.4))
    TE=((17.7,1.1),(17.7,7.9)); TN=((12.3,7.9),(17.7,7.9)); TS=((17.7,1.1),(12.3,1.1))
    for t in (0.12,0.28,0.44,0.60,0.76,0.90): W_(S,t,2.6,0.4,3.4)
    W_(S,0.18,1.8,0.2,3.6,'arch')
    for t in (0.08,0.20,0.32,0.44,0.56,0.68,0.80,0.92):
     W_(S,t,1.0,4.6,6.4); W_(S,t,1.0,7.8,9.6); W_(W,t,1.0,4.6,6.4); W_(W,t,1.0,7.8,9.6)
    for t in (0.15,0.85): W_(E,t,1.0,4.6,6.4); W_(E,t,1.0,7.8,9.6); W_(E,t,1.1,0.8,3.0)
    W_(E,0.55,1.6,0.2,3.4,'arch')
    for t in (0.3,0.7):
        for h0,h1 in ((4.6,6.4),(7.8,9.6),(11.0,12.5)): W_(TE,t,1.1,h0,h1)
        W_(TN,t,1.0,11.0,12.5); W_(TS,t,1.0,11.0,12.5)
    W_(TE,0.5,1.3,0.4,3.2,'arch')
    for t in (0.25,0.55,0.85): W_(N,t,1.0,4.6,6.4); W_(N,t,1.0,7.8,9.6)
    # medallions between floors, clear of upper window band
    for t in (0.14,0.30,0.46,0.62,0.78,0.90): W_(S,t,0.75,6.75,7.5,'disc')
    s.box(18.55,18.75,4.2,7.2,6.7,7.35,mat='trim'); s.rail(((18.6,4.2),(18.6,7.2)),7.2,8.0,n=6)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 10.2m/total 16.0m from nomination storeys/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
