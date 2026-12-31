#!/usr/bin/env python3
"""Hotel Bell (13000395), 505 Barnes, Alva.
Evidence: Section 7 read; Photos PDF not digitized (placeholder), Text-embedded colour photos viewed. Six-storey dark-red facing-brick Hotel Bell core 42x67ft, flat concrete roof, Classical Revival three-part north/east elevations: base with cast-stone footing/belt, 3 entrances + 3 plate store windows north, shaft floors 2-5 with 6 bays north / 3 bays east of 1/1 wood windows, sixth-storey cap with cast-stone shield/badge ornaments, dentil course and cast-stone parapet coping, south/west utility-brick checkerboard over concrete frame (6 bays S, 3 W floors 3-6), small penthouse by south parapet, steel flagpole, chimney shaft on south wall. Removed 1971 south annex not modelled.
MATCH: score 90 point-in-footprint area 997m2 merged with adjacent south/west buildings; documented 12.8x20.4m core modelled at north end of outline, merged mass excluded, identity_held. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0deg, u -10.0..10.0m, v 4.5..17.0m (F=+v face, Bk=-v, Lf=-u, Rt=+u).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="13000395"; NAME='Hotel Bell'; GERS="c4c41ccb-54bf-4dcc-a241-cb08675cd92d"
ANG=0; EAVE=19.0; TOTAL=20.2
U0=-10.0; U1=10.0; V0=4.5; V1=17.0
WALL=[0.42, 0.2, 0.15, 1]; ROOF=[0.3, 0.29, 0.28, 1]; ACCENT=[0.15, 0.19, 0.24, 1]; TEXTURE="brick"
ANCHOR=(-98.66595555,36.80527000)
FOOTPRINTS=[{'gersId': 'c4c41ccb-54bf-4dcc-a241-cb08675cd92d', 'version': 1, 'outline': [[-98.6658312, 36.8053939], [-98.6658304, 36.8054229], [-98.6660762, 36.8054256], [-98.6660794, 36.805346], [-98.6660822, 36.8050153], [-98.6658339, 36.8050163], [-98.6658312, 36.8053939]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000032a77fa9caa58c0ee72b62517674240b02b1cf79caa58c08979fb181867424037e911fea0aa58c03baea12f1867424084e27d0ba1aa58c072fbe59315674240a85c3c17a1aa58c0cb23c9bd0a6742405c44ca059daa58c09b9f2cc60a674240032a77fa9caa58c0ee72b62517674240",-98.66595555,36.80527000)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.box(U0,U1,V0,V1,EAVE,EAVE+0.25,mat='roof')  # flat roof
    s.box(-4,4,5.0,9.0,19.0,21.2,mat='wall')  # penthouse by south parapet
    # Stage 2: openings/features
    # Stage 5 fix: six-storey bay rhythm all elevations, entrances, cap shields, dark glass
    for z in (4.35,7.35,10.35,13.35):
        for i in range(6):
            s.win(F,(i+0.5)/6,1.1,z,z+1.85); s.win(Bk,(i+0.5)/6,1.1,z,z+1.85)
        for i in range(3):
            s.win(Rt,(i+0.5)/3,1.1,z,z+1.85); s.win(Lf,(i+0.5)/3,1.1,z,z+1.85)
    for i in range(6): s.win(F,(i+0.5)/6,1.0,16.95,18.55)
    for i in range(3): s.win(Rt,(i+0.5)/3,1.0,16.95,18.55)
    for t in (0.12,0.46,0.80): s.win(F,t,1.5,0.15,3.55,'door')  # 3 north entrances
    for t in (0.18,0.5,0.82): s.win(Rt,t,2.2,0.4,3.55)
    for t in (0.17,0.5,0.83): s.win(F,t,0.85,17.55,18.4,'disc',mat='trim')  # cast-stone shields
    for t in (0.33,0.67): s.win(Rt,t,0.85,17.55,18.4,'disc',mat='trim')
    s.brackets(F,18.7,n=14); s.brackets(Rt,18.7,n=9)  # dentil course
    # Stage 3: materials/refinement
    for t in (0.29,0.63,0.93): s.win(F,t,2.2,0.4,3.6)  # 3 plate store windows N
    s.band(U0,U1,V0,V1,3.9,4.25,mat='trim',off=0.10); s.band(U0,U1,V0,V1,16.55,16.9,mat='trim',off=0.10)
    s.band(U0,U1,V0,V1,18.85,19.35,mat='trim',off=0.12)  # dentil/parapet coping
    s.column(0,13,19.0,24.5,0.06,mat='trim')  # roof flagpole
    s.chimney(7,V0+0.4,12,21.5,0.9)  # south chimney shaft
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 19.0m/total 20.2m from nomination form + photo proportion.",photo_credit="NRHP nomination Text/Photos PDF (cache-ok4-3)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
