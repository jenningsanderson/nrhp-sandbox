#!/usr/bin/env python3
"""Brown's Hall-Thompson's Opera House (84002074), Pioche, Nevada.
Evidence: 1873 Brown Hall/Thompson Opera House, 2-story wood-frame Victorian/Greek Revival temple form, gable end front (west), clapboard facade, wide entablature/boxed cornice/frieze, 4 openings each story front (3 tall double doors + stair door below, 4 shorter double doors above), former porch/balcony removed, board-and-batten sides with 3 double-hung windows each, small shed rear addition. Photo 1: pedimented gable, 4 bays, Gem Theater against south wall.
Match: cand0 score 44.4, name Thompson Opera House, 14.9 m, 251.6 m2, 29.6x8.6 m; u=144deg toward front NW (+u gable end), Gem side is -v (south). Gem cand rejected here (separate 1937 building).
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 144 deg.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="84002074"; NAME="Brown's Hall-Thompson's Opera House"; GERS="3ce79180-e84f-4e88-988d-c2847c37ec01"
ANG=144; EAVE=7.6; TOTAL=10.4
WALL=[0.9, 0.87, 0.8, 1]; ROOF=[0.38, 0.36, 0.34, 1]; ACCENT=[0.55, 0.5, 0.45, 1]; TEXTURE="clapboard"
ANCHOR=(-114.45098437499999,37.930108525)
FOOTPRINTS=[
 {'gersId': '3ce79180-e84f-4e88-988d-c2847c37ec01', 'version': 2, 'outline': [[-114.4508195, 37.9300613], [-114.4510923, 37.9302176], [-114.4511491, 37.9301559], [-114.4508766, 37.9299993], [-114.4508195, 37.9300613]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000008a39083ada9c5cc03b63a93f0cf742408efe3cb2de9c5cc0f114cd5e11f74240ab8779a0df9c5cc03a5739590ff7424007e28629db9c5cc0c56691370af742408a39083ada9c5cc03b63a93f0cf74240",-114.45098437499999,37.930108525)
T,_th=uv_transform(ANG)
def massing(s):
    s.walls(-13,13,-4.3,4.3,0,7.6); s.roof_gable(-13,13,-4.3,4.3,7.6,10.4,axis='u',over=0.35)
    s.walls(-15.5,-13,-3.4,3.4,0,3.4); s.roof_shed_u(-15.5,-13,-3.4,3.4,3.0,3.9,over=0.2)
def openings(s):
    for v in (-3.2,-1.1,1.1,3.2):
     s.win(((13,-4.3),(13,4.3)),(v+4.3)/8.6,1.35,0.15,3.5,'door')
     s.win(((13,-4.3),(13,4.3)),(v+4.3)/8.6,1.35,4.3,6.9,'door')
    for u in (-8,-2,4):
     s.win(((13,4.3),(-13,4.3)),(13-u)/26,1.05,4.4,6.8); s.win(((13,4.3),(-13,4.3)),(13-u)/26,1.05,1.4,3.6)
def refine(s):
    s.box(12.85,13.35,-4.6,4.6,7.15,7.85,mat='trim')
    s.band(-13,13,-4.3,4.3,3.85,4.1,mat='trim',off=0.06)
    s.win(((13,-4.3),(13,4.3)),0.5,0.7,8.6,9.4)
def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.6/ridge 10.4 m: 2-story temple-form hall, Photo 1 proportions.',photo_credit='NRHP nomination Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
