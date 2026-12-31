#!/usr/bin/env python3
"""Zion African Methodist Episcopal Church (Center St., Camden).
Evidence: NPS Text Sec.7 + Photos pp.1,3 viewed. 1845/rebuilt 1889 one-story Classical Revival frame church 28'3 wide x 36'2 long (8.6x11.0m), gable-front facing north, white weatherboard, box cornice with partial returns, covered lunette in front gable, 6/6 coloured-glass sash (east of entrance; west counterpart covered), c.1940 stucco narthex with mimicking gable roof + bathroom addition west of entrance, three 6/6 coloured-glass windows each east/west side, asphalt roof, two interior chimney stacks through east/west roof slopes, brick foundation, painted 'ZION A.M.E. CHURCH' lettering not modelled. MATCH: top candidate, exact Overture name 'Zion A.M.E. Church', religious/church, dist 16.8m, 115.6m2; outline = nave + north narthex/bathroom protrusion. Anchor unverified.
Frame u at -15 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="94001388"; NAME='Zion African Methodist Episcopal Church'; GERS="c1be58f6-f72b-40ca-b8ef-62d8d463a627"
ANG=-15; EAVE=3.8; TOTAL=7.4
WALL=[0.92, 0.9, 0.86, 1]; ROOF=[0.28, 0.27, 0.27, 1]; ACCENT=[0.35, 0.3, 0.45, 1]; TEXTURE="weatherboard"
ANCHOR=(-75.55113364285715, 39.11718052857143)
FOOTPRINTS=[
 {'gersId': 'c1be58f6-f72b-40ca-b8ef-62d8d463a627', 'version': 2, 'outline': [[-75.5512063, 39.1171298], [-75.5511075, 39.1171071], [-75.5510693, 39.1172074], [-75.5510953, 39.1172133], [-75.551089, 39.1172298], [-75.5511618, 39.1172465], [-75.5512063, 39.1171298]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000700000059f6c9f646e352c08a31fa1bfe8e43402445645845e352c090508e5dfd8e434018552bb844e352c0b2eceea6008f4340ad9e382545e352c000146dd8008f4340dd0bcc0a45e352c0ed8ed662018f43407d73243c46e352c00589edee018f434059f6c9f646e352c08a31fa1bfe8e4340",-75.55113364285715,39.11718052857143)
T,_th=uv_transform(ANG)

def massing(s):
    s.box(-4.6,4.6,-7.3,6.4,0,0.35,mat='trim')
    s.walls(-4.4,4.4,-7.2,3.8,0,3.8)  # nave 8.8x11.0m
    s.roof_gable(-4.4,4.4,-7.2,3.8,3.8,7.2,axis="v",over=0.4)
    s.walls(-1.2,2.2,3.8,6.3,0,2.8)  # stucco narthex, mimicking gable
    s.roof_gable(-1.2,2.2,3.8,6.3,2.8,4.8,axis="v",over=0.25)
    s.walls(-4.4,-1.2,3.8,5.9,0,2.5)  # bathroom addition west of entrance
    s.roof_shed_v(-4.4,-1.2,3.8,5.9,3.1,2.5,over=0.2)
def openings(s):
    for v in (-5.2,-2.2,0.8):  # three 6/6 coloured-glass windows each side
        s.win(((-4.4,v+0.45),(-4.4,v-0.45)),0.5,0.9,1.0,3.2)
        s.win(((4.4,v-0.45),(4.4,v+0.45)),0.5,0.9,1.0,3.2)
    s.win(((2.8,3.8),(3.9,3.8)),0.5,0.9,1.0,3.2)  # east of entrance
    s.win(((-0.2,6.3),(1.4,6.3)),0.5,1.5,0.35,2.5,"door")  # double doors
    s.win(((-0.5,3.8),(0.5,3.8)),0.5,0.95,5.3,6.1,"arch")  # covered lunette, front gable
    s.win(((-3.3,5.9),(-2.5,5.9)),0.5,0.7,1.1,2.3)
    s.win(((-1.0,-7.2),(0.0,-7.2)),0.5,0.9,1.2,3.0); s.win(((1.2,-7.2),(2.2,-7.2)),0.5,0.9,1.2,3.0)
    s.steps(((-0.2,6.3),(1.4,6.3)),0.5,w=1.8,top=0.35,n=3)
def refine(s):
    s.chimney(-2.3,-1.2,4.8,7.4,w=0.7,mat='trim'); s.chimney(2.3,-1.2,4.8,7.4,w=0.7,mat='trim')  # stacks through roof slopes
    s.band(-4.4,4.4,-7.2,3.8,3.58,3.82,mat='trim',off=0.09)  # box cornice
    s.band(-1.2,2.2,3.8,6.3,2.62,2.82,mat='trim',off=0.07)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 3.8/ridge 7.2m (Photos, steep gable), chimneys 7.4m, narthex ridge 4.8m; Overture height 4.34m below ridge, not total.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
