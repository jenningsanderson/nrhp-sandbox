#!/usr/bin/env python3
"""Walasi-Yi Inn (79000749), S of Blairsville on U.S. 129, Blairsville.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-ga14). 1934-38 CCC one-story native-stone inn straddling Neel's Gap, Appalachian Trail between two sections; west primary facade, stone steps, entrance double doors flanked by two small windows, flagstone terrace, three double glass doors with transoms to terrace, large bay window to southern view, two large rear stone chimneys, kitchen/restroom rear windows; northern lodging section (stone-veneered former tea room) connected by covered walkway, main floor lounge+4 bedrooms over basement bedrooms with north stone terrace (Photos 1-5 viewed).
MATCH: score 44.0, dist 11.5m, name-sim 0.62 'Walasi-Yi Interpretive Center', sole candidate; bent 49.2m outline spans both sections + walkway/terrace, area 632m2 is merged/oversize vs roofed area. Identity high, footprint merged. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at -5deg from east, v 90deg CCW; dimensions in metres from footprint outline.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="79000749"; NAME='Walasi-Yi Inn'; GERS="60f1e2d9-173b-4a14-a509-36d68b7e81ac"
ANG=-5; EAVE=3.4; TOTAL=7.6
WALL=[0.52, 0.48, 0.42, 1]; ROOF=[0.3, 0.27, 0.24, 1]; ACCENT=[0.2, 0.22, 0.2, 1]; TEXTURE="ashlar"
ANCHOR=(-83.91769318749999,34.735081225)
FOOTPRINTS=[
 {'gersId': '60f1e2d9-173b-4a14-a509-36d68b7e81ac', 'version': 1, 'outline': [[-83.9178102, 34.7350175], [-83.9178393, 34.7348832], [-83.917706, 34.7348637], [-83.917681, 34.7349793], [-83.9175508, 34.7351688], [-83.9175478, 34.7352988], [-83.9177033, 34.7353012], [-83.9177071, 34.7351373], [-83.9178102, 34.7350175]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000db3bfe66bdfa54c06c3eae0d155e4140f21e0ce1bdfa54c09e3017a7105e4140f355f2b1bbfa54c03f428303105e414047ca1649bbfa54c0555e3ccd135e4140cb9afd26b9fa54c01085e0021a5e41401261681ab9fa54c0df6465451e5e41409a3b9fa6bbfa54c0d35a87591e5e4140a6738fb6bbfa54c0edc8a2fa185e4140db3bfe66bdfa54c06c3eae0d155e4140",-83.91769318749999,34.735081225)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)

    # Stage 1: south craft-shop block, north lodging block, covered walkway between (AT gap)
    s.walls(-11.0,1.0,-23.5,-10.0,0,3.4); s.roof_gable(-11.0,1.0,-23.5,-10.0,3.4,5.7,axis='v',over=0.4)
    s.walls(-2.5,11.5,7.0,24.5,0,5.2); s.roof_gable(-2.5,11.5,7.0,24.5,5.2,7.6,axis='v',over=0.4)
    s.prism([(-1.1,-10.0),(2.4,-10.0),(6.1,7.0),(2.6,7.0)],2.45,2.95,mat='roof',cap='roof')  # stage-5: wider/thicker walkway roof
    s.prism([(-1.0,-10.0),(2.3,-10.0),(6.0,7.0),(2.7,7.0)],0,0.45,mat='trim',cap='trim')  # walkway stone floor
    s.box(-12.4,-11.0,-22.5,-10.5,0,0.7,mat='trim')  # west flagstone terrace, thickened (stage-5)
    s.box(-2.5,11.5,24.5,26.0,0,0.7,mat='trim')  # north terrace, thickened (stage-5)
    SW=((-11.0,-23.5),(-11.0,-10.0))
    s.win(SW,0.78,1.7,0.25,2.75,'door')
    for t in (0.62,0.93): s.win(SW,t,0.8,1.2,2.4)
    for t in (0.14,0.32,0.5): s.win(SW,t,1.45,0.35,2.75,'door')  # three double glass doors
    SS=((1.0,-23.5),(-11.0,-23.5)); s.win(SS,0.82,1.0,1.1,2.5)
    SE=((1.0,-10.0),(1.0,-23.5))
    for t in (0.25,0.5,0.75): s.win(SE,t,0.95,1.1,2.5)  # kitchen/dining rear windows
    s.win(SE,0.08,1.1,0.25,2.6,'door')
    NW=((-2.5,7.0),(-2.5,24.5)); NE=((11.5,24.5),(11.5,7.0)); NN=((-2.5,24.5),(11.5,24.5))
    s.win(NW,0.18,1.5,1.6,3.9,'door')
    for t in (0.38,0.58,0.78,0.93): s.win(NW,t,1.0,2.6,4.5); s.win(NW,t,0.9,0.7,1.9)
    for t in (0.2,0.45,0.7,0.9): s.win(NE,t,1.0,2.6,4.5)
    for t in (0.3,0.7): s.win(NN,t,1.0,2.6,4.5)
    s.box(-7.6,-4.4,-24.35,-23.5,0.55,2.85,mat='trim')  # south bay window
    s.roof_hip(-7.6,-4.4,-24.35,-23.5,2.85,3.35,inset=0.7,over=0.15)
    BS=((-4.4,-24.35),(-7.6,-24.35))
    for t in (0.2,0.5,0.8): s.win(BS,t,0.85,0.85,2.6)
    for u,v in ((-0.2,-20.5),(-0.2,-13.5)): s.chimney(u,v,3.2,6.3,1.15)  # two large rear stone chimneys
    s.chimney(10.6,15.5,5.0,8.1,1.1)
    for u,v in ((-0.7,-9.2),(1.1,-3.5),(2.9,2.5),(4.1,6.4),(2.0,-9.2),(3.8,-3.5),(5.6,2.5),(6.0,6.4)): s.column(u,v,0.45,2.5,0.13,mat='accent')  # paired walkway posts
    s.box(-12.4,-11.0,-18.0,-15.0,0.7,0.95,mat='trim')  # terrace step/bench stone
    s.steps(SW,0.78,w=2.6,top=0.35,n=2)
    s.band(-11.0,1.0,-23.5,-10.0,3.12,3.4,mat='accent',off=0.06)
    s.band(-2.5,11.5,7.0,24.5,4.92,5.2,mat='accent',off=0.06)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.4m/total 7.6m from nomination form + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
