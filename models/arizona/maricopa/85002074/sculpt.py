#!/usr/bin/env python3
"""Storage Warehouse (85002074), 429 W. Jackson, Phoenix.
Evidence: 3-story Neo-Classical Revival cast-concrete/stucco warehouse, flat built-up roof pediment front parapet sides, Greek Temple front 4 pilasters bracketed parapet, 15/25-light steel awning windows, recessed entry, 2 buildings. Text+Photos read/viewed.
MATCH: GERS 19fcc916-7c14-44e8-8d42-7fe7c29fd28a v1 score 105.5 dist 0.0m area 370.9m2. point-in complex Icehouse footprints; modelled chosen 18x21m temple-front block, adjoining building not modelled, identity_held complex. Anchor=footprint ring vertex-mean, never NRHP point. Frame u=east v=north (Phoenix grid), rects explicit below within footprint bbox.
No procedural generator; explicit dimensions/features from evidence."""
import sys
from pathlib import Path
REF="85002074"; NAME='Storage Warehouse'; GERS="19fcc916-7c14-44e8-8d42-7fe7c29fd28a"
EAVE=12.0; TOTAL=14.3
WALL=[0.85, 0.78, 0.66, 1]; ROOF=[0.78, 0.76, 0.7, 1]; ACCENT=[0.14,0.18,0.22,1]; TEXTURE="ashlar"
ANCHOR=(-112.07944204,33.44463474)
FOOTPRINTS=[{'gersId': '19fcc916-7c14-44e8-8d42-7fe7c29fd28a', 'version': 1, 'outline': [[-112.0795049, 33.4446325], [-112.0795053, 33.4445631], [-112.0795041, 33.4445348], [-112.0793129, 33.4445375], [-112.0793163, 33.4447253], [-112.0794429, 33.4447252], [-112.0795079, 33.4447248], [-112.0795049, 33.4446325]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000008000000cb57b89b16055cc08e1ebfb7e9b84040f4d6659d16055cc013c19371e7b8404077595d9816055cc08af72d84e6b84040a9e9697613055cc03d2cd49ae6b840408ba2ac8413055cc0169a35c2ecb840409059ac9715055cc081da5ec1ecb8404083914da816055cc02edc03beecb84040cb57b89b16055cc08e1ebfb7e9b84040",-112.07944204,33.44463474)
T,_th=uv_transform(0)
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.8)
    s.B.c=[3.05,-0.40]
    s.seg((-5.7, 9.8),(-3.95, 9.8),0,12.0)
    s.seg((-3.95, 9.8),(-2.2, 9.8),0,12.0)
    s.seg((-2.2, 9.8),(-0.4500000000000002, 9.8),0,12.0)
    s.seg((-0.4500000000000002, 9.8),(1.2999999999999998, 9.8),0,12.0)
    s.seg((1.2999999999999998, 9.8),(3.05, 9.8),0,12.0)
    s.seg((3.05, 9.8),(4.8, 9.8),0,12.0)
    s.seg((4.8, 9.8),(6.55, 9.8),0,12.0)
    s.seg((6.55, 9.8),(8.3, 9.8),0,12.0)
    s.seg((8.3, 9.8),(10.05, 9.8),0,12.0)
    s.seg((10.05, 9.8),(11.8, 9.8),0,12.0)
    s.seg((11.8, -10.6),(10.05, -10.6),0,12.0)
    s.seg((10.05, -10.6),(8.3, -10.6),0,12.0)
    s.seg((8.3, -10.6),(6.550000000000001, -10.6),0,12.0)
    s.seg((6.550000000000001, -10.6),(4.800000000000001, -10.6),0,12.0)
    s.seg((4.800000000000001, -10.6),(3.0500000000000007, -10.6),0,12.0)
    s.seg((3.0500000000000007, -10.6),(1.3000000000000007, -10.6),0,12.0)
    s.seg((1.3000000000000007, -10.6),(-0.4499999999999993, -10.6),0,12.0)
    s.seg((-0.4499999999999993, -10.6),(-2.1999999999999993, -10.6),0,12.0)
    s.seg((-2.1999999999999993, -10.6),(-3.9499999999999993, -10.6),0,12.0)
    s.seg((-3.9499999999999993, -10.6),(-5.699999999999999, -10.6),0,12.0)
    s.seg((11.8, -10.6),(11.8, -8.9),0,12.0)
    s.seg((11.8, -8.9),(11.8, -7.199999999999999),0,12.0)
    s.seg((11.8, -7.199999999999999),(11.8, -5.5),0,12.0)
    s.seg((11.8, -5.5),(11.8, -3.8),0,12.0)
    s.seg((11.8, -3.8),(11.8, -2.0999999999999996),0,12.0)
    s.seg((11.8, -2.0999999999999996),(11.8, -0.40000000000000036),0,12.0)
    s.seg((11.8, -0.40000000000000036),(11.8, 1.299999999999999),0,12.0)
    s.seg((11.8, 1.299999999999999),(11.8, 3.0),0,12.0)
    s.seg((11.8, 3.0),(11.8, 4.699999999999999),0,12.0)
    s.seg((11.8, 4.699999999999999),(11.8, 6.4),0,12.0)
    s.seg((11.8, 6.4),(11.8, 8.1),0,12.0)
    s.seg((11.8, 8.1),(11.8, 9.799999999999999),0,12.0)
    s.seg((-5.7, 9.8),(-5.7, 8.100000000000001),0,12.0)
    s.seg((-5.7, 8.100000000000001),(-5.7, 6.4),0,12.0)
    s.seg((-5.7, 6.4),(-5.7, 4.700000000000001),0,12.0)
    s.seg((-5.7, 4.700000000000001),(-5.7, 3.000000000000001),0,12.0)
    s.seg((-5.7, 3.000000000000001),(-5.7, 1.3000000000000007),0,12.0)
    s.seg((-5.7, 1.3000000000000007),(-5.7, -0.3999999999999986),0,12.0)
    s.seg((-5.7, -0.3999999999999986),(-5.7, -2.099999999999998),0,12.0)
    s.seg((-5.7, -2.099999999999998),(-5.7, -3.799999999999999),0,12.0)
    s.seg((-5.7, -3.799999999999999),(-5.7, -5.499999999999998),0,12.0)
    s.seg((-5.7, -5.499999999999998),(-5.7, -7.199999999999999),0,12.0)
    s.seg((-5.7, -7.199999999999999),(-5.7, -8.899999999999999),0,12.0)
    s.seg((-5.7, -8.899999999999999),(-5.7, -10.599999999999998),0,12.0)
    s.box(-5.25,-1.93,-10.15,9.35,11.94,12.10,mat='roof')  # pale inset flat roof strip
    s.box(-1.93,1.39,-10.15,9.35,11.94,12.10,mat='roof')  # pale inset flat roof strip
    s.box(1.39,4.71,-10.15,9.35,11.94,12.10,mat='roof')  # pale inset flat roof strip
    s.box(4.71,8.03,-10.15,9.35,11.94,12.10,mat='roof')  # pale inset flat roof strip
    s.box(8.03,11.35,-10.15,9.35,11.94,12.10,mat='roof')  # pale inset flat roof strip
    s.band(-5.7,11.8,-10.6,9.8,11.58,12.0,mat='wall',off=0.07)  # parapet
    s.B.c=[3.05, -0.4]
    for t in (0.2392, 0.2808, 0.7292, 0.7708): s.win(((-5.7, 9.8), (-5.7, -10.6)),t,0.78,0.8,4.1,'rect')  # W ground windows between pilasters, sub-panelled
    for t in (0.26, 0.505, 0.75): s.win(((-5.7, 9.8), (-5.7, -10.6)),t,1.0,5.2,8.0,'rect')  # W upper windows between pilasters
    for t in (0.26, 0.505, 0.75): s.win(((-5.7, 9.8), (-5.7, -10.6)),t,1.0,8.8,11.1,'rect')
    for t in (0.505,): s.win(((-5.7, 9.8), (-5.7, -10.6)),t,1.05,0.25,3.9,'door')  # recessed entry W centre bay
    for t in (0.1, 0.3, 0.5, 0.7, 0.9): s.win(((-5.7, 9.8), (11.8, 9.8)),t,1.0,5.2,8.0,'rect')
    for t in (0.1, 0.3, 0.5, 0.7, 0.9): s.win(((-5.7, 9.8), (11.8, 9.8)),t,1.0,8.8,11.1,'rect')
    for t in (0.1667, 0.5, 0.8333): s.win(((-5.7, 9.8), (11.8, 9.8)),t,1.0,0.8,4.0,'rect')
    for t in (0.1, 0.3, 0.5, 0.7, 0.9): s.win(((11.8, -10.6), (-5.7, -10.6)),t,1.0,5.2,8.0,'rect')
    for t in (0.1, 0.3, 0.5, 0.7, 0.9): s.win(((11.8, -10.6), (-5.7, -10.6)),t,1.0,8.8,11.1,'rect')
    for t in (0.1667, 0.5, 0.8333): s.win(((11.8, -10.6), (-5.7, -10.6)),t,1.0,0.8,4.0,'rect')
    for t in (0.125, 0.375, 0.625, 0.875): s.win(((11.8, -10.6), (11.8, 9.8)),t,1.0,5.2,8.0,'rect')
    for t in (0.125, 0.375, 0.625, 0.875): s.win(((11.8, -10.6), (11.8, 9.8)),t,1.0,8.8,11.1,'rect')
    for t in (0.5,): s.win(((11.8, -10.6), (11.8, 9.8)),t,1.0,0.25,3.6,'door')
    s.B.c=[3.05, -0.4]
    for v in (-8,-3,2,7): s.box(-6.22,-5.58,v-0.58,v+0.58,0,11.25,mat='trim')  # 4 Greek temple pilasters W, stronger projection
    for v in (-8,-3,2,7): s.box(-6.34,-5.5,v-0.72,v+0.72,10.75,11.25,mat='trim')  # pilaster capitals
    for v in (-8,-3,2,7): s.box(-6.34,-5.5,v-0.72,v+0.72,0,0.55,mat='trim')  # pilaster bases
    s.box(-6.3,-5.55,-10.6,9.8,11.25,12.05,mat='trim')  # temple entablature W
    s.brackets(((-6.32,9.8),(-6.32,-10.6)),11.25,n=16)  # bracketed parapet W
    s.pyramid(-5.95,-0.4,0.42,10.2,12.05,14.3,mat='trim')  # strong triangular pediment W
    s.band(-5.7,11.8,-10.6,9.8,11.42,12.0,mat='trim',off=0.08)  # parapet band sides/rear
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 12.0m/total 13.8m from stories/form dimensions + photo proportion; Overture height 12.3 noted not sole source.")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=6,wall_color_from_stage=6))
if __name__=="__main__":
    main()
