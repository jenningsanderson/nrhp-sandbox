#!/usr/bin/env python3
"""Sandpoint High School (99001277), 102 S. Euclid Ave., Sandpoint, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-2).
Three-story red brick Classical Revival high school 140x95ft, flat roof, terra cotta battlement parapet, cream terra cotta horizontal bands, entrance east with arched terra cotta surround and stair tower, rectangular and arched wood windows, gymnasium/auditorium stacked tallest on west. Photos: SE, NE, east stair tower and entry detail.
MATCH: Point-in-footprint score 90, area 1250m2 vs documented 42.7x29.0m=1238m2 exact scale convergence.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 92deg.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="99001277"; NAME='Sandpoint High School'; GERS="38faea7b-3343-4744-bdf8-ddb2444a435d"
ANG=92; EAVE=11.4; TOTAL=12.2
x0,x1,y0,y1=(-21.4, 21.4, -16, 13)
WALL=[0.55, 0.28, 0.2, 1]; ROOF=[0.3, 0.26, 0.24, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="brick"
ANCHOR=(-116.5546961,48.2726251625)
FOOTPRINTS=[
 {'gersId': '38faea7b-3343-4744-bdf8-ddb2444a435d', 'version': 2, 'outline': [[-116.5547363, 48.2727484], [-116.5548793, 48.2727455], [-116.554868, 48.272502], [-116.5547436, 48.2725046], [-116.55474, 48.2724277], [-116.554422, 48.2724343], [-116.5544401, 48.2728225], [-116.5547395, 48.2728163], [-116.5547363, 48.2727484]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000dc99aecc80235dc0a604696be92248408dae772483235dc0ca501553e9224840346612f582235dc01c0c7558e122484094ea4ceb80235dc03981446ee12248401d7233dc80235dc023032fe9de224840b58b69a67b235dc082678c20df224840d24554f27b235dc0758e01d9eb22484029931ada80235dc06a28ffa4eb224840dc99aecc80235dc0a604696be9224840",-116.5546961,48.2726251625)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th); s.B.c=tuple(T(0,-1))
    s.walls(x0,x1,y0,y1,0,EAVE)
    s.walls(-4.2,4.2,y0-1.8,y0,0,12.0)  # stair tower, outset
    s.band(x0,x1,y0,y1,EAVE-0.5,EAVE+0.25,mat='trim')
    s.roof_shed_v(x0+0.5,x1-0.5,y0+0.5,y1-0.5,EAVE-0.4,EAVE-0.1)
    s.walls(x0,x1,y1-9,y1,0,12.0)  # gym/auditorium stacked tallest on rear
    s.band(x0,x1,y1-9,y1,11.55,12.0,mat='trim')
    F=((-21.4,-16),(21.4,-16))
    # full east-facade bay rhythm either side of tower, arched top floor
    for h,kind in ((1.0,'rect'),(4.6,'rect'),(8.15,'arch')):
     for u in (-19,-15.2,-11.4,-7.6,7.6,11.4,15.2,19):
      s.win(F,(u+21.4)/42.8,1.7,h,h+2.65,kind)
    for u in (-17.1,-13.3,-9.5,-5.7,5.7,9.5,13.3,17.1):  # terra-cotta piers between bays
     s.box(u-0.28,u+0.28,y0-0.22,y0+0.05,0.6,11.0,mat='trim')
    for seg in (((-21.4,13),(-21.4,-16)),((21.4,-16),(21.4,13))):  # side elevations fenestrated
     for h,kind in ((1.2,'rect'),(4.8,'rect'),(8.3,'arch')):
      for t in (0.12,0.28,0.44,0.6,0.76,0.92): s.win(seg,t,1.6,h,h+2.5,kind)
    for h in (1.2,4.8,8.3):
     for t in (0.14,0.3,0.46,0.62,0.78,0.92): s.win(((21.4,13),(-21.4,13)),t,1.6,h,h+2.5)
    # arched entry + stair-tower windows + battlement parapet (front, sides, tower)
    s.win(((-4.2,-17.8),(4.2,-17.8)),0.5,3.0,0.2,4.3,'arch')
    for h in (5.0,8.3): s.win(((-4.2,-17.8),(4.2,-17.8)),0.5,1.5,h,h+2.5,'arch')
    for seg in (((-4.2,-17.8),(-4.2,-16)),((4.2,-16),(4.2,-17.8))):
     s.win(seg,0.5,0.9,5.2,7.4,'arch')
    for h in (3.95,7.55,11.0): s.band(x0,x1,y0,y1,h,h+0.35,mat='trim',off=0.1)  # cream terra-cotta bands
    for u in range(-20,22,4): s.box(u-0.75,u+0.75,y0-0.28,y0+0.28,EAVE+0.2,EAVE+0.8,mat='trim')
    for v in range(-14,14,4):
     s.box(x0-0.28,x0+0.28,v-0.75,v+0.75,EAVE+0.2,EAVE+0.8,mat='trim')
     s.box(x1-0.28,x1+0.28,v-0.75,v+0.75,EAVE+0.2,EAVE+0.8,mat='trim')
    for u in (-3.6,-1.2,1.2,3.6): s.box(u-0.6,u+0.6,-18.05,-17.55,12.0,12.2,mat='trim')
    s.steps(((-4.2,-17.8),(4.2,-17.8)),0.5,3.8,0.5,3)
    s.chimney(14,8,11.0,12.2,0.9)
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 11.4m/total 12.2m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
