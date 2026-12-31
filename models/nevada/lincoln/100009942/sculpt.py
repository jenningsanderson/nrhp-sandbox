#!/usr/bin/env python3
"""Gem Theater (100009942), Pioche, Nevada.
Evidence: 1937 Art Deco, 2-story reinforced concrete block/stucco, ~100x35 ft (30.5x10.7 m), rectangular NW-SE, flat low-slope roof, tall false-front parapet ~8 ft above roofline on west facade, stepped parapet east, recessed box office/entrances centre front, triangular steel/neon marquee across front with GEM letters + message boards (restored 2022, blue), small window centred above marquee, lower stucco/upper painted block. Substitute nomination text + Thompson Photo 1 (white facade, marquee) viewed; Mapillary: no panoramas within 250 m.
Match: cand0 score 115 point-in-footprint + name exact, 403.7 m2, 32.7x12.4 m uv; u=-36deg toward rear SE, front -u (NW), north/Thompson side +v. Adjacent Thompson footprint shares edge - no duplicate GERS.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -36 deg.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="100009942"; NAME='Gem Theater'; GERS="db3e835e-f8a0-4f8a-bb00-4de318e63d1f"
ANG=-36; EAVE=7.8; TOTAL=9.6
WALL=[0.9, 0.88, 0.82, 1]; ROOF=[0.35, 0.35, 0.36, 1]; ACCENT=[0.15, 0.35, 0.55, 1]; TEXTURE="stucco"
ANCHOR=(-114.45100763999999,37.93001956)
FOOTPRINTS=[
 {'gersId': 'db3e835e-f8a0-4f8a-bb00-4de318e63d1f', 'version': 2, 'outline': [[-114.4511491, 37.9301559], [-114.4512322, 37.9300661], [-114.4509317, 37.9298933], [-114.4508486, 37.9299832], [-114.4508766, 37.9299993], [-114.4511491, 37.9301559]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000006000000ab8779a0df9c5cc03a5739590ff74240bd7905fde09c5cc0234fed670cf74240b30ea210dc9c5cc0802260be06f74240a21c16b4da9c5cc02bea82b009f7424007e28629db9c5cc0c56691370af74240ab8779a0df9c5cc03a5739590ff74240",-114.45100763999999,37.93001956)
T,_th=uv_transform(ANG)
def massing(s):
    s.walls(-15,15,-5.6,5.6,0,7.0); s.box(-15.2,15.2,-5.8,5.8,7.0,7.35,mat='roof')
    s.box(-15.6,-14.8,-5.8,5.8,7.0,9.6,mat='wall'); s.box(14.8,15.4,-5.8,5.8,7.0,8.4,mat='wall')
def openings(s):
    s.win(((-15,5.6),(-15,-5.6)),0.5,3.4,0.1,3.2,'door')
    s.win(((-15,5.6),(-15,-5.6)),0.18,1.1,0.1,2.6,'door'); s.win(((-15,5.6),(-15,-5.6)),0.82,1.1,0.1,2.6,'door')
    s.win(((-15,5.6),(-15,-5.6)),0.5,1.0,5.6,6.7)
    for u in (-8,0,8): s.win(((-15,-5.6),(15,-5.6)),(u+15)/30,1.0,4.6,6.2)
    s.win(((15,-5.6),(15,5.6)),0.5,1.0,3.4,4.8)
def refine(s):
    s.box(-17.6,-15.0,-5.4,5.4,3.35,4.15,mat='accent')
    s.box(-17.7,-17.5,-1.6,1.6,4.15,5.5,mat='accent')
    s.band(-15,15,-5.6,5.6,6.75,7.0,mat='accent',off=0.06)
    s.box(-15.7,-15.55,-5.8,5.8,9.35,9.6,mat='accent')
def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.8/parapet 9.6 m: 2-story + 8 ft false-front parapet per substitute nomination.',photo_credit='Substitute nomination (Nevada museums) + Thompson Opera House Photo 1; NPS not digitized')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
