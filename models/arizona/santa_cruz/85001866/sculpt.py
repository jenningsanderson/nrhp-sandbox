#!/usr/bin/env python3
"""Nogales High School (85001866), 209 Plum, Nogales.
Evidence: NPS nomination Text (Section 7/form) read + Photos PDF viewed, cache-az2-1. 1917 Nogales High School, 2.5 stories 150x70ft, Second Renaissance Revival brick/stucco, flat built-up roof, attic + ornamental metal cornice, steel awning windows, central portico triple door, tufa ashlar foundation, art-stone cartouches/brick tablets; photo long 2-story facade.
MATCH: GERS 94a162c2-93ad-4f1d-94d2-0b03995a2867 v1 score 90.0 dist 0.0m area 1124.0m2 margin 74.5; ['point-in-footprint', 'dist 0.0m']. Anchor=footprint ring vertex-mean, never NRHP point [-110.94114306899996, 31.340281997000034].
Frame: u front width 44m at 63.5deg, v depth 21m, front +v, centre offset (0,0). No generator; explicit dimensions."""
import math, sys
from pathlib import Path
REF="85001866"; NAME='Nogales High School'; GERS="94a162c2-93ad-4f1d-94d2-0b03995a2867"
ANG=63.5; EAVE=9.5; TOTAL=10.2; W=44; D=21; CU=0; CV=0
WALL=[0.78, 0.68, 0.58, 1]; ROOF=[0.45, 0.44, 0.45, 1]; ACCENT=[0.3, 0.28, 0.26, 1]; TEXTURE="brick"
ANCHOR=(-110.94113619,31.34021759)
FOOTPRINTS=[{'gersId': '94a162c2-93ad-4f1d-94d2-0b03995a2867', 'version': 1, 'outline': [[-110.9409373, 31.3403626], [-110.9411651, 31.340459], [-110.9412027, 31.3403941], [-110.9412173, 31.3404003], [-110.9413681, 31.3401405], [-110.9413534, 31.3401344], [-110.9413814, 31.3400862], [-110.9411536, 31.3399898], [-110.941108, 31.3400685], [-110.9411222, 31.3400745], [-110.9410849, 31.3401388], [-110.9410744, 31.3401343], [-110.9410164, 31.3402344], [-110.9410337, 31.3402417], [-110.9409908, 31.3403156], [-110.9409697, 31.3403067], [-110.9409373, 31.3403626]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000110000008ac5145138bc5bc012c8db0022573f40be288b0c3cbc5bc0fda02e5228573f400bda3faa3cbc5bc05940571124573f407c7b7ce73cbc5bc0700c5c7924573f40dabffc5f3fbc5bc08b8ba37213573f409ebe54223fbc5bc09d3e4c0c13573f400384c5973fbc5bc027d2a2e30f573f40d0204fdc3bbc5bc03df94f9209573f4041800c1d3bbc5bc058e6adba0e573f4088a29b583bbc5bc01cb4571f0f573f409b1029bc3abc5bc0c6191e5613573f4095c61e903abc5bc073bf9e0a13573f40fabfd99c39bc5bc064f9049a19573f40c57b69e539bc5bc0463c7e141a573f408ff5793139bc5bc0915154ec1e573f40b901fad838bc5bc0141c03571e573f408ac5145138bc5bc012c8db0022573f40",-110.94113619,31.34021759)
T,_th=uv_transform(ANG)
U0=CU-W/2; U1=CU+W/2; V0=CV-D/2; V1=CV+D/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.box(U0,U1,V0,V1,EAVE-0.18,EAVE,mat='roof'); s.band(U0,U1,V0,V1,EAVE-0.55,EAVE+0.25,mat='wall',off=0.08)
    # openings on modelled walls (segments F/Bk/Lf/Rt are modelled rect, not footprint bbox)
    for i in range(11):
     t=.06+i*.088; s.win(F,t,1.3,5.6,8.6); s.win(F,t,1.3,1.4,4.4)
    for i in range(5):
     t=.12+i*.19; s.win(Lf,t,1.2,5.6,8.6); s.win(Lf,t,1.2,1.4,4.4); s.win(Rt,t,1.2,5.6,8.6)
    s.win(F,.5,3.2,0.2,4.2,'door')
    for i in range(8): s.win(Bk,.1+i*.11,1.2,5.6,8.6)
    # features/materials refinement
    s.band(U0,U1,V0,V1,8.95,9.6,mat='trim',off=0.14); s.band(U0,U1,V0,V1,4.75,5.05,mat='trim',off=0.1)
    s.box(-3.2,3.2,V1,V1+1.8,4.55,4.85,mat='trim')
    for u in (-2.8,-0.95,0.95,2.8): s.column(u,V1+1.55,0,4.55,0.22)
    s.steps(F,.5,w=4.5,top=0.45,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 9.5m/total 10.2m from nomination form/photo proportion"+(" and Overture height" if False else "")+"; inference flagged in README.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
