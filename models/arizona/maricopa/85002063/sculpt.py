#!/usr/bin/env python3
"""Knights of Pythias Building (85002063), 829 N. 1st Ave., Phoenix.
Evidence: 2-story Spanish Colonial Revival brick hall/stores 50x130ft, gable shingle roof, paned 2nd-floor windows recessed sides with quoins/pilasters front, recessed entry, 2 storefront bays + S entry, cast stone/KofP emblem over S door. Text+Photos read/viewed; photo 3 upper window groups, arched ground openings.
MATCH: GERS 233d983e-6b43-47ec-955d-23e24cb07de0 v1 score 90.0 dist 0.0m area 331.6m2. footprint 26.8x12.4 vs form 15.2 wide x39.6 deep; front W short side, depth truncated/merged flagged. Anchor=footprint ring vertex-mean, never NRHP point. Frame u=east v=north (Phoenix grid), rects explicit below within footprint bbox.
No procedural generator; explicit dimensions/features from evidence."""
import sys
from pathlib import Path
REF="85002063"; NAME='Knights of Pythias Building'; GERS="233d983e-6b43-47ec-955d-23e24cb07de0"
EAVE=8.4; TOTAL=9.7
WALL=[0.55, 0.32, 0.24, 1]; ROOF=[0.42, 0.38, 0.34, 1]; ACCENT=[0.14,0.18,0.22,1]; TEXTURE="brick"
ANCHOR=(-112.07480922,33.45758295)
FOOTPRINTS=[{'gersId': '233d983e-6b43-47ec-955d-23e24cb07de0', 'version': 1, 'outline': [[-112.0746655, 33.4576228], [-112.0749531, 33.4576228], [-112.0749531, 33.4576115], [-112.0749531, 33.4575106], [-112.0746655, 33.4575106], [-112.074665, 33.4576194], [-112.0746655, 33.4576228]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000ed28ce51c7045cc0b5f3476293ba4040f74e1608cc045cc0b5f3476293ba4040f74e1608cc045cc002637d0393ba4040f74e1608cc045cc0634914b58fba4040ed28ce51c7045cc0634914b58fba4040f949b54fc7045cc0f081c24593ba4040ed28ce51c7045cc0b5f3476293ba4040",-112.07480922,33.45758295)
T,_th=uv_transform(0)
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.8)
    s.B.c=[-0.05,-1.80]
    s.seg((-13.2, 4.2),(-11.556249999999999, 4.2),0,8.4)
    s.seg((-11.556249999999999, 4.2),(-9.9125, 4.2),0,8.4)
    s.seg((-9.9125, 4.2),(-8.26875, 4.2),0,8.4)
    s.seg((-8.26875, 4.2),(-6.625, 4.2),0,8.4)
    s.seg((-6.625, 4.2),(-4.981249999999999, 4.2),0,8.4)
    s.seg((-4.981249999999999, 4.2),(-3.3375000000000004, 4.2),0,8.4)
    s.seg((-3.3375000000000004, 4.2),(-1.6937500000000014, 4.2),0,8.4)
    s.seg((-1.6937500000000014, 4.2),(-0.05000000000000071, 4.2),0,8.4)
    s.seg((-0.05000000000000071, 4.2),(1.59375, 4.2),0,8.4)
    s.seg((1.59375, 4.2),(3.2375000000000007, 4.2),0,8.4)
    s.seg((3.2375000000000007, 4.2),(4.881249999999998, 4.2),0,8.4)
    s.seg((4.881249999999998, 4.2),(6.524999999999999, 4.2),0,8.4)
    s.seg((6.524999999999999, 4.2),(8.16875, 4.2),0,8.4)
    s.seg((8.16875, 4.2),(9.812499999999996, 4.2),0,8.4)
    s.seg((9.812499999999996, 4.2),(11.456249999999997, 4.2),0,8.4)
    s.seg((11.456249999999997, 4.2),(13.099999999999998, 4.2),0,8.4)
    s.seg((13.1, -7.8),(11.45625, -7.8),0,8.4)
    s.seg((11.45625, -7.8),(9.8125, -7.8),0,8.4)
    s.seg((9.8125, -7.8),(8.16875, -7.8),0,8.4)
    s.seg((8.16875, -7.8),(6.525, -7.8),0,8.4)
    s.seg((6.525, -7.8),(4.88125, -7.8),0,8.4)
    s.seg((4.88125, -7.8),(3.2375000000000007, -7.8),0,8.4)
    s.seg((3.2375000000000007, -7.8),(1.5937500000000018, -7.8),0,8.4)
    s.seg((1.5937500000000018, -7.8),(-0.049999999999998934, -7.8),0,8.4)
    s.seg((-0.049999999999998934, -7.8),(-1.6937499999999996, -7.8),0,8.4)
    s.seg((-1.6937499999999996, -7.8),(-3.3375000000000004, -7.8),0,8.4)
    s.seg((-3.3375000000000004, -7.8),(-4.9812499999999975, -7.8),0,8.4)
    s.seg((-4.9812499999999975, -7.8),(-6.624999999999998, -7.8),0,8.4)
    s.seg((-6.624999999999998, -7.8),(-8.268749999999999, -7.8),0,8.4)
    s.seg((-8.268749999999999, -7.8),(-9.912499999999996, -7.8),0,8.4)
    s.seg((-9.912499999999996, -7.8),(-11.556249999999997, -7.8),0,8.4)
    s.seg((-11.556249999999997, -7.8),(-13.199999999999998, -7.8),0,8.4)
    s.seg((13.1, -7.8),(13.1, -6.085714285714285),0,8.4)
    s.seg((13.1, -6.085714285714285),(13.1, -4.371428571428572),0,8.4)
    s.seg((13.1, -4.371428571428572),(13.1, -2.6571428571428566),0,8.4)
    s.seg((13.1, -2.6571428571428566),(13.1, -0.9428571428571431),0,8.4)
    s.seg((13.1, -0.9428571428571431),(13.1, 0.7714285714285714),0,8.4)
    s.seg((13.1, 0.7714285714285714),(13.1, 2.4857142857142867),0,8.4)
    s.seg((13.1, 2.4857142857142867),(13.1, 4.2),0,8.4)
    s.seg((-13.2, 4.2),(-13.2, 2.4857142857142858),0,8.4)
    s.seg((-13.2, 2.4857142857142858),(-13.2, 0.7714285714285718),0,8.4)
    s.seg((-13.2, 0.7714285714285718),(-13.2, -0.9428571428571431),0,8.4)
    s.seg((-13.2, -0.9428571428571431),(-13.2, -2.6571428571428566),0,8.4)
    s.seg((-13.2, -2.6571428571428566),(-13.2, -4.371428571428571),0,8.4)
    s.seg((-13.2, -4.371428571428571),(-13.2, -6.085714285714286),0,8.4)
    s.seg((-13.2, -6.085714285714286),(-13.2, -7.8),0,8.4)
    s.roof_gable(-13.2,13.1,-7.8,4.2,8.4,9.7,axis='u',over=0.12)  # shingle gable, muted grey-brown, lowered
    s.B.c=[-0.05, -1.8]
    for t in (0.1304, 0.2096, 0.4604, 0.5396, 0.7904, 0.8696): s.win(((-13.2, 4.2), (-13.2, -7.8)),t,0.88,5.1,7.6,'arch',mat='trim')  # 3 upper window groups W: arched surrounds
    for t in (0.13, 0.21, 0.46, 0.54, 0.79, 0.87): s.win(((-13.2, 4.2), (-13.2, -7.8)),t,0.82,5.25,7.45,'rect')  # paired paned windows in 3 groups
    for t in (0.1561, 0.22, 0.2839, 0.5561, 0.62, 0.6839): s.win(((-13.2, 4.2), (-13.2, -7.8)),t,0.697,0.55,3.9,'arch',mat='trim')  # arched ground bays W surrounds
    for t in (0.17, 0.27, 0.57, 0.67): s.win(((-13.2, 4.2), (-13.2, -7.8)),t,0.95,0.7,3.65,'arch')  # arched storefront sub-panels W
    for t in (0.88,): s.win(((-13.2, 4.2), (-13.2, -7.8)),t,1.0,0.25,3.5,'door')  # recessed S entry on W front
    for t in (0.125, 0.375, 0.625, 0.875): s.win(((-13.2, 4.2), (13.1, 4.2)),t,0.95,5.2,7.5,'rect')
    for t in (0.125, 0.375, 0.625, 0.875): s.win(((13.1, -7.8), (-13.2, -7.8)),t,0.95,5.2,7.5,'rect')
    for t in (0.25, 0.5, 0.75): s.win(((-13.2, 4.2), (13.1, 4.2)),t,1.0,0.8,3.5,'arch')
    for t in (0.25, 0.5, 0.75): s.win(((13.1, -7.8), (-13.2, -7.8)),t,1.0,0.8,3.5,'arch')
    for t in (0.3, 0.7): s.win(((13.1, -7.8), (13.1, 4.2)),t,0.95,5.2,7.5,'rect')
    for t in (0.5,): s.win(((13.1, -7.8), (13.1, 4.2)),t,1.0,0.25,3.2,'door')
    s.B.c=[-0.05, -1.8]
    s.band(-13.2,13.1,-7.8,4.2,7.88,8.4,mat='trim',off=0.08)  # cast-stone eave band
    s.band(-13.2,13.1,-7.8,4.2,4.25,4.6,mat='trim',off=0.07)  # cast-stone floor band
    for v in (-7.45,-3.9,0.1,3.85): s.box(-13.52,-13.14,v-0.34,v+0.34,0,8.4,mat='trim')  # W quoin pilasters between window groups
    for t in (0.5,): s.win(((-13.2, 4.2), (-13.2, -7.8)),t,0.95,6.35,7.3,'disc',mat='trim')  # KofP emblem disc W between upper groups
    s.box(-13.62,-13.2,-7.8,-6.2,3.62,3.8,mat='roof')  # entry canopy over S door
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.4m/total 10.2m from stories/form dimensions + photo proportion; Overture height 2.9 noted not sole source.")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=6,wall_color_from_stage=6))
if __name__=="__main__":
    main()
