#!/usr/bin/env python3
"""American Smelting and Refining Company Southwestern Department Headquarters (100006883), 1150 North 7th Ave., Tucson.
Evidence: ASARCO HQ 1964-65, third story 1971: three-story rectangular reinforced-concrete office 155x52ft, flat roof + elevator machine room, blank white stuccoed CMU east/west ends, enclosed stairwells projecting 9ft at ends, north/south 9 bays of 15ft rounded concrete columns, L-shaped cast-concrete sun shades each floor, recessed window walls with copper-plate spandrel panels above/below glazing, centre south entry. NPS PDFs not digitized; City of Tucson nomination form Section 7 used.
MATCH: score 120.0 point-in-footprint + polygon-overlap 1.00, area 638.3m2, margin 112; documented 47.2x15.8m fits footprint bbox. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 47m at 0deg, v depth 15m; openings on modelled walls, panelized walls/roofs.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="100006883"; NAME='American Smelting and Refining Company Southwestern Department Headquarters'; GERS="1e151a49-a1e2-40b3-aa8a-3a555c25fa53"
ANG=0; EAVE=9.0; TOTAL=9.8; W=47; D=15
WALL=[0.92, 0.9, 0.85, 1]; ROOF=[0.62, 0.38, 0.22, 1]; ACCENT=[0.13, 0.17, 0.19, 1]; TEXTURE="stucco"
ANCHOR=(-110.96985917,32.23698692)
FOOTPRINTS=[
 {'gersId': '1e151a49-a1e2-40b3-aa8a-3a555c25fa53', 'version': 2, 'outline': [[-110.9700812, 32.2370165], [-110.9701097, 32.2370161], [-110.9701096, 32.2369602], [-110.9700777, 32.2369597], [-110.9700777, 32.236916], [-110.9696373, 32.2369177], [-110.9696381, 32.2369618], [-110.9696083, 32.2369618], [-110.9696086, 32.2370186], [-110.9696401, 32.237018], [-110.9696405, 32.2370496], [-110.9700812, 32.237047], [-110.9700812, 32.2370165]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d000000b91d75cf15be5bc0630e828e561e404012c2fe4616be5bc00f10278b561e40404862934616be5bc010ba3ab6541e40400d05c7c015be5bc028fc08b2541e40400d05c7c015be5bc017f37343531e4040d51e9b890ebe5bc0f9abb651531e4040281df68c0ebe5bc05eb3a6c3541e4040889bf80f0ebe5bc05eb3a6c3541e4040e7ba3a110ebe5bc098c51fa0561e4040f99859950ebe5bc01b48179b561e4040221807970ebe5bc0d3c32ba4571e4040b91d75cf15be5bc0b54e5c8e571e4040b91d75cf15be5bc0630e828e561e4040",-110.96985917,32.23698692)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def pwalls(s,u0,u1,v0,v1,h0,h1):
    nu=max(1,int(abs(u1-u0)/3.5)); nv=max(1,int(abs(v1-v0)/3.5))
    for i in range(nu):
        a=u0+(u1-u0)*i/nu; b=u0+(u1-u0)*(i+1)/nu
        s.seg((a,v1),(b,v1),h0,h1); s.seg((b,v0),(a,v0),h0,h1)
    for i in range(nv):
        a=v0+(v1-v0)*i/nv; b=v0+(v1-v0)*(i+1)/nv
        s.seg((u1,a),(u1,b),h0,h1); s.seg((u0,b),(u0,a),h0,h1)
def flat(s,u0,u1,v0,v1,h):
    n=max(1,int(abs(u1-u0)/3.0))
    for i in range(n):
        a=u0+(u1-u0)*i/n; b=u0+(u1-u0)*(i+1)/n
        s.box(a,b,v0,v1,h-0.18,h,mat='trim')
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.5,shed_v_step=1.4)
    # Stage 1 massing / Stage 2 openings / Stage 3 materials+features (final model)

    pwalls(s,-20.5,20.5,-7.5,7.5,0,9.0); flat(s,-20.5,20.5,-7.5,7.5,9.15)
    pwalls(s,-23.6,-20.5,-3.2,3.2,0,9.0); flat(s,-23.6,-20.5,-3.2,3.2,9.15)  # stairwell W
    pwalls(s,20.5,23.6,-3.2,3.2,0,9.0); flat(s,20.5,23.6,-3.2,3.2,9.15)    # stairwell E
    pwalls(s,-3,3,-2.5,2.5,9.0,10.4); flat(s,-3,3,-2.5,2.5,10.55)          # elevator machine room
    for fl in range(3):
        z=fl*3.0
        # copper spandrel bands (roof material = copper) N+S, sunshade slabs attached
        s.box(-20.5,20.5,7.5,7.72,z+0.25,z+0.85,mat='roof'); s.box(-20.5,20.5,7.5,7.72,z+2.35,z+2.85,mat='roof')
        s.box(-20.5,20.5,-7.72,-7.5,z+0.25,z+0.85,mat='roof'); s.box(-20.5,20.5,-7.72,-7.5,z+2.35,z+2.85,mat='roof')
        s.box(-20.5,20.5,7.5,8.35,z+2.85,z+3.02,mat='trim'); s.box(-20.5,20.5,-8.35,-7.5,z+2.85,z+3.02,mat='trim')
        for i in range(9):
            u=-18.2+i*4.56
            s.win(((u-2.0,7.5),(u+2.0,7.5)),0.5,3.7,z+0.9,z+2.3)
            s.win(((u+2.0,-7.5),(u-2.0,-7.5)),0.5,3.7,z+0.9,z+2.3)
    for i in range(10):
        u=-20.5+i*4.56
        s.column(u,7.85,0,9.0,0.34,mat='trim'); s.column(u,-7.85,0,9.0,0.34,mat='trim')
    s.win(((2,-7.5),(-2,-7.5)),0.5,2.2,0.15,2.75,'door')
    for seg in (((-23.6,3.2),(-20.5,3.2)),((20.5,3.2),(23.6,3.2)),((-20.5,-3.2),(-23.6,-3.2)),((23.6,-3.2),(20.5,-3.2))):
        for fl in range(3): s.win(seg,0.5,2.2,fl*3+0.9,fl*3+2.3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 9.0m/total 9.8m from nomination stories/dimensions and text proportion; Overture height 9.01697826385498 not used as sole source.",photo_credit="NRHP nomination / substitute evidence in README")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
