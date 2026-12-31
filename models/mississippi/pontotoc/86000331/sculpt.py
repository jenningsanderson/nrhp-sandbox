#!/usr/bin/env python3
"""Lochinvar (86000331), MS 15 S of Pontotoc, Pontotoc.
Evidence: Two-and-one-half-story five-bay by four-bay wood-frame Greek Revival block, lapped siding, transverse jerkinhead roof (cement-asbestos shingles), central two-story projecting entry portico with pediment and four Doric columns on east facade, double doors with sidelights/transom and second-floor balcony doors, 6/6 shuttered windows, one-story porches wrapping south/west, enclosed north porch, stuccoed brick chimneys, removed octagonal cupola (not modelled). Photos 1-3 exterior viewed.
MATCH: Score 37.3 dist 2.7m, only candidate within 74m, margin 37.3; 347.3m2 footprint includes porches/portico, modelled block+porches inside extents. Front faces NE (east-ish) per footprint axis.
Frame: u width 24m at -44deg, v depth 16m, front facade at +v (unless build() notes otherwise).
Anchor = footprint ring vertex-mean, never NRHP point. No procedural generator;
explicit dimensions from evidence above. Stage-5 fix round addressing independent-judge largest discrepancy; still HELD pending re-judge."""
import math, sys
from pathlib import Path
REF="86000331"; NAME='Lochinvar'; GERS="a6c0402c-925c-4027-bf76-10a02ae25cc8"
ANG=-44; EAVE=7.6; TOTAL=10.8; W=24; D=16
WALL=[0.94, 0.92, 0.87, 1]; ROOF=[0.5, 0.48, 0.45, 1]; ACCENT=[0.22, 0.24, 0.22, 1]; TEXTURE="clapboard"
ANCHOR=(-89.0062430,34.2155798)
FOOTPRINTS=[
 {'gersId': 'a6c0402c-925c-4027-bf76-10a02ae25cc8', 'version': 4, 'outline': [[-89.0064325, 34.2156048], [-89.0062602, 34.215482], [-89.0062177, 34.2155227], [-89.0061808, 34.2154964], [-89.0061437, 34.215532], [-89.0061667, 34.2155485], [-89.0061336, 34.2155803], [-89.006269, 34.2156768], [-89.0062876, 34.215659], [-89.0063383, 34.2156952], [-89.0064325, 34.2156048]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000b0000006b48dc63694056c0296e26f0981b41400d912e91664056c0377007ea941b4140018aecde654056c0d705723f961b41403d772744654056c0ef33d362951b4140e4a48ba8644056c0e99e758d961b4140c0b40309654056c0d619df17971b414008da2e7e644056c0b814a122981b4140a27e17b6664056c0c240214c9b1b4140b3171b04674056c0460bd0b69a1b414095cdc1d8674056c0bcf37ae69b1b41406b48dc63694056c0296e26f0981b4140",-89.0062430,34.2155798)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage-5: shrunk 5x4-bay block, true jerkinhead, S/W wrap porch + enclosed N porch.
    # Frame: +v east front, +u south, -u north, -v west.
    def tri(pts,mat='roof'):
        s.B.g.triangle(mat,*[P(s.T(u,v),h) for u,v,h in pts])
    s.walls(-8,8,-5,5,0,EAVE)                                # 16x10 m block inside porch-inclusive footprint
    for sgn in (1,-1):                                       # jerkinhead front/back slopes (hexagons)
        tri([(-8.4,sgn*5.4,EAVE),(8.4,sgn*5.4,EAVE),(8,sgn*2.2,9.4)])
        tri([(-8.4,sgn*5.4,EAVE),(8,sgn*2.2,9.4),(-8,sgn*2.2,9.4)])
        tri([(-8,sgn*2.2,9.4),(8,sgn*2.2,9.4),(6.2,0,TOTAL)])
        tri([(-8,sgn*2.2,9.4),(6.2,0,TOTAL),(-6.2,0,TOTAL)])
    for sgn in (1,-1):                                       # clipped gable ends + clip slope
        tri([(sgn*8,-5,EAVE),(sgn*8,5,EAVE),(sgn*8,2.2,9.4)],mat='wall')
        tri([(sgn*8,-5,EAVE),(sgn*8,2.2,9.4),(sgn*8,-2.2,9.4)],mat='wall')
        tri([(sgn*8,-2.2,9.4),(sgn*8,2.2,9.4),(sgn*6.2,0,TOTAL)])
    Fm=((-8,5),(8,5)); Bm=((8,-5),(-8,-5))
    for t in (0.1,0.3,0.7,0.9):
        s.win(Fm,t,1.15,1.1,3.6); s.win(Fm,t,1.15,4.6,7.0)
        for h0,h1 in ((1.1,3.6),(4.6,7.0)):                  # shutters
            u=-8+16*t
            s.box(u-1.02,u-0.66,5.02,5.14,h0,h1,mat='accent')
            s.box(u+0.66,u+1.02,5.02,5.14,h0,h1,mat='accent')
    s.win(Fm,0.5,1.8,0.2,3.7,'door'); s.win(Fm,0.5,1.6,4.35,7.1,'door')
    for seg in (((-8,-5),(-8,5)),((8,5),(8,-5))):
        for t in (0.16,0.38,0.62,0.84):
            s.win(seg,t,1.1,1.1,3.6); s.win(seg,t,1.1,4.6,7.0)
    for t in (0.14,0.36,0.64,0.86):
        s.win(Bm,t,1.1,1.1,3.6); s.win(Bm,t,1.1,4.6,7.0)
    s.win(Bm,0.5,1.4,0.2,3.4,'door')
    for u in (-3.3,-1.1,1.1,3.3): s.column(u,7.3,0,7.35,0.32)  # heavier Doric columns
    s.box(-4.4,4.4,5,7.7,7.35,7.8,mat='trim')
    s.roof_gable(-4.4,4.4,5,7.7,7.8,9.1,axis='v',over=0.12,mat='trim',gable='trim')  # triangular pediment
    s.box(-3.6,3.6,5,7.2,4.05,4.3,mat='trim')                # balcony
    s.rail(((-3.6,7.05),(3.6,7.05)),4.3,5.2,n=11)
    s.box(8,10.1,-5,5,3.35,3.6,mat='roof')                   # south porch (+u)
    s.box(-8,10.1,-7.1,-5,3.35,3.6,mat='roof')               # west porch (-v), wrapping corner
    for v in (-4.4,-1.5,1.5,4.4): s.column(9.75,v,0,3.35,0.13)
    for u in (-7,-3.5,0,3.5,7,9.75): s.column(u,-6.75,0,3.35,0.13)
    s.walls(-10.1,-8,-5,5,0,3.35)                            # enclosed north porch (-u)
    s.box(-10.25,-7.9,-5.15,5.15,3.35,3.62,mat='roof')
    for t in (0.3,0.7): s.win(((-10.1,5),(-10.1,-5)),t,1.0,1.2,2.9)
    for u in (-5.5,5.5): s.chimney(u,0,8.8,11.0,0.85,mat='trim')  # stuccoed chimneys
    s.steps(Fm,0.5,w=3.2,top=0.65,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.6m/total 10.8m from nomination form/photo proportion/footprint; Overture height not relied on.",photo_credit="NRHP nomination Text/Photos PDF (see README evidence label)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
