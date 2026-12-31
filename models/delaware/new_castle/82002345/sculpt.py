#!/usr/bin/env python3
"""Newark Opera House (95 E. Main St., Newark).
Evidence: Text Sec.7: 'four story rectangular building with six bays at the north front facade', brick American common bond first three stories, fourth in mansard roof 'covered with patterned slate shingles', 'northeast corner ... rises to three stories only and has a flat roof', boxed cornice/corbelled brick, segmental-arched 2/2 windows 2nd/3rd stories north+east, first-floor entrances with sidelights/fanlights + storefronts. Photo p.1 viewed: corner view, mansard dormers, storefronts, chimney.
MATCH: REASSIGNED from top a839f2e3 (score 38.1, 1.9 m, 224.5 m2, unnamed slice north of Main St) to named candidate a92360a7 'Newark Opera House' (score 25.0, 68.9 m from NRHP point, 576 m2, 20x31 m): exact Overture name, south side of E. Main at Academy St, six-bay/61-ft frontage and deep rectangular plan fit nomination; NRHP point sits ~70 m west in the north-side storefront row and is not trusted. Identity confident on name+size+corner siting.
Frame u at 0 deg from east; anchor = footprint ring vertex-mean, never
the NRHP point. No procedural generator; explicit dimensions from evidence."""
import math, sys
from pathlib import Path
REF="82002345"; NAME="Newark Opera House"; GERS="a92360a7-ea4d-4f03-bd70-6e609d6f9d85"
ANG=0; EAVE=10.6; TOTAL=14.6
WALL=[0.5, 0.3, 0.24, 1]; ROOF=[0.3, 0.32, 0.36, 1]; ACCENT=[0.15, 0.18, 0.24, 1]; TEXTURE="brick"
ANCHOR=(-75.749608775, 39.683087825)
FOOTPRINTS=[
 {'gersId': 'a92360a7-ea4d-4f03-bd70-6e609d6f9d85', 'version': 2, 'outline': [[-75.7497105, 39.683211], [-75.749732, 39.6829612], [-75.7495152, 39.6829465], [-75.7494774, 39.6832326], [-75.7497105, 39.683211]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000005000000f1bdbf41fbef52c03ca2427573d74340f030ed9bfbef52c0ed37c9456bd74340b7f6990ef8ef52c0763579ca6ad74340d5850e70f7ef52c0d047742a74d74340f1bdbf41fbef52c03ca2427573d74340",-75.749608775,39.683087825)
T,_th=uv_transform(ANG)

def _mansard_l(s):
    # Stage-5: steep patterned-slate mansard (photo: near-vertical skirt with
    # dormers, shallow upper slope, flat top) over an L plan -- full width
    # south of v=8, west part only north of it, so the flat roof is confined
    # to the NE corner the text describes, not a full-depth east strip.
    def ring(d):  # L outline inset by d (concave corner at 5.5,8)
        return [(-9.5+d,-14.5+d),(9.5-d,-14.5+d),(9.5-d,8-d),(5.5-d,8-d),
                (5.5-d,14.5-d),(-9.5+d,14.5-d)]
    for d0,h0,d1,h1 in ((-0.25,10.6,0.85,13.4),(0.85,13.4,2.6,14.6)):
        a,b=ring(d0),ring(d1)
        for k in range(6):
            p,q=a[k],a[(k+1)%6]; r,t=b[(k+1)%6],b[k]
            s.B.roof_quad("roof",(s.T(*p),h0),(s.T(*q),h0),(s.T(*r),h1),(s.T(*t),h1))
    s.prism(ring(2.6),14.54,14.6,mat='roof',cap='roof')  # flat mansard top
def massing(s):
    s.walls(-9.5,9.5,-14.5,14.5,0,10.6)
    _mansard_l(s)
    s.box(5.5,9.5,8,14.5,10.6,10.9,mat='roof')  # NE corner only: 3 stories, flat roof
def openings(s):
    for t in (0.1,0.26,0.42,0.58,0.74,0.9):
        for h in (4.2,7.6): s.win(((-9.5,14.5),(9.5,14.5)),t,1.1,h,h+2.2,"arch")
    for t in (0.12,0.3,0.48,0.66,0.84):
        for h in (4.2,7.6): s.win(((9.5,-14.5),(9.5,14.5)),t,1.1,h,h+2.2,"arch")
    for t in (0.2,0.5,0.8): s.win(((-9.5,14.5),(9.5,14.5)),t,3.2,0.2,3.4)  # storefronts
    s.win(((-9.5,14.5),(9.5,14.5)),0.36,1.6,0.1,3.2,"door"); s.win(((9.5,-14.5),(9.5,14.5)),0.9,1.6,0.1,3.2,"door")
    # Stage-5: dormers on the photographed north and east mansard slopes
    # (east slope stops at the flat NE corner, v<8); none on the west slope.
    for u in (-7.5,-4.5,-1.5,1.5,4.0): s.dormer(u,14.2,'N',10.8,w=1.2,h=2.0,depth=1.6)
    for v in (-11,-6,-1,4): s.dormer(9.2,v,'E',10.8,w=1.2,h=2.0,depth=1.6)
def refine(s):
    s.band(-9.5,9.5,-14.5,14.5,10.25,10.65,mat='trim',off=0.12); s.band(-9.5,9.5,-14.5,14.5,3.55,3.8,mat='trim',off=0.08)
    s.chimney(-6,4,13.5,15.6,w=0.9); s.chimney(2,-8,13.5,15.4,w=0.9)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Heights from nomination stories + photo proportions; see README.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
