#!/usr/bin/env python3
"""St. John the Baptist Roman Catholic Church (200 E. Main St, Newark).
Evidence: Text Sec.7: one-story rectangular church, central entrance tower, three bays south front, red brick American common bond, pilasters forming five side bays flanking circular-arched stained-glass lancets, corner buttresses with corbelled courses/pyramidal roofs, rose window over main door, corbelled cornice, single-bay gabled porch, patterned slate gable roof, square frame cupola/belfry at south end of ridge (originally 50 ft tower). Photo p.1 viewed.
MATCH: Top candidate chosen: exact name, point-in-footprint, score 115, 0 m, 376.6 m2, class church. Identity confident.
Frame u at 0 deg from east; anchor = footprint ring vertex-mean, never
the NRHP point. No procedural generator; explicit dimensions from evidence."""
import math, sys
from pathlib import Path
REF="82002349"; NAME="St. John the Baptist Roman Catholic Church"; GERS="822fd9a6-7215-4d88-b952-2beb093a1d7c"
ANG=0; EAVE=7.0; TOTAL=16.5
WALL=[0.5, 0.28, 0.22, 1]; ROOF=[0.32, 0.34, 0.38, 1]; ACCENT=[0.18, 0.22, 0.34, 1]; TEXTURE="brick"
ANCHOR=(-75.74533214166667, 39.683892166666666)
FOOTPRINTS=[
 {'gersId': '822fd9a6-7215-4d88-b952-2beb093a1d7c', 'version': 2, 'outline': [[-75.7452473, 39.6840213], [-75.7454538, 39.6840068], [-75.7454445, 39.6839593], [-75.7454297, 39.6839593], [-75.7454096, 39.6837994], [-75.7453667, 39.6838004], [-75.7453439, 39.6837839], [-75.7452849, 39.6837932], [-75.7452728, 39.6838117], [-75.7452352, 39.6838138], [-75.745258, 39.6839769], [-75.7452393, 39.68398], [-75.7452473, 39.6840213]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000d000000ab3bbb21b2ef52c03aa28c028ed7434074ebda83b5ef52c0ed1eea888dd74340eb1ed95cb5ef52c0c4a574fa8bd74340e5bdc51eb5ef52c0c4a574fa8bd74340f78777cab4ef52c020031ebd86d74340c2018816b4ef52c0f17e81c586d743407ab1e6b6b3ef52c00304183b86d74340f8ec6fbfb2ef52c0149d1b8986d743404ba6af8cb2ef52c0a30f4c2487d74340fef4faeeb1ef52c0d9c6e93587d7434046459c4eb2ef52c0175c188e8cd74340694c2d00b2ef52c01d8f19a88cd74340ab3bbb21b2ef52c03aa28c028ed74340",-75.74533214166667,39.683892166666666)
T,_th=uv_transform(ANG)

def massing(s):
    s.walls(-8,7,-10.5,13,0,7.0)  # nave, front south v-
    s.roof_gable(-8,7,-10.5,13,7.0,12.2,axis="v",over=0.45)
    s.walls(-2.6,2.1,-12.2,-10.5,0,9.6)  # entrance tower projection
    s.roof_gable(-2.6,2.1,-12.2,-10.5,9.6,11.4,axis="v",over=0.3)
    s.box(-1.7,1.2,-9.5,-6.5,11.6,14.6,mat='roof')  # cupola/belfry at south ridge
    s.pyramid(-0.25,-8,1.9,1.9,14.6,16.5)
def openings(s):
    s.win(((-2.6,-12.2),(2.1,-12.2)),0.5,3.0,6.0,9.2,"disc")  # rose window
    s.win(((-2.6,-12.2),(2.1,-12.2)),0.5,1.9,0.1,3.6,"door")
    for u in (-5.8,5.2): s.win(((u-0.5,-10.5),(u+0.5,-10.5)),0.5,1.0,2.0,5.6,"gothic")
    for v in (-6,-1.5,3,7.5,11):
        s.win(((-8,v-0.5),(-8,v+0.5)),0.5,1.05,1.8,5.9,"gothic")
        s.win(((7,v+0.5),(7,v-0.5)),0.5,1.05,1.8,5.9,"gothic")
    for u in (-4.5,-0.5,3.5): s.win(((u-0.5,13),(u+0.5,13)),0.5,1.0,1.8,5.9,"gothic")
    for u in (-1.0,0.55): s.win(((u-0.35,-9.5),(u+0.35,-9.5)),0.5,0.6,12.3,14.2,"gothic")  # belfry louvers
def refine(s):
    for v in (-8.2,-3.7,0.8,5.3,9.8,12.6):
        s.box(-8.55,-7.95,v-0.35,v+0.35,0,6.2,mat='wall'); s.box(6.95,7.55,v-0.35,v+0.35,0,6.2,mat='wall')
    for u,v in ((-8,-10.5),(7,-10.5),(-8,13),(7,13)):
        s.box(u-0.55,u+0.55,v-0.55,v+0.55,0,7.4,mat='wall'); s.pyramid(u,v,0.65,0.65,7.4,8.4)
    s.roof_gable(-2.2,1.7,-13.6,-12.1,3.8,5.0,axis="v",over=0.15)  # porch
    s.column(-1.9,-13.4,0,3.8,0.13); s.column(1.4,-13.4,0,3.8,0.13)
    s.band(-8,7,-10.5,13,6.6,7.0,mat='trim',off=0.09)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Heights from nomination stories + photo proportions; see README.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
