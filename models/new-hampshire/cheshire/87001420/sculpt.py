#!/usr/bin/env python3
"""Conant Public Library (87001420), Main St., Winchester.
Evidence read/viewed: NPS Section 7 (detailed) + Photos 1-2 (Main St facade, west facade with conical tower). Brick Romanesque Revival library 1890: 2.5-story main block, high basement granite base/watertable, gabled-hip slate roof, shallow 2.5-story gabled entry pavilion center NW facade with great semicircular arch, quadruple 2nd-story window, CONANT LIBRARY/1890 blocks (lettering not modelled), paired arched windows side bays; rear hip-roofed stack wing with tall 2-story arches; circular stair tower at south corner, steep conical slate roof, copper finial; buff-brick bands, slot panels, brick dormers NE/SW slopes, tall chimney.
MATCH: CONFIDENT by name, REASSIGNED: REJECTED top 20a3e7b6 850.6m2 dist2.6m score37.4 unnamed ML merged blob SE of point (oversize, wrong plan). Chosen 43061886 'Conant Public Library' name-sim1.00, 363.3m2, dist40.5m (NRHP point offset SE), outline shows main block+pavilion+stack wing+tower bulge. identity not held: exact-name footprint.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 45deg from east.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="87001420"; NAME='Conant Public Library'; GERS="43061886-2dcd-44ed-be12-ce4fc572d680"
ANG=45; EAVE=9.0; TOTAL=12.0
WALL=[0.56, 0.3, 0.24, 1]; ROOF=[0.25, 0.26, 0.3, 1]; ACCENT=[0.82, 0.76, 0.62, 1]; TEXTURE="brick"
ANCHOR=(-72.38366362777778, 42.772508027777775)
FOOTPRINTS=[
 {'gersId': '43061886-2dcd-44ed-be12-ce4fc572d680', 'version': 3, 'outline': [[-72.3837962, 42.7725471], [-72.3838314, 42.7725135], [-72.383722, 42.7724516], [-72.383701, 42.7724716], [-72.3835644, 42.7723944], [-72.3835574, 42.7724011], [-72.3835235, 42.7723819], [-72.3834559, 42.7724463], [-72.38349, 42.7724656], [-72.3834836, 42.7724716], [-72.3836164, 42.7725467], [-72.3835992, 42.7725631], [-72.3837134, 42.7726277], [-72.3837504, 42.7725924], [-72.3837579, 42.7725967], [-72.3837815, 42.7725742], [-72.3838049, 42.7725519], [-72.3837962, 42.7725471]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000001200000010d5ef1d901852c0508fc8d2e2624540638b93b1901852c0f81bedb8e16245405e30b8e68e1852c016dfabb1df624540529ca38e8e1852c05e8b7159e06245403b7ab2518c1852c089ced7d1dd624540e24856348c1852c07df20b0ade624540d66f26a68b1852c0dc42fc68dd624540547d9d8a8a1852c046353685df624540f415a4198b1852c07ba41c27e06245405a23ccfe8a1852c05e8b7159e0624540640dcd2b8d1852c0fd906dcfe262454065b1a8e38c1852c0564c0059e36245405e02a6c28e1852c0eabde776e5624540ec74d65d8f1852c0af91c94ee46245403a854b7d8f1852c0afbfdb72e4624540d4d347e08f1852c0df5d1db6e3624540da626d42901852c0397b0cfbe262454010d5ef1d901852c0508fc8d2e2624540",-72.38366362777778,42.772508027777775)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)

    s.walls(-8.0,7.0,1.0,11.6,0,9.0); s.roof_hip(-8.0,7.0,1.0,11.6,9.0,12.0,3.2,over=0.35)
    s.walls(-2.6,2.6,11.6,12.7,0,10.2); s.roof_gable(-2.6,2.6,11.6,12.7,10.2,13.0,axis='v',over=0.25)
    s.walls(-1.0,7.0,-17.2,1.0,0,8.2); s.roof_hip(-1.0,7.0,-17.2,1.0,8.2,10.6,3.0,over=0.35)
    s.cyl(-3.2,0.2,2.9,0,9.0,mat='wall',seg=16); s.cone(-3.2,0.2,3.25,9.0,14.6,mat='roof',seg=16)

    F=((-8.0,11.6),(7.0,11.6)); NE=((7.0,1.0),(7.0,11.6)); SW=((-8.0,11.6),(-8.0,1.0))
    for u in (-6.2,-4.6,4.1,5.7):
        t=(u+8.0)/15.0; s.win(F,t,1.15,2.6,5.6,'arch'); s.win(F,t,1.15,6.2,8.5,'arch'); s.win(F,t,0.9,0.6,1.8)
    for t in (0.3,0.55,0.8): s.win(NE,t,1.15,2.6,5.6,'arch'); s.win(NE,t,1.15,6.2,8.5,'arch')
    for t in (0.35,0.6,0.85): s.win(SW,t,1.15,2.6,5.6,'arch'); s.win(SW,t,1.15,6.2,8.5,'arch')
    Pf=((-2.6,12.7),(2.6,12.7))
    s.win(Pf,0.5,3.2,1.8,5.4,'arch'); s.win(Pf,0.5,1.9,0.15,3.2,'door')
    s.win(Pf,0.5,3.4,6.1,8.4,'arch')
    for t in (0.32,0.5,0.68): s.win(Pf,t,0.8,9.2,10.6,'arch')
    s.steps(Pf,0.5,w=3.4,top=1.0,n=5)
    # stack wing tall arches, both sides + rear
    W1=((7.0,-17.2),(7.0,1.0)); W2=((-1.0,1.0),(-1.0,-17.2)); Rr=((-1.0,-17.2),(7.0,-17.2))
    for k in range(6):
        t=(k+0.5)/6; s.win(W1,t,1.25,2.2,7.4,'arch'); s.win(W2,t,1.25,2.2,7.4,'arch')
    s.win(Rr,0.5,1.5,2.2,7.4,'arch'); s.win(Rr,0.5,1.1,0.15,2.2,'door')
    # tower arched windows facing SW/W approx
    Tf=((-6.1,0.2),(-3.2,3.1))
    for h in (2.4,6.0): s.win(Tf,0.5,0.85,h,h+2.2,'arch')

    for h in (2.35,5.85,8.6): s.band(-8.0,7.0,1.0,11.6,h,h+0.28,mat='trim',off=0.07)
    s.band(-8.0,7.0,1.0,11.6,0,1.1,mat='accent',off=0.08)
    s.band(-1.0,7.0,-17.2,1.0,0,1.1,mat='accent',off=0.08)
    s.dormer(-4.8,9.6,'N',9.3,w=1.3,h=1.6); s.dormer(4.8,9.6,'N',9.3,w=1.3,h=1.6)
    s.chimney(5.6,4.0,10.4,13.2,1.0,mat='wall')
    s.column(-3.2,0.2,14.6,15.7,0.09,mat='trim')

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 9.0m/total 12.0m from nomination form + photo proportion; Overture height not relied on.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
