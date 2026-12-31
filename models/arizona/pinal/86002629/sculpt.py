#!/usr/bin/env python3
"""Huffman, Dr. George, House (86002629), 507 E. Butte St., Florence.
Evidence read/viewed: c.1919 Craftsman Bungalow, inventory form in Photos PDF (Text not digitized): 1.5 story, 50x40 ft, adobe with stucco, gable roof asbestos shingles, exposed rafters, wood casements, central glazed entry, veranda with cobblestone base and four cobblestone piers, stone foundation; wide stairs to second floor. Photo: broad low roof, wide front dormer, full veranda on cobblestone piers.
MATCH: chosen GERS score 39.5 dist 0.5m area 521m2 margin 15.5 over next candidate; awaiting judge; footprint 521m2 far exceeds 50x40ft (186m2) - merged ML footprint (clinic/garage/additions), modelled on outline, footprintProblem likely merged/too-big.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 89.2deg, modelled extent 29.1x18.9m, front -v.
Openings are placed on modelled sub-rectangle walls, never on a bounding box.
Stage 5 fix (az4-3): shrank merged 521 m2 outline to documented 50x40 ft bungalow, wide grouped-casement dormer, cobblestone-pier veranda, dense regular casements. Awaiting re-judge; held flags in README retained where identity/footprint remain in doubt.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="86002629"; NAME="Huffman, Dr. George, House"; GERS="5a124253-9a6f-48b9-a01b-82d377098106"
ANG=89.21; EAVE=3.4; TOTAL=5.8; W=15.2; D=12.2
WALL=[0.86, 0.78, 0.64, 1]; ROOF=[0.45, 0.42, 0.4, 1]; ACCENT=[0.20, 0.24, 0.22, 1]; TEXTURE="stucco"
ANCHOR=(-111.3828475,33.0309227)
FOOTPRINTS=[
 {'gersId': '5a124253-9a6f-48b9-a01b-82d377098106', 'version': 4, 'outline': [[-111.3827504, 33.0310895], [-111.3829529, 33.0310918], [-111.3829569, 33.0308513], [-111.3828348, 33.0308499], [-111.3828351, 33.0308274], [-111.3827547, 33.0308265], [-111.3827504, 33.0310895]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000fba188fb7ed85bc0dfdfa0bdfa834040235ae14c82d85bc03e16ecd0fa834040c351a85d82d85bc0014576eff28340405371885d80d85bc0ddcab7e3f2834040b290ca5e80d85bc00d69f926f2834040fbb8910d7fd85bc0d2ac6c1ff2834040fba188fb7ed85bc0dfdfa0bdfa834040",-111.3828475,33.0309227)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 5 fix: documented 50x40 ft (15.2x12.2 m) bungalow centred on
    # anchor, not the 521 m2 merged clinic/garage outline. Front -v.
    s.walls(-7.6,7.6,-6.1,6.1,0,EAVE)
    s.roof_hip(-7.6,7.6,-6.1,6.1,EAVE,TOTAL,inset=4.6,over=0.65)  # broad low roof, exposed-rafter overhang
    s.brackets(((-7.6,-6.1),(7.6,-6.1)),3.35,n=16)
    # wide front dormer with grouped casements
    s.walls(-3.6,3.6,-5.9,-2.9,3.55,5.05,sides='EW'); s.seg((-3.6,-5.9),(3.6,-5.9),3.55,5.05)
    s.roof_gable(-3.6,3.6,-5.9,-2.9,5.05,5.95,axis='v',over=0.3)
    for t in (0.16,0.38,0.62,0.84): s.win(((-3.6,-5.9),(3.6,-5.9)),t,1.15,3.8,4.95)
    # dense regular wood casements; central glazed entry
    for t in (0.1,0.27,0.73,0.9): s.win(((-7.6,-6.1),(7.6,-6.1)),t,1.25,1.0,2.85)
    s.win(((-7.6,-6.1),(7.6,-6.1)),0.5,1.35,0.15,2.85,'door')
    for t in (0.12,0.32,0.52,0.72,0.9): s.win(((-7.6,6.1),(7.6,6.1)),t,1.2,1.0,2.85)
    for t in (0.16,0.38,0.62,0.84):
        s.win(((-7.6,-6.1),(-7.6,6.1)),t,1.2,1.0,2.85)
        s.win(((7.6,-6.1),(7.6,6.1)),t,1.2,1.0,2.85)
    # full veranda: cobblestone base + four cobblestone piers
    s.box(-7.6,7.6,-8.5,-6.1,0,0.4,mat='trim')
    s.box(-7.6,7.6,-8.5,-8.15,0.4,0.95,mat='wall')  # cobblestone veranda base
    for u in (-7.0,-2.35,2.35,7.0): s.box(u-0.42,u+0.42,-8.55,-7.75,0.4,2.95,mat='wall')
    s.roof_shed_v(-7.75,7.75,-8.65,-6.0,2.95,3.4,over=0.12)
    s.steps(((-7.6,-8.5),(7.6,-8.5)),0.5,w=2.4,top=0.4,n=2)
    s.chimney(4.6,2.2,4.6,6.3,0.7)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.4m/total 6.0m from nomination form, photo proportion and Overture height 4.679610252380371.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
