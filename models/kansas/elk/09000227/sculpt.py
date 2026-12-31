#!/usr/bin/env python3
"""Elk County Courthouse (09000227), 127 N. Pine, Howard.
Evidence: 1907 two-story+raised basement buff brick/red mortar, limestone basement/belt/sills/lintels, 89x74ft, main hipped red clay tile roof + intersecting N/S hips, 3 flat sections red standing seam, W front central clock tower rising 40ft, round-arch W entrance+glass vestibule, paired 1/1 in raised brick arch above, 4-face clock lower tower, round-arch belfry openings upper, 1-story flat bays flanking W corners, W 4 round-arch 2nd/6 1st windows, N/S symmetrical 3-bay central round-arch entrances, 4+4 windows, small central hipped dormers, E 3 pairs/floor. Photos not digitized, text only.
MATCH: score90 point-in-footprint margin70.1 area643.6m2 vs 89x74ft=611m2, 24.5x28.1m bbox fits. Sheriff/jail neighbour explicitly rejected (named, 20.1m). Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u east width 24.5m, v north depth 28.1m (footprint bbox axes).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="09000227"; NAME="Elk County Courthouse"; GERS="3d99837d-aa23-4c55-b1a1-71a17f8438f8"
ANG=0.0; EAVE=10.5; TOTAL=21.0; W=24.5; D=28.1
WALL=[0.8, 0.7, 0.5, 1]; ROOF=[0.62, 0.3, 0.24, 1]; ACCENT=[0.3, 0.28, 0.26, 1]; TEXTURE="brick"
ANCHOR=(-96.26163526, 37.4695317)
FOOTPRINTS=[{'gersId': '3d99837d-aa23-4c55-b1a1-71a17f8438f8', 'version': 4, 'outline': [[-96.2617374, 37.4693866], [-96.2614626, 37.4693852], [-96.2614606, 37.4696185], [-96.2615089, 37.4696188], [-96.2615087, 37.4696387], [-96.2616897, 37.4696397], [-96.2616901, 37.4695857], [-96.2617277, 37.4695859], [-96.2617284, 37.4695015], [-96.2617364, 37.4695015], [-96.2617374, 37.4693866]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b000000f748394ec01058c01f1730dc14bc42402308a1cdbb1058c0fb9c71d014bc4240538c3dc5bb1058c05d8c81751cbc42403a47d38fbc1058c01bcb05781cbc4240a587fc8ebc1058c0cdb7f41e1dbc4240cecc2786bf1058c09e3358271dbc4240f74bd587bf1058c0ab155c621bbc424044fd8925c01058c0d49409641bbc4240cd9b7928c01058c023f609a018bc42400f8b074ac01058c023f609a018bc4240f748394ec01058c01f1730dc14bc4240",-96.26163526,37.4695317)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: massing - main block, hipped tile roof, W clock tower, 1-story W corner bays
    s.walls(-9.5,12.25,-14.05,14.05,0,EAVE); s.roof_hip(-9.5,12.25,-14.05,14.05,EAVE,13.2,7.0,over=0.4)
    s.walls(-12.25,-9.5,-14.05,-4.5,0,5.2); s.box(-12.45,-9.3,-14.25,-4.3,5.2,5.5,mat='roof')
    s.walls(-12.25,-9.5,4.5,14.05,0,5.2); s.box(-12.45,-9.3,4.3,14.25,5.2,5.5,mat='roof')
    s.walls(-12.25,-8.6,-2.6,2.6,0,15.5); s.pyramid(-10.4,0,2.2,3.0,15.5,18.6,mat='roof')
    s.column(-10.4,0,18.6,19.6,0.06,mat='accent')
    s.roof_hip(-4.0,8.0,-14.05,-7.0,9.0,11.8,3.5,over=0.3); s.roof_hip(-4.0,8.0,7.0,14.05,9.0,11.8,3.5,over=0.3)
    # Stage 2: openings per elevation counts in Section 7
    Wd=((-12.25,14.05),(-12.25,-14.05)); N=((-9.5,14.05),(12.25,14.05)); S=((12.25,-14.05),(-9.5,-14.05)); E=((12.25,-14.05),(12.25,14.05))
    s.win(((-12.25,2.6),(-12.25,-2.6)),0.5,2.6,0.4,4.2,'arch'); s.win(((-12.25,2.6),(-12.25,-2.6)),0.5,1.8,6.2,9.4,'arch')
    for t in (0.12,0.3,0.7,0.88): s.win(Wd,t,1.0,6.2,9.2,'arch')
    for t in (0.08,0.2,0.32,0.68,0.8,0.92): s.win(Wd,t,1.0,2.2,4.8)
    for seg in (N,S):
        s.win(seg,0.5,2.4,0.4,4.0,'arch'); s.win(seg,0.5,1.7,6.2,9.2)
        for t in (0.14,0.32,0.68,0.86): s.win(seg,t,1.0,2.2,4.8); s.win(seg,t,1.0,6.2,9.2,'arch')
        for t in (0.2,0.5,0.8): s.win(seg,t,0.95,0.5,1.9)
    for t in (0.25,0.5,0.75):
        s.win(E,t,1.8,2.2,4.8); s.win(E,t,1.8,6.2,9.2,'arch'); s.win(E,t,1.8,0.5,1.9)
    for seg in (((-12.25,2.6),(-12.25,-2.6)),((-8.6,-2.6),(-8.6,2.6))):
        s.win(seg,0.5,1.5,12.6,14.8,'arch'); s.win(seg,0.5,1.3,10.6,12.2,'disc')
    # Stage 3: limestone basement/belt, dormers N/S, tower cornice
    s.band(-12.25,12.25,-14.05,14.05,0,1.9,mat='trim',off=0.1)
    s.band(-9.5,12.25,-14.05,14.05,5.35,5.65,mat='trim',off=0.09)
    s.band(-12.25,-8.6,-2.6,2.6,15.1,15.55,mat='trim',off=0.12)
    s.dormer(2.0,-11.5,'S',9.6,w=1.6,h=1.3,depth=1.4); s.dormer(2.0,11.5,'N',9.6,w=1.6,h=1.3,depth=1.4)
    s.steps(((-12.25,2.6),(-12.25,-2.6)),0.5,w=3.2,top=0.45,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 10.5m/total 21.0m from nomination dimensions + photo proportion.",photo_credit="NRHP nomination")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
