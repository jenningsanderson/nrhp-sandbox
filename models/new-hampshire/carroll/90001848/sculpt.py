#!/usr/bin/env python3
"""Eagle Mountain House (90001848), Carter Notch Rd. N of jct. with NH 16A, Jackson.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (text+photos).
1916/1929 Colonial Revival hotel 3.5-story, U-plan, east front lateral to Carter Notch Rd, clapboard stone foundation, gable roof pedimented pavilion gables + shed dormers, asbestos/metal roof, 5 brick chimneys, 2/1 sash regular, 1-2 story verandah ~220x10ft east + wrap north, porte-cochere at north pavilion entrance, two 3.5-story cross-gable rear wings. Photos viewed (distant front). Barn/garages N not modelled.
MATCH: Chosen 6cad9981 score78.9 name 'The Eagle Mountain House & Golf Club' polygon-overlap1.00 dist9.6m 1988.9m2 U-plan; confident.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 124.6deg, v depth/rear as noted in build.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="90001848"; NAME="Eagle Mountain House"; GERS="6cad9981-63a5-46fa-b4c0-cf6cf0619167"
ANG=124.6; EAVE=11.5; TOTAL=15.0
WALL=[0.93, 0.9, 0.84, 1]; ROOF=[0.42, 0.4, 0.38, 1]; ACCENT=[0.5, 0.3, 0.24, 1]; TEXTURE="clapboard"
ANCHOR=(-71.1854427,44.1563615)
FOOTPRINTS=[
 {'gersId': '6cad9981-63a5-46fa-b4c0-cf6cf0619167', 'version': 1, 'outline': [[-71.1853523, 44.1561071], [-71.1852542, 44.1560042], [-71.1849358, 44.1561604], [-71.1852658, 44.1565065], [-71.1852366, 44.1565208], [-71.185211, 44.1565334], [-71.1852551, 44.1565796], [-71.1852798, 44.1565675], [-71.1853098, 44.1565528], [-71.1854367, 44.1566858], [-71.1856277, 44.1565922], [-71.1855524, 44.1565133], [-71.1855787, 44.1565004], [-71.1855176, 44.1564362], [-71.1854658, 44.1564616], [-71.185453, 44.1564482], [-71.1855066, 44.1564219], [-71.1854656, 44.1563789], [-71.1855704, 44.1563275], [-71.1856154, 44.1563748], [-71.1857766, 44.1562958], [-71.1857003, 44.1562158], [-71.1857614, 44.1561858], [-71.1857112, 44.1561332], [-71.1855738, 44.1562006], [-71.1855618, 44.156188], [-71.1854797, 44.1562282], [-71.1854543, 44.1562017], [-71.1852329, 44.1563103], [-71.1851389, 44.1562118], [-71.1853523, 44.1561071]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000001f00000042afe4cfdccb51c032964451fb134640969c6e34dbcb51c0f28414f2f71346400437f7fcd5cb51c013776110fd1346404e041665dbcb51c0438ead67081446406cc19ceadacb51c06792a2df0814464001f73c7fdacb51c0a8dd544909144640b4fa3438dbcb51c0429ce2cc0a1446400167ce9fdbcb51c0e90e62670a14464036a8a21ddccb51c0720c12ec091446409a7ee431decb51c0b15fc1470e144640d42e0153e1cb51c083e794360b144640706c2c17e0cb51c0cc71b8a00814464063d57b85e0cb51c0cce781340814464046353685dfcb51c08c74f51906144640b261f2abdecb51c0388a07ef061446407c7c4276decb51c050429f7e061446404c0c1357dfcb51c0687000a2051446401da21babdecb51c069a44a3904144640c3c6ab62e0cb51c094fb1d8a0214464093286a1fe1cb51c093f5e516041446402c5789c3e3cb51c047c0328001144640dfd68283e2cb51c02a0f1ce1fe134640fd76c883e3cb51c0c08c73e5fd1346400fa03ab1e2cb51c0f0e8352cfc134640a57fee70e0cb51c0cb4e9a61fe134640c398993ee0cb51c08a03e8f7fd1346409a643fe6decb51c042db2049ff134640c459b67bdecb51c0308ad46afe1346402be917dbdacb51c09443d5f901144640ea2dd450d9cb51c0e91f8ebffe13464042afe4cfdccb51c032964451fb134640",-71.1854427,44.1563615)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1 massing / Stage 2 openings / Stage 3 refinement (final script folds all)
    s.walls(-41.0,29.0,-17.7,0.4,0,11.5); s.roof_gable(-41.0,29.0,-17.7,0.4,11.5,15.0,axis='u',over=0.4)
    s.walls(2.6,11.4,0.4,26.1,0,11.0); s.roof_gable(2.6,11.4,0.4,26.1,11.0,14.4,axis='v',over=0.35)
    s.walls(-27.4,-14.2,0.4,18.7,0,11.0); s.roof_gable(-27.4,-14.2,0.4,18.7,11.0,14.4,axis='v',over=0.35)
    s.band(-41.0,29.0,-17.7,0.4,0,1.0,mat='accent',off=0.05)
    # Openings/features
    F=((-41.0,-17.7),(29.0,-17.7))
    for k in range(18):
        t=0.035+k*0.054
        s.win(F,t,1.0,1.4,3.6); s.win(F,t,1.0,4.6,6.7); s.win(F,t,1.0,7.7,9.8); s.win(F,t,0.8,10.2,11.3)
    s.win(F,0.886,2.2,0.6,3.8,'door')  # entrance under the porte-cochere (u=21)
    for seg in (((-41.0,0.4),(-41.0,-17.7)),((29.0,-17.7),(29.0,0.4))):
        for t in (0.25,0.5,0.75):
            s.win(seg,t,1.0,1.4,3.6); s.win(seg,t,1.0,4.6,6.7); s.win(seg,t,1.0,7.7,9.8)
    for seg in (((2.6,26.1),(11.4,26.1)),((-27.4,18.7),(-14.2,18.7))):
        for t in (0.3,0.55,0.8):
            s.win(seg,t,1.0,1.4,3.6); s.win(seg,t,1.0,4.6,6.7); s.win(seg,t,1.0,7.7,9.8)
    # Stage-5: fenestrate the rear cross-gable wing sides (were blank),
    # same regular 2/1 sash rhythm and floor heights as the front
    for seg in (((11.4,0.4),(11.4,26.1)),((2.6,26.1),(2.6,0.4))):
        for t in (0.12,0.32,0.52,0.72,0.9):
            s.win(seg,t,1.0,1.4,3.6); s.win(seg,t,1.0,4.6,6.7); s.win(seg,t,1.0,7.7,9.8)
    for seg in (((-14.2,0.4),(-14.2,18.7)),((-27.4,18.7),(-27.4,0.4))):
        for t in (0.15,0.38,0.62,0.85):
            s.win(seg,t,1.0,1.4,3.6); s.win(seg,t,1.0,4.6,6.7); s.win(seg,t,1.0,7.7,9.8)
    # Materials/refinement
    # Stage-5: open 2-story verandah -- ground deck, separate lower/upper
    # columns carrying each floor slab, rails both levels (entrance gap)
    s.box(-41.0,29.0,-20.7,-17.7,6.9,7.2,mat='roof'); s.box(-41.0,29.0,-20.7,-17.7,3.4,3.65,mat='trim')
    s.box(-41.0,29.0,-20.7,-17.7,0,0.6,mat='trim')
    for u in range(-40,29,4):
        s.column(u,-20.3,0.6,3.4,0.14); s.column(u,-20.3,3.65,6.9,0.13)
    s.rail(((-41.0,-20.5),(17.5,-20.5)),3.65,4.6,n=32)
    s.rail(((24.5,-20.5),(29.0,-20.5)),3.65,4.6,n=4)
    s.rail(((-41.0,-20.5),(17.5,-20.5)),0.6,1.55,n=32)
    s.rail(((24.5,-20.5),(29.0,-20.5)),0.6,1.55,n=4)
    # Pavilion gables: front + side faces only, pediment from the cross
    # gable roof running back into the main roof (were solid roof slabs)
    for u in (-32.0,16.0):
        s.seg((u-4.5,-19.2),(u+4.5,-19.2),7.2,12.6)
        s.seg((u+4.5,-19.2),(u+4.5,-14.0),7.2,12.6)
        s.seg((u-4.5,-14.0),(u-4.5,-19.2),7.2,12.6)
        s.roof_gable(u-4.5,u+4.5,-19.2,-8.0,12.6,15.2,axis='v',over=0.3)
        for t in (0.3,0.7): s.win(((u-4.5,-19.2),(u+4.5,-19.2)),t,1.0,8.2,10.4)
        s.win(((u-4.5,-19.2),(u+4.5,-19.2)),0.5,0.8,11.0,12.3)
    for u in (-22.0,-6.0,6.0,24.0): s.dormer(u,-16.2,'S',11.6,w=3.2,h=1.8,depth=2.2)
    # Porte-cochere at the north pavilion entrance: 4 corner columns
    # actually under its roof (one was stranded 12 m away), deck + fascia
    s.box(17.5,24.5,-24.5,-20.7,4.4,4.75,mat='roof')
    s.box(17.5,24.5,-24.5,-20.7,4.05,4.4,mat='trim')
    s.box(17.5,24.5,-24.5,-20.7,0,0.6,mat='trim')
    for u,v in ((18.0,-24.1),(24.0,-24.1),(18.0,-21.1),(24.0,-21.1)):
        s.column(u,v,0.6,4.05,0.16)
    for u,v in ((-6.0,-8.0),(7.0,14.0),(7.0,22.0),(-20.0,12.0),(-20.0,4.0)):
        s.chimney(u,v,12.5,16.2,w=1.0,mat='accent')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 11.5m/ridge 15.0m 3.5-story + verandah 220ft in footprint length; floors=5 in Overture not used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
