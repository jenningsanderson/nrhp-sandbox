#!/usr/bin/env python3
"""Rialto Building (03000908), 300-320 E. Congress St., Tucson.
Evidence: 1919-20 Rialto Building commercial/apartment component, Spanish Colonial Revival two-part block: ten Congress St commercial bays 12-22ft with cream plastered-brick piers/tile diamonds, red finish-brick end blocks, recessed apartment zone behind trellised balcony with Mission-tile pitched roof, pale-green balcony walls/planters, paired 9/1 windows, west 5th Ave six-bay facade, flat composition roof. Section 7 read; Photos PDF fetched, text-led.
MATCH: identity reassigned by exact name: chosen 'Rialto Building' 186.3m from offset NRHP point, area 2252.1m2, bbox 57x58m (merged complex incl. theatre/courtyard); nearer fragments north of Congress rejected. identity_held: NRHP point offset ~186m north; GERS shared/merged with Rialto Theatre 03000909, modelled commercial/apartment U only, shrunk within footprint. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 50m at 0deg, v depth 42m; openings on modelled walls.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="03000908"; NAME='Rialto Building'; GERS="33dc8423-299c-4704-b343-8cdf77d09439"
ANG=0; EAVE=9.2; TOTAL=9.6; W=50; D=42
WALL=[0.60, 0.30, 0.22, 1]; ROOF=[0.58, 0.30, 0.19, 1]; ACCENT=[0.16, 0.34, 0.27, 1]; TEXTURE="brick"
ANCHOR=(-110.96665175,32.22180898)
FOOTPRINTS=[
 {'gersId': '33dc8423-299c-4704-b343-8cdf77d09439', 'version': 3, 'outline': [[-110.9665286, 32.2220354], [-110.966968, 32.2220139], [-110.9669618, 32.2217152], [-110.9667966, 32.2217136], [-110.9667972, 32.2218369], [-110.9666682, 32.2218359], [-110.9666692, 32.2217124], [-110.9665897, 32.2217116], [-110.966588, 32.2215294], [-110.9663579, 32.2215248], [-110.9663672, 32.2220433], [-110.9665286, 32.2220354]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000c00000084e9c59adbbd5bc0f3c6eea76b1c4040d311c0cde2bd5bc0f3e093f36a1c4040cedebeb3e2bd5bc05783e629611c404093b8d8fedfbd5bc00a8a7a1c611c404052f75c01e0bd5bc0e445cb26651c404053454ce4ddbd5bc014ca671e651c40403b037ee8ddbd5bc0108f6912611c4040a1890b9bdcbd5bc06992b30b611c4040302dea93dcbd5bc01f0d4c135b1c4040cd2ececed8bd5bc060a0b5ec5a1c404055fbcff5d8bd5bc0e1e533ea6b1c404084e9c59adbbd5bc0f3c6eea76b1c4040",-110.96665175,32.22180898)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))

def pwalls(s,u0,u1,v0,v1,h0,h1,mat='wall'):
    # panelized walls (~3.5m panels) so openings render legibly, no shard quads
    nu=max(1,int(abs(u1-u0)/3.5)); nv=max(1,int(abs(v1-v0)/3.5))
    for i in range(nu):
        a=u0+(u1-u0)*i/nu; b=u0+(u1-u0)*(i+1)/nu
        s.seg((a,v1),(b,v1),h0,h1,mat=mat); s.seg((b,v0),(a,v0),h0,h1,mat=mat)
    for i in range(nv):
        a=v0+(v1-v0)*i/nv; b=v0+(v1-v0)*(i+1)/nv
        s.seg((u1,a),(u1,b),h0,h1,mat=mat); s.seg((u0,b),(u0,a),h0,h1,mat=mat)

def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.5,shed_v_step=1.2)
    # Stage 5 fix: taller red-brick end blocks flanking a recessed apartment
    # zone behind a trellised balcony; pale-green (dark-green accent) balcony
    # walls/planters/trellis, cream piers + tile diamonds, pale flat roofs.
    # north bar: west/east end blocks taller, centre recessed to v=17.2
    pwalls(s,-25,-14,9,21,0,9.2); pwalls(s,14,25,9,21,0,9.2)
    pwalls(s,-14,14,9,17.2,0,7.8)
    pwalls(s,-25,-13,-21,9,0,7.6); pwalls(s,15,25,-3,9,0,7.6)  # west wing/east block
    for (a,b,c,d,h) in [(-25,-14,9,21,9.2),(14,25,9,21,9.2),(-25,-13,-21,9,7.6),(15,25,-3,9,7.6)]:
        s.box(a+0.4,b-0.4,c+0.4,d-0.4,h-0.05,h+0.10,mat='trim')  # pale composition roof
    s.band(-25,-14,9,21,9.2,9.6,mat='trim',off=0.10)  # cream parapet caps, end blocks
    s.band(14,25,9,21,9.2,9.6,mat='trim',off=0.10)
    NF=((-25,21),(25,21))
    for i in range(10): s.win(NF,(i+0.5)/10,3.4,0.3,3.9)  # ten Congress bays
    for i in range(11):  # cream piers + tile diamonds between bays
        u=-25+i*5
        s.box(u-0.34,u+0.34,20.95,21.20,0,4.3,mat='trim')
        s.win(NF,i/10,0.5,4.45,4.95,'disc',mat='roof')
    for u in (-22.6,-21.1,-17.6,-16.1,16.1,17.6,21.1,22.6):  # paired 9/1, end blocks
        s.win(NF,(u+25)/50,1.15,5.2,8.3)
    # recessed balcony: slab, green planter wall, trellis, tile shed roof
    s.box(-14,14,17.2,20.7,4.05,4.32,mat='trim')
    s.box(-14,14,20.15,20.55,4.32,5.25,mat='accent')       # pale-green planter wall
    for u in range(-13,15,3): s.box(u-0.55,u+0.55,20.05,20.65,5.25,5.55,mat='accent')
    for u in range(-13,15,4): s.column(u,20.35,4.32,6.95,0.10,mat='accent')
    s.box(-14,14,20.2,20.5,6.75,7.0,mat='accent')          # trellis beam
    s.roof_shed_v(-14,14,16.8,20.9,8.05,7.05,over=0.2)     # mission-tile balcony roof
    for t in (0.12,0.29,0.5,0.71,0.88):                    # apartment doors/windows behind
        s.win(((-14,17.2),(14,17.2)),t,1.6,4.35,6.9,'door')
    WF=((-25,-21),(-25,21))
    for i in range(6):
        t=(i+0.5)/6; s.win(WF,t,3.2,0.3,3.9); s.win(WF,t,1.3,4.9,7.1)
    s.band(-25,25,9,21,3.95,4.3,mat='trim',off=0.10)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.6m/total 8.6m from nomination stories/dimensions and photo/text proportion; Overture height 3.787130117416382 not used as sole source.",photo_credit="NRHP nomination Text/Photos PDFs")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
