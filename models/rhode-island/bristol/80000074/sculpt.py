#!/usr/bin/env python3
"""Blithewold (80000074), Bristol County, RI.
Evidence: 45-room English-manor mansion (1907, Kilham & Hopkins), 3-story stucco/stone, servants wing south stucco+half-timbered.
Evidence: Steep truncated slate gable, 3 symmetrically spaced cross-gables, 3rd-story dormers; central stone gable over entrance with wooden porte-cochere.
Evidence: West/water side: flanking gables with 1st+2nd story porches, central brick terrace+porch above.
Evidence: Photo 1 east facade looking WSW: long facade, cross-gables, dormers, tall stone chimneys, light stucco.
Match: REASSIGNED: top-5 candidates (all score30 polygon-overlap) are estate outbuildings SW of NRHP point (323-370m2, 131-154m away); none is the 45-room mansion. Chosen 43916201 'Blithewold Manor House' (named in Overture 2026-12-16.0, v3, h9.13m, ~60x15m N-S plan at Ferry Rd side) by name+size+orientation convergence. Estate outbuildings/gardens flagged, not modelled.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 105 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement; stage-5 fix round after independent judge HELD (see README)."""
import sys
from pathlib import Path
REF="80000074"; NAME='Blithewold'; GERS="43916201-4f81-4980-b12e-dbe4b005e290"
ANG=105; EAVE=9.2; TOTAL=13.4
WALL=[0.82, 0.78, 0.7, 1]; ROOF=[0.32, 0.34, 0.36, 1]; ACCENT=[0.52, 0.5, 0.47, 1]; TEXTURE="stucco"
ANCHOR=(-71.26598413, 41.65408477)
FOOTPRINTS=[
 {'gersId': '43916201-4f81-4980-b12e-dbe4b005e290', 'version': 3, 'outline': [[-71.2659319, 41.6541797], [-71.2659648, 41.6541722], [-71.2660423, 41.6543626], [-71.2662197, 41.6543223], [-71.2661676, 41.6541944], [-71.2661402, 41.6542007], [-71.266065, 41.6540163], [-71.2660946, 41.6540096], [-71.2660658, 41.6539392], [-71.2659819, 41.6539583], [-71.2659263, 41.6538221], [-71.2658726, 41.6538344], [-71.2658189, 41.6538466], [-71.2659068, 41.6540619], [-71.2659193, 41.6540591], [-71.26594, 41.6541098], [-71.2659055, 41.6541177], [-71.2658811, 41.6541233], [-71.2659064, 41.6541855], [-71.2659319, 41.6541797]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000014000000a45d3b0705d151c0829a1029bcd34440c878399105d151c0e77926eabbd34440917648d606d151c0de5c5727c2d3444042435abe09d151c091c547d5c0d344404f50d4e308d151c0f99c60a4bcd34440a8c9e77008d151c099c239d9bcd344400e677e3507d151c085c65dceb6d344401a29a5b107d151c091a22996b6d344406265d93807d151c045c99a47b4d34440fd74f2d805d151c050b9d3e7b4d344405d69beef04d151c076734c71b0d34440c279820e04d151c0f97f7ad8b0d34440288a462d03d151c0e7ccd13eb1d344402d72f49d04d151c0a207e34cb8d34440033862d204d151c05a136635b8d34440b0ac342905d151c01e7fb3deb9d34440e694809804d151c00c9ef820bad34440f847293204d151c09b86f24fbad3444004f3469c04d151c03a02b859bcd34440a45d3b0705d151c0829a1029bcd34440",-71.26598413,41.65408477)
T,_th=uv_transform(ANG)

def build():
    s=UVSculptor(PTS,T,_th)
    # stage-5 fix round (judge HELD 2.50): refit plan to footprint (flanking
    # cross-gables pulled back to east face v~-5, only central projection to
    # v-9.2 at footprint u1.9..9.1, west porches/terrace fill v to ~11.8),
    # fenestrate west facade, densify east grouping, open porches, stone palette.
    # ACCENT is now stone grey; windows use dark slate 'roof' material.
    def pair(seg,uc,h0,h1,w=0.95,du=0.62):
        u0,u1=seg[0][0],seg[1][0]
        for d in (-du,du): s.win(seg,(uc+d-u0)/(u1-u0),w,h0,h1,mat='roof')
    def single(seg,uc,h0,h1,w=1.0):
        u0,u1=seg[0][0],seg[1][0]; s.win(seg,(uc-u0)/(u1-u0),w,h0,h1,mat='roof')
    # massing
    s.walls(-13,15,-5,9,0,9.2); s.walls(15,30,-4.2,9,0,9.2)
    # truncated slate roof: slopes to a flat top v0.8..3.2 at 13.2m
    s.B.roof_quad('roof',(s.T(-13.35,-5.35),9.2),(s.T(30.35,-5.35),9.2),(s.T(30.35,0.8),13.2),(s.T(-13.35,0.8),13.2))
    s.B.roof_quad('roof',(s.T(30.35,9.35),9.2),(s.T(-13.35,9.35),9.2),(s.T(-13.35,3.2),13.2),(s.T(30.35,3.2),13.2))
    s.B.roof_quad('roof',(s.T(-13.35,0.8),13.2),(s.T(30.35,0.8),13.2),(s.T(30.35,3.2),13.2),(s.T(-13.35,3.2),13.2))
    for u in (-13,30):
        pts=[(u,-5,9.2),(u,9,9.2),(u,3.2,13.2),(u,0.8,13.2)]
        for i in (1,2): s.B.g.triangle('wall',P(s.T(pts[0][0],pts[0][1]),pts[0][2]),P(s.T(pts[i][0],pts[i][1]),pts[i][2]),P(s.T(pts[i+1][0],pts[i+1][1]),pts[i+1][2]))
    s.walls(-29,-13,-5.8,3,0,7.6); s.roof_gable(-29,-13,-5.8,3,7.6,10.6,axis='u',over=0.3)
    # cross-gables: flanking faces at east wall, central stone projection only
    for cu,face in ((-8,-5.4),(19,-4.6)):
        s.walls(cu-3.2,cu+3.2,face,-3.5,0,9.2)
        s.roof_gable(cu-3.2,cu+3.2,face-0.3,2.5,9.2,12.6,axis='v',over=0.3)
    s.walls(1.9,9.1,-9.2,-3.5,0,9.2,mat='accent')
    s.roof_gable(1.9,9.1,-9.5,2.5,9.2,12.8,axis='v',over=0.3,gable='accent')
    # east facade: triple peak + paired sash on each cross-gable
    for cu,face in ((-8,-5.4),(5.5,-9.2),(19,-4.6)):
        seg=((cu-3.2,face),(cu+3.2,face))
        for d in (-1.35,0,1.35): single(seg,cu+d,7.5,9.0,w=0.8)
        single(seg,cu,9.9,11.3,w=0.8)
        for h0,h1 in ((1.0,3.2),(4.2,6.6)): pair(seg,cu,h0,h1,w=1.0,du=0.85)
    # main east wall bays between gables (paired, regular rhythm)
    for u in (-2.6,0.2,12.3,14.6):
        for h0,h1 in ((1.0,3.2),(4.2,6.6)): pair(((-13,-5),(15,-5)),u,h0,h1)
    for u in (24.6,28.0):
        for h0,h1 in ((1.0,3.2),(4.2,6.6)): pair(((15,-4.2),(30,-4.2)),u,h0,h1)
    for u in (-2.6,12.3,24.6): s.dormer(u,-4.5,'S',8.6,w=1.1,h=1.3,depth=1.6)
    # entrance + wooden porte-cochere with gabled roof and four posts
    s.win(((1.9,-9.2),(9.1,-9.2)),0.5,1.9,0.15,3.2,'door')
    s.roof_gable(2.6,8.4,-12.3,-8.9,3.7,5.0,axis='v',over=0.25,gable='roof')
    s.box(2.8,8.2,-12.1,-11.8,3.35,3.7,mat='roof')
    for u,v in ((3.0,-11.9),(8.0,-11.9),(3.0,-9.6),(8.0,-9.6)): s.column(u,v,0,3.5,r=0.15,mat='roof')
    s.steps(((2,-9.2),(9,-9.2)),0.5,w=3.0,top=0.5,n=3)
    # west (water) facade: paired windows both stories, third-story rhythm, dormers
    wseg=((30,9),(-13,9))
    for u in (-11,-8,-4.5,-1.5,1.5,9.5,12.5,15.5,19,23,26,29):
        for h0,h1 in ((1.0,3.2),(4.2,6.6)): pair(wseg,u,h0,h1)
    for u in (-11,-7.8,-4.6,-1.4,1.8,5.0,8.2,11.4,14.6,17.8,21,24.2,27.4):
        single(wseg,u,7.5,8.9,w=0.9)
    pair(wseg,5.5,4.2,6.6,w=1.0,du=0.85)
    for u in (4.2,6.8): s.win(wseg,(30-u)/43,1.2,0.15,3.2,'door')
    for u in (-4,2,12,26): s.dormer(u,8.5,'N',8.6,w=1.1,h=1.3,depth=1.6)
    # end walls
    for v in (-2,1,4,7):
        for h0,h1 in ((1.0,3.2),(4.2,6.6)):
            s.win(((30,9),(30,-4.2)),(9-v)/13.2,1.1,h0,h1,mat='roof')
    for v in (-3.5,-0.5,1.8):
        for h0,h1 in ((1.1,3.0),(4.2,6.2)):
            s.win(((-29,3),(-29,-5.8)),(3-v)/8.8,1.1,h0,h1,mat='roof')
    # servants wing windows both elevations + dormers
    for u in (-26.5,-23,-19.5,-16):
        for h0,h1 in ((1.1,3.0),(4.2,6.2)):
            single(((-29,-5.8),(-13,-5.8)),u,h0,h1,w=1.1)
            single(((-13,3),(-29,3)),u,h0,h1,w=1.1)
    for u in (-24,-18): s.dormer(u,-5.0,'S',7.0,w=1.0,h=1.2,depth=1.4)
    # open two-story west porches under flanking gables (footprint v to ~11)
    for cu,v1 in ((-8,11.3),(19,11.8)):
        s.box(cu-3.4,cu+3.4,9,v1,0,0.45,mat='trim')
        s.box(cu-3.4,cu+3.4,9,v1,3.25,3.5,mat='trim')
        s.box(cu-3.6,cu+3.6,8.9,v1+0.2,6.55,6.9,mat='roof')
        for u in (cu-3.1,cu,cu+3.1):
            s.column(u,v1-0.3,0.45,3.25,r=0.13); s.column(u,v1-0.3,3.5,6.55,r=0.13)
        s.rail(((cu-3.4,v1),(cu+3.4,v1)),0.45,1.3,n=11)
        s.rail(((cu-3.4,v1),(cu+3.4,v1)),3.5,4.35,n=11)
    # north-west terrace deck to footprint edge + central brick terrace/porch above
    s.box(23,30,9,11.8,0,0.45,mat='trim'); s.rail(((23,11.8),(30,11.8)),0.45,1.3,n=11)
    s.box(2,9,9,11.2,0,0.5,mat='accent')
    for u in (2.4,5.5,8.6): s.column(u,10.9,0.5,3.6,r=0.13)
    s.box(1.8,9.2,8.9,11.4,3.6,3.9,mat='roof')
    s.rail(((2,11.2),(9,11.2)),0.5,1.35,n=11)
    # materials: stone base/cornice, half-timbering, stone chimneys
    s.band(-13,30,-5,9,0,0.8,mat='accent',off=0.08); s.band(-29,-13,-5.8,3,0,0.8,mat='accent',off=0.08)
    s.band(-13,30,-5,9,8.7,9.2,mat='trim',off=0.1)
    for u in range(-28,-13,2):
        s.box(u-0.11,u+0.11,-5.95,-5.65,0,7.6,mat='roof'); s.box(u-0.11,u+0.11,2.85,3.15,0,7.6,mat='roof')
    s.band(-29,-13,-5.8,3,3.55,3.8,mat='roof',off=0.07); s.band(-29,-13,-5.8,3,6.9,7.15,mat='roof',off=0.07)
    for t in (0.14,0.39,0.64,0.89):
        s.B.poly(s.T(-29,-5.8),s.T(-13,-5.8),t,2.0,[(-.5,3.9),(-.32,3.9),(.5,6.7),(.32,6.7)],'roof',0.09)
        s.B.poly(s.T(-13,3),s.T(-29,3),t,2.0,[(-.5,3.9),(-.32,3.9),(.5,6.7),(.32,6.7)],'roof',0.09)
    for u in (-22,-2,14,27): s.chimney(u,2,9.0,14.6,w=1.3,mat='accent')
    s.chimney(5.5,-6.5,9.0,13.8,w=1.1,mat='accent')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 9.2m/ridge 13.4m: 3-story stucco mansion, steep truncated slate gable in photo; Overture height 9.13m corroborates eave scale.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
