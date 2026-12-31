#!/usr/bin/env python3
"""Shell Oil Co. (85002073), 425 S. 16th Ave., Phoenix.
Evidence: 1-story Period Revival/Spanish Mission glazed buff-brick office/warehouse 120x30ft, gable red mission-tile roof, 1/1 wood double-hung, eave extended into awning entry. Text+Photos read/viewed; photo long gable range, chimney at gable (fireplace evidence not in form - chimney modelled from photo only, flagged).
MATCH: GERS d0da396a-53bd-4b8c-b231-65c94dec1eaf v2 score 16.6 dist 23.4m area 426.6m2. REASSIGNMENT: rejected nearest 56m2 6x9.5m station fragment 7.7m; chose 426m2 39.4x11.6m at 23.4m converging documented 36.6x9.1m; identity_held reassignment. Anchor=footprint ring vertex-mean, never NRHP point. Frame u=east v=north (Phoenix grid), rects explicit below within footprint bbox.
No procedural generator; explicit dimensions/features from evidence."""
import sys
from pathlib import Path
REF="85002073"; NAME='Shell Oil Co.'; GERS="d0da396a-53bd-4b8c-b231-65c94dec1eaf"
EAVE=4.6; TOTAL=8.0
WALL=[0.8, 0.68, 0.5, 1]; ROOF=[0.62, 0.3, 0.2, 1]; ACCENT=[0.14,0.18,0.22,1]; TEXTURE="brick"
ANCHOR=(-112.09314175,33.44292765)
FOOTPRINTS=[{'gersId': 'd0da396a-53bd-4b8c-b231-65c94dec1eaf', 'version': 2, 'outline': [[-112.093353, 33.4428745], [-112.0929292, 33.4428812], [-112.0929372, 33.4429797], [-112.0933476, 33.4429752], [-112.093353, 33.4428745]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000f17edc7ef9055cc0bedd921cb0b84040fbb5508df2055cc0b201c754b0b840403ca5deaef2055cc05d250e8fb3b840403f4a3668f9055cc033784e69b3b84040f17edc7ef9055cc0bedd921cb0b84040",-112.09314175,33.44292765)
T,_th=uv_transform(0)
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.8)
    s.B.c=[0.00,0.60]
    s.seg((-19.5, 5.4),(-17.875, 5.4),0,4.6)
    s.seg((-17.875, 5.4),(-16.25, 5.4),0,4.6)
    s.seg((-16.25, 5.4),(-14.625, 5.4),0,4.6)
    s.seg((-14.625, 5.4),(-13.0, 5.4),0,4.6)
    s.seg((-13.0, 5.4),(-11.375, 5.4),0,4.6)
    s.seg((-11.375, 5.4),(-9.75, 5.4),0,4.6)
    s.seg((-9.75, 5.4),(-8.125, 5.4),0,4.6)
    s.seg((-8.125, 5.4),(-6.5, 5.4),0,4.6)
    s.seg((-6.5, 5.4),(-4.875, 5.4),0,4.6)
    s.seg((-4.875, 5.4),(-3.25, 5.4),0,4.6)
    s.seg((-3.25, 5.4),(-1.625, 5.4),0,4.6)
    s.seg((-1.625, 5.4),(0.0, 5.4),0,4.6)
    s.seg((0.0, 5.4),(1.625, 5.4),0,4.6)
    s.seg((1.625, 5.4),(3.25, 5.4),0,4.6)
    s.seg((3.25, 5.4),(4.875, 5.4),0,4.6)
    s.seg((4.875, 5.4),(6.5, 5.4),0,4.6)
    s.seg((6.5, 5.4),(8.125, 5.4),0,4.6)
    s.seg((8.125, 5.4),(9.75, 5.4),0,4.6)
    s.seg((9.75, 5.4),(11.375, 5.4),0,4.6)
    s.seg((11.375, 5.4),(13.0, 5.4),0,4.6)
    s.seg((13.0, 5.4),(14.625, 5.4),0,4.6)
    s.seg((14.625, 5.4),(16.25, 5.4),0,4.6)
    s.seg((16.25, 5.4),(17.875, 5.4),0,4.6)
    s.seg((17.875, 5.4),(19.5, 5.4),0,4.6)
    s.seg((19.5, -4.2),(17.875, -4.2),0,4.6)
    s.seg((17.875, -4.2),(16.25, -4.2),0,4.6)
    s.seg((16.25, -4.2),(14.625, -4.2),0,4.6)
    s.seg((14.625, -4.2),(13.0, -4.2),0,4.6)
    s.seg((13.0, -4.2),(11.375, -4.2),0,4.6)
    s.seg((11.375, -4.2),(9.75, -4.2),0,4.6)
    s.seg((9.75, -4.2),(8.125, -4.2),0,4.6)
    s.seg((8.125, -4.2),(6.5, -4.2),0,4.6)
    s.seg((6.5, -4.2),(4.875, -4.2),0,4.6)
    s.seg((4.875, -4.2),(3.25, -4.2),0,4.6)
    s.seg((3.25, -4.2),(1.625, -4.2),0,4.6)
    s.seg((1.625, -4.2),(0.0, -4.2),0,4.6)
    s.seg((0.0, -4.2),(-1.625, -4.2),0,4.6)
    s.seg((-1.625, -4.2),(-3.25, -4.2),0,4.6)
    s.seg((-3.25, -4.2),(-4.875, -4.2),0,4.6)
    s.seg((-4.875, -4.2),(-6.5, -4.2),0,4.6)
    s.seg((-6.5, -4.2),(-8.125, -4.2),0,4.6)
    s.seg((-8.125, -4.2),(-9.75, -4.2),0,4.6)
    s.seg((-9.75, -4.2),(-11.375, -4.2),0,4.6)
    s.seg((-11.375, -4.2),(-13.0, -4.2),0,4.6)
    s.seg((-13.0, -4.2),(-14.625, -4.2),0,4.6)
    s.seg((-14.625, -4.2),(-16.25, -4.2),0,4.6)
    s.seg((-16.25, -4.2),(-17.875, -4.2),0,4.6)
    s.seg((-17.875, -4.2),(-19.5, -4.2),0,4.6)
    s.seg((19.5, -4.2),(19.5, -2.5999999999999996),0,4.6)
    s.seg((19.5, -2.5999999999999996),(19.5, -0.9999999999999996),0,4.6)
    s.seg((19.5, -0.9999999999999996),(19.5, 0.6000000000000005),0,4.6)
    s.seg((19.5, 0.6000000000000005),(19.5, 2.200000000000001),0,4.6)
    s.seg((19.5, 2.200000000000001),(19.5, 3.8000000000000016),0,4.6)
    s.seg((19.5, 3.8000000000000016),(19.5, 5.400000000000001),0,4.6)
    s.seg((-19.5, 5.4),(-19.5, 3.8),0,4.6)
    s.seg((-19.5, 3.8),(-19.5, 2.1999999999999997),0,4.6)
    s.seg((-19.5, 2.1999999999999997),(-19.5, 0.5999999999999996),0,4.6)
    s.seg((-19.5, 0.5999999999999996),(-19.5, -1.0000000000000009),0,4.6)
    s.seg((-19.5, -1.0000000000000009),(-19.5, -2.6000000000000014),0,4.6)
    s.seg((-19.5, -2.6000000000000014),(-19.5, -4.200000000000001),0,4.6)
    s.roof_gable(-19.5,19.5,-4.2,5.4,4.6,7.2,axis='u',over=0.12)
    s.B.c=[0, 0.6]
    for t in (0.08, 0.19, 0.3, 0.41, 0.59, 0.7, 0.81, 0.92): s.win(((19.5, -4.2), (-19.5, -4.2)),t,0.9,1.15,3.45,'rect')  # 1/1 double-hung S, gap at central entry
    for t in (0.5,): s.win(((19.5, -4.2), (-19.5, -4.2)),t,1.0,0.25,3.55,'door')  # entry S under eave awning
    for t in (0.0833, 0.25, 0.4167, 0.5833, 0.75, 0.9167): s.win(((-19.5, 5.4), (19.5, 5.4)),t,0.9,1.15,3.45,'rect')
    for t in (0.5,): s.win(((19.5, -4.2), (19.5, 5.4)),t,0.9,1.15,3.45,'rect')
    for t in (0.5,): s.win(((-19.5, 5.4), (-19.5, -4.2)),t,0.9,1.15,3.45,'rect')
    for t in (0.4795, 0.5, 0.5205): s.win(((-19.5, 5.4), (19.5, 5.4)),t,0.73,0.35,3.4,'rect')  # warehouse loading opening N sub-panelled
    s.B.c=[0, 0.6]
    s.chimney(-17.5,0,5.8,8.0,0.8)  # photo chimney at W gable, flagged
    s.box(-4.2,4.2,-5.65,-4.2,3.68,3.9,mat='roof')  # eave extended into awning over entry S
    s.column(-3.9,-5.35,0,3.68,0.09); s.column(3.9,-5.35,0,3.68,0.09)  # awning posts
    s.brackets(((-4.2,-4.32),(4.2,-4.32)),3.68,n=7)  # awning brackets
    s.box(-19.6,19.6,0.35,0.85,7.08,7.32,mat='roof')  # red mission-tile ridge cap
    s.band(-19.5,19.5,-4.2,5.4,4.32,4.62,mat='trim',off=0.07)  # eave trim under mission tile
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.6m/total 8.0m from stories/form dimensions + photo proportion; Overture height 3.3025615215301514 noted not sole source.")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=6,wall_color_from_stage=6))
if __name__=="__main__":
    main()
