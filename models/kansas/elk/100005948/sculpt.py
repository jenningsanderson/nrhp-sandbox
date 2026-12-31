#!/usr/bin/env python3
"""Howard National Bank (100005948), 147-149 North Wabash St., Howard.
Evidence: 1888 two-part Richardsonian Romanesque rusticated stone block, SE corner Washington/Wabash, full 2 stories sloping/tapering parapet, bank basement, NW turret coned roof+spire 4 windows/level, W 3 bays pointed-arch recessed main entrance 6 steps marble columns tri-part tympanum, round-arch 2nd windows smooth hoods, pressed-metal emblem/cornice, N 8 upper round-arch (4E+1+3W) D/W/D/W+door+3 lower, pointed-arch N entrance; 149 S storefront cast-iron/wood central inset door+transom 4 display windows bulkhead, 2 round-arch upper, brick replacement parapet, quoining. KSHS nomination+Photos1-2 viewed (NPS pdf not digitized).
MATCH: score90 point-in-footprint margin65.7 area576.2m2 L-outline = north bank full-depth + south 149 shallower, matches two-building plan; vault in L not separately footprinted, flagged. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u east width 42.8m, v north depth 16.4m (footprint bbox axes).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="100005948"; NAME="Howard National Bank"; GERS="75e4a0d7-cc20-481d-947d-a90bee35cb93"
ANG=0.0; EAVE=9.5; TOTAL=14.5; W=42.8; D=16.4
WALL=[0.66, 0.55, 0.42, 1]; ROOF=[0.46, 0.33, 0.27, 1]; ACCENT=[0.28, 0.24, 0.22, 1]; TEXTURE="stone"
ANCHOR=(-96.26314419, 37.46986243)
FOOTPRINTS=[{'gersId': '75e4a0d7-cc20-481d-947d-a90bee35cb93', 'version': 4, 'outline': [[-96.2633797, 37.4699274], [-96.2633825, 37.4697848], [-96.2628998, 37.4697788], [-96.2628985, 37.4698469], [-96.2630353, 37.4698486], [-96.2630338, 37.4699231], [-96.2633797, 37.4699274]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000070000008a7b8736db1058c0463fbf9426bc4240aef54542db1058c0361488e821bc4240ffc7ae59d31058c0542d33b621bc4240b8ea3a54d31058c041d076f123bc424063cc0292d51058c02389b9ff23bc4240872fb88bd51058c04611ad7026bc42408a7b8736db1058c0463fbf9426bc4240",-96.26314419,37.46986243)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: massing - north bank full depth, south 149 shallower (L footprint), NW turret
    s.walls(-21.4,21.4,0.0,8.2,0,EAVE); s.box(-21.4,21.4,0.0,8.2,EAVE,EAVE+0.35,mat='roof')
    s.walls(-21.4,-8.5,-8.2,0.0,0,8.6); s.box(-21.4,-8.5,-8.2,0.0,8.6,8.9,mat='roof')
    s.cyl(-20.2,7.0,2.1,0,11.2,mat='wall',seg=12); s.cone(-20.2,7.0,2.45,11.2,TOTAL,mat='roof',seg=12)
    s.column(-20.2,7.0,TOTAL,TOTAL+0.9,0.05,mat='accent')
    s.box(-6.0,2.0,-6.5,-1.5,0,3.2,mat='wall')  # vault office in L court, arched roof
    for i in range(7):
        v0=-6.7+5.4*i/7; v1=-6.7+5.4*(i+1)/7
        hh=lambda v: 3.2+0.95*math.cos((v+4.0)/2.7*math.pi/2)**0.8
        s.roof_shed_v(-6.0,2.0,v0,v1,hh(v0),hh(v1),over=0.12)
    for u in (-6.0,2.0):
        for i in range(7):
            v0=-6.5+5.0*i/7; v1=-6.5+5.0*(i+1)/7
            hh=lambda v: 3.2+0.95*math.cos((v+4.0)/2.5*math.pi/2)**0.8
            s.B.g.triangle('wall',P(s.T(u,-4.0),3.2),P(s.T(u,v0),hh(v0)),P(s.T(u,v1),hh(v1)))
    # Stage 2: openings - W facades, N elevation counts, storefront
    Wb=((-21.4,8.2),(-21.4,0.0)); Ws=((-21.4,0.0),(-21.4,-8.2)); N=((-21.4,8.2),(21.4,8.2)); E=((21.4,0.0),(21.4,8.2))
    s.win(Wb,0.72,2.6,1.0,5.2,'gothic'); s.win(Wb,0.72,1.2,6.0,8.8,'arch'); s.win(Wb,0.3,1.6,1.4,4.6); s.win(Wb,0.3,1.2,6.0,8.8,'arch')
    s.win(Ws,0.5,1.6,0.6,4.2,'door')
    for t in (0.14,0.32,0.68,0.86): s.win(Ws,t,1.9,0.9,4.0)
    for t in (0.3,0.7): s.win(Ws,t,1.2,5.4,8.0,'arch')
    for t in (0.1,0.2,0.3,0.42,0.55,0.68,0.8,0.92): s.win(N,t,1.15,5.8,8.8,'arch')
    for t in (0.1,0.2,0.3,0.68,0.8,0.92): s.win(N,t,1.15,1.6,4.8)
    s.win(N,0.48,2.4,1.0,5.0,'gothic')
    for t in (0.3,0.55,0.8): s.win(E,t,1.1,5.8,8.6)
    SC=((21.4,0.0),(-8.5,0.0))  # south wall of north bank onto court
    for t in (0.2,0.45,0.7): s.win(SC,t,1.15,5.8,8.8,'arch')
    # Stage 3: belt courses, parapets, emblem band, steps, quoins
    s.band(-21.4,21.4,0.0,8.2,5.15,5.45,mat='trim',off=0.1); s.band(-21.4,21.4,0.0,8.2,1.0,1.3,mat='trim',off=0.1)
    s.band(-21.4,-8.5,-8.2,0.0,4.55,4.85,mat='trim',off=0.1)
    for i in range(7):  # sloping/tapering parapet, west bank frontage rising to turret
        v0=-0.5+8.7*i/7; v1=-0.5+8.7*(i+1)/7
        s.box(-21.55,-21.3,v0,v1,9.5,9.85+0.75*(i+0.5)/7,mat='trim')
    for i in range(10):  # tapering parapet along north frontage, falling east from turret
        u0=-21.4+42.8*i/10; u1=-21.4+42.8*(i+1)/10
        s.box(u0,u1,8.05,8.32,9.5,10.55-0.8*(i+0.5)/10,mat='trim')
    for i in range(5):  # brick replacement parapet at 149, stepped/tapering
        v0=-8.2+8.2*i/5; v1=-8.2+8.2*(i+1)/5
        s.box(-21.55,-21.3,v0,v1,8.6,8.95+0.45*(i+0.5)/5,mat='roof')
    s.box(-21.6,-21.35,1.2,4.6,10.25,10.85,mat='accent')  # pressed-metal emblem, lettering not modelled
    for v in (-8.0,0.2): s.box(-21.55,-21.25,v-0.3,v+0.3,0,8.6,mat='trim')
    s.steps(Wb,0.72,w=3.0,top=1.0,n=6); s.steps(N,0.48,w=2.8,top=0.7,n=4)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 9.5m/total 14.5m from nomination dimensions + photo proportion.",photo_credit="NRHP nomination")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
