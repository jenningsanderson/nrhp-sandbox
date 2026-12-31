#!/usr/bin/env python3
"""Copeland & Tracht Service Station (85002054), 1702 W. Van Buren, Phoenix.
Evidence: 1935 1-story Streamlined Modern service station 25x16ft CMU/stucco, flat roof parapet, horizontal relief bands at parapet, rounded-corner steel/stucco canopy, central entry, 4-light steel awning storefront. Text not digitized; form in Photos PDF.
MATCH: GERS 62c22a99-bae7-4cbf-8bf3-880720d57504 v1 score 32.6 dist 7.4m area 53.2m2. assumptive nearest 7.4m <=25m Van Buren road, dims converge 9.7x5.6 vs 7.6x4.9ft-form; identity_held. Anchor=footprint ring vertex-mean, never NRHP point. Frame u=east v=north (Phoenix grid), rects explicit below within footprint bbox.
No procedural generator; explicit dimensions/features from evidence."""
import sys
from pathlib import Path
REF="85002054"; NAME='Copeland & Tracht Service Station'; GERS="62c22a99-bae7-4cbf-8bf3-880720d57504"
EAVE=3.9; TOTAL=4.0
WALL=[0.9, 0.88, 0.82, 1]; ROOF=[0.78, 0.76, 0.7, 1]; ACCENT=[0.14,0.18,0.22,1]; TEXTURE="stucco"
ANCHOR=(-112.09590885,33.45153510)
FOOTPRINTS=[{'gersId': '62c22a99-bae7-4cbf-8bf3-880720d57504', 'version': 1, 'outline': [[-112.0959604, 33.4515097], [-112.0958566, 33.4515106], [-112.0958573, 33.4515605], [-112.0959611, 33.4515596], [-112.0959604, 33.4515097]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000082ed163724065cc0d4a9e111cbb94040c586b88322065cc00f666e19cbb940404e25a88622065cc02cd505bcccb940400b8c063a24065cc0f11879b4ccb9404082ed163724065cc0d4a9e111cbb94040",-112.09590885,33.45153510)
T,_th=uv_transform(0)
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.8)
    s.B.c=[0.00,-0.45]
    s.seg((-4.7, 1.7),(-2.8200000000000003, 1.7),0,3.9)
    s.seg((-2.8200000000000003, 1.7),(-0.94, 1.7),0,3.9)
    s.seg((-0.94, 1.7),(0.9400000000000004, 1.7),0,3.9)
    s.seg((0.9400000000000004, 1.7),(2.8200000000000003, 1.7),0,3.9)
    s.seg((2.8200000000000003, 1.7),(4.7, 1.7),0,3.9)
    s.seg((4.7, -2.6),(2.8200000000000003, -2.6),0,3.9)
    s.seg((2.8200000000000003, -2.6),(0.94, -2.6),0,3.9)
    s.seg((0.94, -2.6),(-0.9400000000000004, -2.6),0,3.9)
    s.seg((-0.9400000000000004, -2.6),(-2.8200000000000003, -2.6),0,3.9)
    s.seg((-2.8200000000000003, -2.6),(-4.7, -2.6),0,3.9)
    s.seg((4.7, -2.6),(4.7, -0.4500000000000002),0,3.9)
    s.seg((4.7, -0.4500000000000002),(4.7, 1.6999999999999997),0,3.9)
    s.seg((-4.7, 1.7),(-4.7, -0.44999999999999996),0,3.9)
    s.seg((-4.7, -0.44999999999999996),(-4.7, -2.5999999999999996),0,3.9)
    s.box(-4.25,-1.42,-2.15,1.25,3.84,4.00,mat='roof')  # pale inset flat roof strip
    s.box(-1.42,1.42,-2.15,1.25,3.84,4.00,mat='roof')  # pale inset flat roof strip
    s.box(1.42,4.25,-2.15,1.25,3.84,4.00,mat='roof')  # pale inset flat roof strip
    s.band(-4.7,4.7,-2.6,1.7,3.48,3.9,mat='wall',off=0.07)  # parapet
    s.B.c=[0, -0.45]
    for t in (0.5,): s.win(((-4.7, 1.7), (4.7, 1.7)),t,1.0,0.25,2.85,'door')  # central entry N
    for t in (0.1695, 0.2705, 0.7295, 0.8305): s.win(((-4.7, 1.7), (4.7, 1.7)),t,0.88,0.7,2.85,'rect')  # 4-light steel storefront: 2 lights each side of entry
    for t in (0.5,): s.win(((4.7, -2.6), (4.7, 1.7)),t,0.95,1.1,2.6,'rect')
    for t in (0.5,): s.win(((-4.7, 1.7), (-4.7, -2.6)),t,0.95,1.1,2.6,'rect')
    for t in (0.3,): s.win(((4.7, -2.6), (-4.7, -2.6)),t,0.95,1.1,2.6,'rect')
    for t in (0.72,): s.win(((4.7, -2.6), (-4.7, -2.6)),t,1.0,0.25,2.6,'door')  # rear door
    s.B.c=[0, -0.45]
    s.band(-4.7,4.7,-2.6,1.7,3.18,3.34,mat='trim',off=0.09)  # horizontal relief band 1
    s.band(-4.7,4.7,-2.6,1.7,3.44,3.58,mat='trim',off=0.09)  # horizontal relief band 2
    s.band(-4.7,4.7,-2.6,1.7,3.7,3.9,mat='trim',off=0.07)  # parapet relief band
    s.box(-3.7,3.7,1.7,3.15,3.02,3.24,mat='trim')  # canopy slab N
    s.cyl(-3.7,2.42,0.73,3.02,3.24,mat='trim',seg=16); s.cyl(3.7,2.42,0.73,3.02,3.24,mat='trim',seg=16)  # rounded canopy corners
    s.column(-3.7,2.42,0,3.02,0.09); s.column(3.7,2.42,0,3.02,0.09)  # canopy columns at rounded corners
    s.box(-1.6,1.6,1.72,1.86,3.28,3.62,mat='accent')  # sign panel over central entry, clear of glazing
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.9m/total 4.0m from stories/form dimensions + photo proportion; Overture height 4.6 noted not sole source.")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=6,wall_color_from_stage=6))
if __name__=="__main__":
    main()
