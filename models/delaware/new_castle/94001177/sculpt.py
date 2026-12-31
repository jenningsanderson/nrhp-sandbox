#!/usr/bin/env python3
"""Springer--Cranston House, 1015 Stanton Rd. Evidence: NPS Text Sec.7 + Photos viewed (south/west p.1, east p.3, north p.5). Four-bay 2.5-storey coursed rubble stone (near-black Brandywine granite) main block, gable roof, box cornice, 6/9 first + 6/6 second sash, off-centre 6-panel door, plain post shed porch across south, two north gable dormers, stuccoed west gable chimney; two-storey stuccoed rubble service wing protruding south, gable roof. MATCH: top candidate, exact name Springer-Cranston House, score 51.2, dist 13.8m, area 166m2. Footprint hexagon read as main+porch+wing in uv frame at -15deg; wing end follows footprint/photo (text says southwest corner). Anchor=ring vertex-mean, unverified."""
import math, sys
from pathlib import Path
REF="94001177"; NAME="Springer--Cranston House"; GERS="1d92fc0c-9f8e-471f-8d0a-88591459f170"
ANG=-15; EAVE=6.2; TOTAL=9.9
WALL=[0.34, 0.32, 0.3, 1]; ROOF=[0.3, 0.29, 0.28, 1]; ACCENT=[0.14, 0.16, 0.18, 1]; TEXTURE="stone"
ANCHOR=(-75.63837578571429, 39.725888)
FOOTPRINTS=[{'gersId': '1d92fc0c-9f8e-471f-8d0a-88591459f170', 'version': 2, 'outline': [[-75.6383721, 39.7258756], [-75.6383869, 39.7258286], [-75.6383217, 39.7258165], [-75.63828, 39.7259492], [-75.6384354, 39.7259781], [-75.6384623, 39.7258924], [-75.6383721, 39.7258756]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000007000000720ba716dbe852c0717bdd7de9dc4340786cba54dbe852c030c099f3e7dc4340f0744243dae852c0d732198ee7dc4340376c5b94d9e852c0584744e7ebdc4340f5e62620dce852c05d8eb2d9ecdc4340a78efa90dce852c01d35cb0aeadc4340720ba716dbe852c0717bdd7de9dc4340",-75.63837578571429,39.725888)
T,_th=uv_transform(ANG)
def W(s,p,q,ts,w,h0,h1,k="rect"):
    for t in ts: s.win((p,q),t,w,h0,h1,k)

def massing(s):
    # footprint uv: main block north (v0.6..8.5), porch strip south of it,
    # stucco service wing protruding south at east end (u0.7..6.5,v-6.6..0.6)
    s.box(-7.6,6.3,-1.5,8.6,0,0.25,mat='trim'); s.box(0.6,6.6,-6.7,0.7,0,0.25,mat='trim')
    s.walls(-7.5,6.2,0.6,8.5,0,6.2)                       # 2.5-storey stone main
    s.roof_gable(-7.5,6.2,0.6,8.5,6.2,9.0,axis="u",over=0.35)
    s.walls(0.7,6.5,-6.6,0.6,0,5.6,mat='trim')            # stuccoed service wing
    s.roof_gable(0.7,6.5,-6.6,0.6,5.6,7.4,axis="v",over=0.3,gable='trim')
    s.box(-7.5,0.7,-1.4,0.6,0.25,0.45,mat='trim')         # porch deck
    s.roof_shed_v(-7.5,0.7,-1.5,0.6,2.9,3.5,over=0.15)    # plain post shed porch, south
    for u in (-7.2,-4.6,-2.0,0.4): s.column(u,-1.25,0.45,2.9,0.09)
def openings(s):
    # south main: 4-bay, off-centre 6-panel door, 6/9 first, 6/6 second (Sec7)
    W(s,(-7.5,0.6),(0.7,0.6),[0.14,0.62,0.88],0.95,0.9,2.7)
    W(s,(-7.5,0.6),(0.7,0.6),[0.38],1.05,0.45,2.65,"door")
    W(s,(-7.5,0.6),(6.2,0.6),[0.10,0.30,0.50,0.70],0.9,3.9,5.6)
    # north main: 4 bays both floors + door (Photo p.5)
    W(s,(6.2,8.5),(-7.5,8.5),[0.12,0.38,0.62,0.88],0.95,0.9,2.7)
    W(s,(6.2,8.5),(-7.5,8.5),[0.12,0.38,0.62,0.88],0.9,3.9,5.6)
    # gable ends: 2 windows/floor + attic (Photos pp.3,5)
    for u in (-7.5,6.2):
        W(s,(u,0.6),(u,8.5),[0.30,0.70],0.85,0.9,2.6)
        W(s,(u,0.6),(u,8.5),[0.30,0.70],0.85,3.9,5.5)
        W(s,(u,0.6),(u,8.5),[0.35,0.65],0.6,6.9,7.9)
    # wing: south gable window+attic, east 2x2, west 1/floor (Photos pp.1,3)
    W(s,(0.7,-6.6),(6.5,-6.6),[0.5],0.9,0.9,2.6)
    W(s,(0.7,-6.6),(6.5,-6.6),[0.5],0.6,5.9,6.7)
    W(s,(6.5,-6.6),(6.5,0.6),[0.30,0.72],0.85,0.9,2.6)
    W(s,(6.5,-6.6),(6.5,0.6),[0.30,0.72],0.85,3.7,5.2)
    W(s,(0.7,0.6),(0.7,-6.6),[0.45],0.85,0.9,2.6)
    W(s,(0.7,0.6),(0.7,-6.6),[0.45],0.85,3.7,5.2)
def refine(s):
    s.band(-7.5,6.2,0.6,8.5,6.0,6.25,mat='trim',off=0.09)  # box cornice
    s.chimney(-6.9,4.55,7.5,9.9,w=1.15,mat='trim')         # stuccoed west gable stack, Photo p.5
    for u in (-3.6,1.6): s.dormer(u,8.5,"N",6.35,w=1.05,h=1.45,depth=1.5)  # 2 north gable dormers, Sec7
    s.steps(((-7.5,0.6),(0.7,0.6)),0.38,w=1.8,top=0.45,n=2)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Main eave 6.2/ridge 9.0m, chimney 9.9m from 2.5-storey Sec.7 + Photos; Overture height 8.64m consistent with ridge.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
