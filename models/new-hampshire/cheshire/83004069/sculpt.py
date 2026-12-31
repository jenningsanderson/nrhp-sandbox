#!/usr/bin/env python3
"""Pumpelly Studio (83004069), Snow Hill Rd., Dublin.
Evidence read/viewed: NPS nomination Text (Dublin MRA inventory form) + Photos PDF, cache-cheshire-7. Single-story stucco house/studio with hipped red pantile roof, Romanesque arched windows, Romanesque capitals on entrance porch columns, classical/archaeological fragments embedded in walls; 1961-62 cinder-block wing to rear in complementary form/color with flat roof; paved terrace garden. Photo 1 viewed: long white stucco block, dark tiled hip roof, paired arched windows, flat-roof wing right, stone terrace wall.
MATCH: Chosen 57daaf1b v4 score0 dist46.8m area252.7m2; next candidates 176.9m+. 25-50m band, convergence: only building near point and large elongated footprint fits single-story studio plus rear flat-roof wing. Assumptive identity_held. Anchor = footprint ring vertex-mean, never NRHP point [-72.06982946699998, 42.899092015000065].
Frame: u east, v north (ANG=0), explicit dimensions inside footprint outline.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="83004069"; NAME="Pumpelly Studio"; GERS="57daaf1b-988a-422b-98ac-368c512c93f2"
ANG=0.0; EAVE=3.6; TOTAL=6.0
WALL=[0.92, 0.88, 0.8, 1]; ROOF=[0.55, 0.25, 0.18, 1]; ACCENT=[0.4, 0.3, 0.25, 1]; TEXTURE="stucco"
ANCHOR=(-72.0692478, 42.8987513)
FOOTPRINTS=[{'gersId': '57daaf1b-988a-422b-98ac-368c512c93f2', 'version': 4, 'outline': [[-72.0691905, 42.8987477], [-72.0692377, 42.8988844], [-72.0693375, 42.8988659], [-72.0692884, 42.8987237], [-72.0693297, 42.898716], [-72.0693049, 42.898644], [-72.0691335, 42.8986758], [-72.0691603, 42.8987533], [-72.0691905, 42.8987477]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000900000069acfd9d6d0452c0786d252a0a7345409e49f6636e0452c03a71dea40e734540bbb88d06700452c0abfead090e73454080ff9c386f0452c0efd1d160097345400e89d6e56f0452c02b323a2009734540f7bcd17d6f0452c0915f3fc406734540b763eaae6c0452c0735a01cf077345409eab521f6d0452c007561f590a73454069acfd9d6d0452c0786d252a0a734540",-72.0692478,42.8987513)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-5.5,3.5,2.0,14.0,0,EAVE)  # elongated stucco studio block (9x12m)
    s.roof_hip(-5.5,3.5,2.0,14.0,EAVE,TOTAL,3.2,over=0.4)  # hipped red pantile roof
    # 1961-62 rear wing: subordinate, FLAT pale roof slab + parapet (not red hip)
    s.walls(-2.0,7.5,-9.0,0.0,0,2.9)
    s.box(-2.25,7.75,-9.25,0.25,2.9,3.12,mat='trim')
    s.band(-2.0,7.5,-9.0,0.0,2.62,2.9,mat='accent',off=0.06)
    F=((-5.5,2.0),(3.5,2.0))
    for u in (-4.0,-1.6,0.8): s.win(F,(u+5.5)/9.0,1.15,1.0,2.9,'arch')  # paired Romanesque arches, regular
    s.win(F,(2.7+5.5)/9.0,1.2,0.15,2.9,'door')
    W=((-5.5,14.0),(-5.5,2.0))
    for t in (0.25,0.5,0.75): s.win(W,t,1.1,1.0,2.9,'arch')
    E=((3.5,2.0),(3.5,14.0))
    for t in (0.3,0.62): s.win(E,t,1.1,1.0,2.9,'arch')
    Bk=((3.5,14.0),(-5.5,14.0))
    for u in (-3.5,-1.0,1.8): s.win(Bk,(3.5-u)/9.0,1.05,1.0,2.85,'arch')
    WF=((-2.0,-9.0),(7.5,-9.0))
    for u in (0.0,2.8,5.6): s.win(WF,(u+2.0)/9.5,1.05,0.9,2.45)
    WE=((7.5,-9.0),(7.5,0.0)); s.win(WE,0.5,1.05,0.9,2.45)
    s.box(1.6,4.4,0.2,2.0,0,0.3,mat='trim')  # entrance porch deck
    s.column(1.9,0.55,0.3,3.15,r=0.16); s.column(4.1,0.55,0.3,3.15,r=0.16)
    s.box(1.65,4.35,0.35,0.75,3.15,3.45,mat='trim')  # capital/entablature beam
    s.band(-5.5,3.5,2.0,14.0,3.35,3.6,mat='trim',off=0.08)
    s.chimney(-1.0,8.0,5.4,6.7,w=0.7,mat='accent')
    s.box(-6.0,4.0,-0.6,0.1,0,0.85,mat='accent')  # stone terrace wall (photo)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 6.0m studio hip (wing flat 3.45m) from single-story form + photo.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
