#!/usr/bin/env python3
"""Broom, Jacob, House (74000602). Evidence: NPS Text Sec.7 + Photos p.1 viewed. Broom section (1795) four bays, 2.5 storeys, left-hand portion incl. main entrance; large later wing on south side designed to harmonize, plain vernacular, dormers on Broom section. MATCH top, name Jacob Broom House, point-in-footprint, score 106.2. Footprint = whole extant mansion (Broom west block + south/east wing); both modelled as extant form, wing flagged later addition, not original Broom fabric. Anchor unverified.
Frame u at 26 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean (closing vertex included), never the NRHP point. Bespoke, no generator."""
import math, sys
from pathlib import Path
REF="74000602"; NAME="Broom, Jacob, House"; GERS="195e2685-fc12-4a23-b96d-cfbf6f754242"
ANG=26; EAVE=7.0; TOTAL=10.2
WALL=[0.85, 0.8, 0.7, 1]; ROOF=[0.28, 0.29, 0.32, 1]; ACCENT=[0.12, 0.16, 0.14, 1]; TEXTURE="stucco"
ANCHOR=(-75.57837203333332, 39.780186533333335)
FOOTPRINTS=[
 {'gersId': '195e2685-fc12-4a23-b96d-cfbf6f754242', 'version': 2, 'outline': [[-75.5785518, 39.7801905], [-75.5785097, 39.7801245], [-75.5783646, 39.7801792], [-75.5783149, 39.7801013], [-75.5781158, 39.7801763], [-75.5781756, 39.78027], [-75.578366, 39.7801981], [-75.5783981, 39.7802484], [-75.5785518, 39.7801905]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000009000000af0221fe06e552c030134548dde34340cd7a8c4d06e552c078279f1edbe34340818af4ec03e552c07d827ae9dce3434087927f1c03e552c09688015cdae34340429369d9ffe452c0a1ce26d1dce3434017563bd400e552c064062ae3dfe3434093c7d3f203e552c05ff30588dde3434063e4767904e552c0cf60f82ddfe34340af0221fe06e552c030134548dde34340",-75.57837203333332,39.780186533333335)
T,_th=uv_transform(ANG)

def massing(s):
    s.walls(-15.3,-0.7,-0.1,8.0,0,7.0); s.roof_gable(-15.3,-0.7,-0.1,8.0,7.0,10.0,axis="u",over=0.35)
    s.walls(-1.4,17.5,-9.7,1.8,0,5.8); s.roof_gable(-1.4,17.5,-9.7,1.8,5.8,8.8,axis="u",over=0.35)
    s.box(-11.2,-5.8,-2.4,-0.05,3.05,3.28,mat='trim')  # flat entrance-porch roof, Photo
def openings(s):
    W=lambda p,q,ts,w,h0,h1,k="rect": [s.win((p,q),t,w,h0,h1,k) for t in ts]
    for u in (-13.6,-10.9,-6.2,-3.4):
        s.win(((u-0.55,-0.1),(u+0.55,-0.1)),0.5,1.05,1.0,2.85); s.win(((u-0.55,-0.1),(u+0.55,-0.1)),0.5,1.05,4.25,6.25)
        s.box(u-0.98,u-0.58,-0.30,-0.08,1.0,2.85,mat='accent'); s.box(u+0.58,u+0.98,-0.30,-0.08,1.0,2.85,mat='accent')
    s.win(((-9.1,-0.1),(-7.9,-0.1)),0.5,1.15,0.1,2.85,"door")
    W((-1.4,-9.7),(17.5,-9.7),[0.14,0.30,0.46,0.62,0.78,0.92],1.05,0.95,2.75); W((-1.4,-9.7),(17.5,-9.7),[0.14,0.30,0.46,0.62,0.78,0.92],1.05,3.85,5.45)
    W((-0.7,8.0),(-15.3,8.0),[0.18,0.42,0.66,0.88],1.05,1.0,2.85); W((-0.7,8.0),(-15.3,8.0),[0.18,0.42,0.66,0.88],1.05,4.25,6.25)
    W((17.5,1.8),(-1.4,1.8),[0.15,0.38,0.62,0.85],1.05,0.95,2.75); W((17.5,1.8),(-1.4,1.8),[0.15,0.38,0.62,0.85],1.05,3.85,5.45)
    W((-15.3,8.0),(-15.3,-0.1),[0.35,0.65],1.0,1.0,2.85); W((-15.3,8.0),(-15.3,-0.1),[0.35,0.65],1.0,4.25,6.25)
    W((17.5,-9.7),(17.5,1.8),[0.35,0.65],1.0,0.95,2.75); W((17.5,-9.7),(17.5,1.8),[0.5],1.0,3.85,5.45)
def refine(s):
    s.band(-15.3,-0.7,-0.1,8.0,6.72,7.0,mat='trim',off=0.11); s.band(-1.4,17.5,-9.7,1.8,5.55,5.8,mat='trim',off=0.10)
    s.dormer(-11.5,-0.1,"S",7.35,w=1.1,h=1.25,depth=1.5); s.dormer(-4.5,-0.1,"S",7.35,w=1.1,h=1.25,depth=1.5)
    for u in (3.5,8.5,13.5): s.dormer(u,-9.7,"S",6.05,w=1.05,h=1.15,depth=1.6)
    s.chimney(-13.5,3.95,8.8,10.6,w=1.0); s.chimney(-2.5,3.95,8.8,10.6,w=1.0); s.chimney(15.5,-3.95,7.6,9.4,w=0.95)
    for u in (-10.9,-8.5,-6.1): s.column(u,-2.2,0,3.05,0.10)
    s.steps(((-11.2,-2.4),(-5.8,-2.4)),0.5,w=2.2,top=0.3,n=2)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Broom section eave 7.0/ridge 10.0 m (2.5 storeys, Text); south wing eave 5.8/ridge 8.8; Overture height 6.09 m near wing eave, not total.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
