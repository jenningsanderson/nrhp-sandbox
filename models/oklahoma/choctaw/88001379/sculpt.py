#!/usr/bin/env python3
"""Hugo Public Library (88001379), E. Jefferson St., Hugo.
Evidence read/viewed: NPS nomination Text Section 7/description + Photos PDF (cache-ok3-2). 1936-37 WPA Hugo Public Library, single story irregular, greatest extent 53x75 ft, uncut uncoursed native stone, gabled roof with intersecting gables/valleys, metal casement windows singly and by twos, concrete sills/lintels, front entry gabled porch on uncut-stone columns, exterior chimney on west wall. Photo viewed: L-shaped stone building, cross gable, stone chimney at end.
MATCH: Score 39.4 dist 0.6 m area 506 m2; armory footprint is the 1468 m2 neighbour east, not this. Bbox 33x17 m exceeds 53x75 ft extent, likely merged addition; identity confident, footprint oversize flagged.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 87.4deg, u -18.9..14.3 m, v -9.7..7.4 m; F=+v Bk=-v Lf=-u Rt=+u.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="88001379"; NAME="Hugo Public Library"; GERS="8dbc65fa-5445-4bf3-9e1d-8a80e70728ae"
ANG=87.44; EAVE=3.6; TOTAL=6.2; W=33.2; D=17.1
U0=-18.85; U1=14.31; V0=-9.68; V1=7.38
WALL=[0.5, 0.42, 0.35, 1]; ROOF=[0.3, 0.28, 0.27, 1]; ACCENT=[0.88, 0.85, 0.78, 1]; TEXTURE="stone"
ANCHOR=(-95.51094975,34.00851027)
FOOTPRINTS=[
 {'gersId': '8dbc65fa-5445-4bf3-9e1d-8a80e70728ae', 'version': 4, 'outline': [[-95.5110033, 34.008455], [-95.5110094, 34.0083418], [-95.5108541, 34.0083361], [-95.5108397, 34.0086046], [-95.5109189, 34.0086075], [-95.5109172, 34.0086386], [-95.5110227, 34.0086425], [-95.5110327, 34.0084561], [-95.5110033, 34.008455]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000090000007a692f47b4e057c06c3eae0d15014140b63cc560b4e057c04a18175811014140c32165d5b1e057c02770462811014140e73fff98b1e057c02ecc9df419014140219a2fe5b2e057c00a80f10c1a014140b03d0edeb2e057c0da3dd4111b014140df008e98b4e057c0876d8b321b014140f16b7fc2b4e057c0d179e816150141407a692f47b4e057c06c3eae0d15014140",-95.51094975,34.00851027)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
def build():
    # Stage 5 fix: constrained to documented 53x75 ft extent (merged addition
    # excluded), intersecting gables legible, openings on wall planes, paired
    # casements with concrete sill/lintel bands, gabled stone porch.
    s=UVSculptor(PTS,T,_th)
    s.walls(-18.85,4.0,-2.0,6.0,0,3.6)
    s.roof_gable(-18.85,4.0,-2.0,6.0,3.6,6.2,axis='u',over=0.35)
    s.walls(-4.0,4.0,-9.68,6.0,0,3.6)
    s.roof_gable(-4.0,4.0,-9.68,6.0,3.6,5.9,axis='v',over=0.35)
    F1=((-18.85,6.0),(4.0,6.0)); B1=((-4.0,-2.0),(-18.85,-2.0))
    B2=((4.0,-9.68),(-4.0,-9.68)); Lf1=((-18.85,6.0),(-18.85,-2.0))
    Rt1=((4.0,-2.0),(4.0,6.0)); Rt2=((4.0,-9.68),(4.0,-2.0))
    for t in (0.12,0.3,0.48,0.66,0.84): s.win(F1,t,1.15,1.15,2.85)
    for t in (0.18,0.26,0.58,0.66): s.win(B1,t,0.8,1.15,2.85)
    for t in (0.25,0.5,0.75): s.win(B2,t,1.05,1.15,2.85); s.win(Rt2,t,1.05,1.15,2.85)
    s.win(Lf1,0.5,1.0,1.15,2.85); s.win(Rt1,0.78,1.0,1.15,2.85)
    s.win(Rt1,0.32,1.5,0.15,2.9,'door')
    s.band(-18.85,4.0,-2.0,6.0,1.0,1.15,mat='trim',off=0.08)
    s.band(-18.85,4.0,-2.0,6.0,2.85,3.0,mat='trim',off=0.08)
    s.band(-4.0,4.0,-9.68,6.0,1.0,1.15,mat='trim',off=0.08)
    s.band(-4.0,4.0,-9.68,6.0,2.85,3.0,mat='trim',off=0.08)
    s.box(4.0,6.6,-1.55,2.15,0,0.3,mat='trim')
    s.roof_gable(4.0,6.6,-1.55,2.15,2.95,3.95,axis='u',over=0.2)
    s.column(6.25,-1.2,0.3,2.95,0.26,mat='wall'); s.column(6.25,1.8,0.3,2.95,0.26,mat='wall')
    s.chimney(-18.1,2.0,3.2,6.7,1.15,mat='wall')
    s.steps(Rt1,0.32,w=2.2,top=0.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 6.2m from nomination description + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
