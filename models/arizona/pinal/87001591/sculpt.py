#!/usr/bin/env python3
"""Manjarres House (87001591), 203 Silver St., Florence.
Evidence read/viewed: Sonoran/Late Transitional adobe house c.1864/1890s, inventory form in Photos PDF + Section 7 style discussion: 1 story, 30x20 ft, adobe stucco, hip roof metal sheathing (pitched roof added c.1931 over flat roof), exposed rafters, wood double-hung windows, central wood-panel entry, porch enclosed, stone foundation. Photo: low hip roof, plain stucco, central door. Inventory address 703 Silver vs NRIS 203 Silver - opposite Lorona house at 704.
MATCH: chosen GERS score 35.3 dist 4.7m area 72m2 margin 9.3 over next candidate; awaiting judge; address discrepancy 703 (inventory) vs 203 (NRIS) flagged.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 89.6deg, modelled extent 8.8x8.2m, front -u.
Openings are placed on modelled sub-rectangle walls, never on a bounding box.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="87001591"; NAME="Manjarres House"; GERS="9bd96889-d60c-4e2a-9772-35ad2fc9f533"
ANG=89.57; EAVE=3.2; TOTAL=4.8; W=8.8; D=8.2
WALL=[0.85, 0.76, 0.62, 1]; ROOF=[0.6, 0.62, 0.62, 1]; ACCENT=[0.36, 0.28, 0.2, 1]; TEXTURE="stucco"
ANCHOR=(-111.3810581,33.0348728)
FOOTPRINTS=[
 {'gersId': '9bd96889-d60c-4e2a-9772-35ad2fc9f533', 'version': 4, 'outline': [[-111.3810135, 33.0349119], [-111.381102, 33.0349124], [-111.3811027, 33.0348337], [-111.3810141, 33.0348332], [-111.3810135, 33.0349119]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000006875728662d85bc0e05e3efe778440402c9ca4f963d85bc0c91c700278844040b53a94fc63d85bc03b26416e7584404027b4f68862d85bc053680f6a758440406875728662d85bc0e05e3efe77844040",-111.3810581,33.0348728)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-4.4,4.4,-4.1,4.1,0,EAVE); s.roof_hip(-4.4,4.4,-4.1,4.1,EAVE,TOTAL,inset=3.2,over=0.45)
    # Stage 2: openings/features
    s.win(((-4.4,4.1),(-4.4,-4.1)),0.5,1.1,0.1,2.6,'door')
    for t in (0.16,0.84): s.win(((-4.4,4.1),(-4.4,-4.1)),t,0.9,1.0,2.55)
    for t in (0.3,0.7): s.win(((-4.4,-4.1),(4.4,-4.1)),t,0.9,1.0,2.55); s.win(((4.4,4.1),(-4.4,4.1)),t,0.9,1.0,2.55)
    s.win(((4.4,-4.1),(4.4,4.1)),0.5,0.9,1.0,2.55)
    # Stage 3: materials/refinement
    s.brackets(((-4.4,4.1),(-4.4,-4.1)),3.15,n=7)
    s.band(-4.4,4.4,-4.1,4.1,0,0.4,mat='accent',off=0.05)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.2m/total 4.8m from nomination form, photo proportion and Overture height 3.4.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
