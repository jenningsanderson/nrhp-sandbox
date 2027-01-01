#!/usr/bin/env python3
"""Wagoner Armory (94000490), 509 E. Cherokee St., Wagoner.
Evidence: Text+photo: 1935-37 WPA single-story native sandstone armory 129x140ft, randomly laid rusticated sandstone beaded mortar limestone parapet, south administrative front central complex portal crenelations pediment pilasters arched entry eagle/National Guard Armory carving (lettering not modelled), grouped steel hopper windows, drill hall barrel roof behind, pediment piers ends. Photo viewed.
MATCH: point-in-footprint score90; extents 38.9x43.3m match 129x140ft. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0deg, modelled 38.9x42.7m at centre (0.74,2.43), front S, eave 6.8m total 9.0m.
Gaps: drill hall barrel roof approximated raised rear block. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="94000490"; NAME='Wagoner Armory'; GERS="994a777e-3cf7-4971-ae42-b36591ce6d1d"
ANG=0; EAVE=6.8; TOTAL=9.0; W=38.9; D=42.7; CU=0.74; CV=2.43
WALL=[0.58, 0.52, 0.44, 1]; ROOF=[0.45, 0.46, 0.48, 1]; ACCENT=[0.82, 0.78, 0.68, 1]; TEXTURE="stone"
ANCHOR=(-95.371256,35.959899)
FOOTPRINTS=[{'gersId': '994a777e-3cf7-4971-ae42-b36591ce6d1d', 'version': 4, 'outline': [[-95.3714661, 35.9598873], [-95.3714135, 35.9598849], [-95.3714239, 35.9597359], [-95.3711147, 35.9597218], [-95.3711043, 35.9598709], [-95.3710454, 35.9598682], [-95.3710293, 35.9601003], [-95.37145, 35.9601194], [-95.3714661, 35.9598873]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000a7c4bf19c6d757c041ac4896ddfa4140bff2203dc5d757c04db62682ddfa4140fadcbf68c5d757c008a63fa0d8fa414027e4de57c0d757c00e21f829d8fa4140ebf93f2cc0d757c0e8f0b50cddfa414033953435bfd757c036bc0ff6dcfa4140e656adf1bed757c09db00e91e4fa4140598638d6c5d757c0a9a04731e5fa4140a7c4bf19c6d757c041ac4896ddfa4140",-95.371256,35.959899)
T,_th=uv_transform(ANG)
F=((20.189999999999998, -18.92), (-18.71, -18.92)); Bk=((-18.71, 23.78), (20.189999999999998, 23.78)); Lf=((20.189999999999998, -18.92), (20.189999999999998, 23.78)); Rt=((-18.71, 23.78), (-18.71, -18.92))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing/roof
    s.walls(-18.71,20.19,-18.92,23.78,0,6.8)
    s.box(-18.71,20.19,-18.92,23.78,6.8,7.08,mat='roof')  # flat roof/parapet cap
    s.box(-3.15,4.63,-20.52,-18.92,0,8.60,mat='wall')  # central portal block
    s.box(-15.71,17.19,2.43,21.78,6.8,9.00,mat='roof')  # drill-hall barrel roof approx
    for t in (0.08, 0.22, 0.36, 0.64, 0.78, 0.92): s.win(F,t,1.3,0.95,3.15,'rect')
    for t in (0.08, 0.22, 0.36, 0.5, 0.64, 0.78, 0.92): s.win(Bk,t,1.3,0.95,3.15,'rect')
    for t in (0.08, 0.248, 0.416, 0.584, 0.752, 0.92): s.win(Lf,t,1.3,0.95,3.15,'rect'); s.win(Rt,t,1.3,0.95,3.15,'rect')
    s.win(F,0.5,1.6,0.15,2.75,'door')  # main entry
    s.win(((20.189999999999998, -18.92), (-18.71, -18.92)),0.5,1.7,0.2,3.0,'arch')  # arched portal entry
    s.win(((20.189999999999998, -18.92), (-18.71, -18.92)),0.5,1.0,7.20,8.10,'disc')  # medallion/eagle plaque
    s.box(-18.66,-17.76,-18.87,-17.97,6.80,7.80,mat='wall')  # parapet turret/pier
    s.cone(-18.21,-18.42,0.62,7.80,8.70,seg=8)
    s.box(19.24,20.14,-18.87,-17.97,6.80,7.80,mat='wall')  # parapet turret/pier
    s.cone(19.69,-18.42,0.62,7.80,8.70,seg=8)
    s.box(-18.66,-17.76,22.83,23.73,6.80,7.80,mat='wall')  # parapet turret/pier
    s.cone(-18.21,23.28,0.62,7.80,8.70,seg=8)
    s.box(19.24,20.14,22.83,23.73,6.80,7.80,mat='wall')  # parapet turret/pier
    s.cone(19.69,23.28,0.62,7.80,8.70,seg=8)
    s.band(-18.71,20.19,-18.92,23.78,6.30,6.62,mat='trim',off=0.08)
    s.steps(((20.189999999999998, -18.92), (-18.71, -18.92)),0.5,w=2.6,top=0.65,n=4)
    s.column(0.74,-23.57,0,11.0,0.06,mat='accent')  # flagpole
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.8m/total 9.0m from nomination form, story count and photo proportion; see docstring.",photo_credit="NRHP nomination Photos PDF (see README evidence label)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
