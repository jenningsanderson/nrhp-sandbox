#!/usr/bin/env python3
"""Gold Creek Ranger Station (compound, 1910-1938), E of Mountain City.
Evidence: NPS Text Section 7 + Photos 1-10 viewed. Nine wood-frame single
story gable buildings, white with green trim. Modelled building = dwelling/
office (Photo 1, key 1): original 22x28 ft rectangular frame, gabled wood
shingle (now asbestos) roof, cove shiplap, 1915 storage-shed addition on west
side with hip roof, 1916 screened half-width drop-roof porch on front/east
covering entry, interior brick chimney, concrete slab. Other compound
buildings (root cellar, gas house, barn, cabins, garage, shop) NOT modelled.
MATCH FLAG (assumptive, complex): nearest 4b5c92ec ML (81.4 m2, 11.6x7.0 m,
14.1 m W, score 25.9) taken as dwelling+addition; identity among nine
compound buildings unverified (could be a cabin of similar size).
Frame u=NNE along dwelling, v=WNW; porch/front -v (ESE).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="92001187"; NAME="Gold Creek Ranger Station"; GERS="4b5c92ec-babd-40f6-818a-78b9740221c5"
ANG=67; EAVE=3.3; TOTAL=5.2
WALL=[0.94, 0.92, 0.86, 1]; ROOF=[0.4, 0.36, 0.32, 1]; ACCENT=[0.13, 0.16, 0.17, 1]; TEXTURE="clapboard"  # stage 5: dark glass, not green
ANCHOR=(-115.6759438, 41.75104295)
FOOTPRINTS=[
 {'gersId': '4b5c92ec-babd-40f6-818a-78b9740221c5', 'version': 4, 'outline': [[-115.675955, 41.7511035], [-115.6760099, 41.7510068], [-115.6759326, 41.7509824], [-115.6758777, 41.7510791], [-115.675955, 41.7511035]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000055a4c2d842eb5cc0a034d42824e044406c1107bf43eb5cc06c89a6fd20e0444037d3ce7a42eb5cc090eff73020e0444020668a9441eb5cc0c49a255c23e0444055a4c2d842eb5cc0a034d42824e04440",-115.6759438,41.75104295)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)
    s.box(-6,6,-3.7,3.7,0,0.35,mat='trim')  # concrete slab
    s.walls(-5.8,2.2,-3.5,3.5,0.35,3.3)  # original 22x28 ft dwelling approx in footprint
    s.roof_gable(-5.8,2.2,-3.5,3.5,3.3,5.2,axis='u',over=0.45)
    s.walls(2.2,5.8,-3.0,3.0,0.35,2.85)  # 1915 addition, lower/narrower than dwelling
    s.roof_hip(2.2,5.8,-3.0,3.0,2.85,4.0,1.5,over=0.35)
    s.box(2.12,2.3,-3.55,3.55,0.35,3.3,mat='trim')  # flashing/trim board separating addition hip junction (stage 5)
    s.walls(-3.4,0.2,-5.1,-3.5,0.35,2.7,sides='EW')  # screened porch sides, half width
    s.roof_shed_v(-3.4,0.2,-5.1,-3.5,2.55,3.05,over=0.25)  # drop-roof porch
    s.box(-3.4,0.2,-5.14,-5.02,0.35,0.95,mat='trim')  # pale porch knee panel (screened, not solid glass)
    W((-3.4,-5.1),(0.2,-5.1),[0.2,0.5,0.8],0.85,1.05,2.4)  # porch screens between posts
    s.box(-3.4,0.2,-5.14,-5.02,2.42,2.58,mat='trim')  # porch screen head rail
    W((-5.8,-3.5),(2.2,-3.5),[0.18,0.82],1.15,1.15,2.6); W((-5.8,-3.5),(2.2,-3.5),[0.5],1.0,0.4,2.5,'door')  # front windows/entry under porch
    W((-5.8,-3.5),(-5.8,3.5),[0.35,0.7],1.0,1.15,2.6)  # south-end windows added 1916-17
    W((2.2,3.5),(-5.8,3.5),[0.3,0.65],1.1,1.15,2.6); W((5.8,3.0),(2.2,3.0),[0.5],1.0,1.15,2.5)  # rear
    W((5.8,-3.0),(5.8,3.0),[0.5],1.0,0.4,2.4,'door')
    s.chimney(-1.5,0,4.6,6.0,0.78,mat='roof')  # interior brick chimney (stage 5: brick-brown, was green)
    s.band(-5.8,2.2,-3.5,3.5,3.05,3.3,mat='roof',off=0.05)  # dark trim band (green trim read as dark)
    for u in (-3.4,-2.2,-1.0,0.2): s.column(u,-5.1,0.35,2.55,0.09)  # porch posts
    s.steps(((-3.4,-5.1),(0.2,-5.1)),0.5,w=1.6,top=0.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.3/ridge 5.2 m single-story dwelling from Photo 1; Overture ML height 2.11 m rejected.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
