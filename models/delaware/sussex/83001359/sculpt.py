#!/usr/bin/env python3
"""Egglinton Hall (700 SE 2nd St., Milford).
Evidence: NPS Text Section 7 + Photos viewed. 2-story 5-bay center-hall frame main block (1828+, north) with 1-story rear wing (original c.1790 house), gable roof 3 regularly spaced dormers + interior gable-end chimneys, plain box cornice partial returns, 6/6 sash, center 2-story Greek Revival portico paired thin Doric columns with 2nd-floor door, wing gable dormers + two massive chimneys. Photos pp.1,3 viewed (duplicate front views, portico/dormers/shutters).
MATCH: top candidate chosen (score>=34); footprint L = main block north + rear wing south-west, splits follow outline notch. Portico protrudes north of ML outline (porch roof not captured). Anchor unverified.
Frame u at -8 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="83001359"; NAME="Egglinton Hall"; GERS="aeb67805-dbe2-4af8-b2ad-e66d7e6b3479"
ANG=-8; EAVE=6.6; TOTAL=11.0
WALL=[0.94, 0.92, 0.87, 1]; ROOF=[0.38, 0.36, 0.34, 1]; ACCENT=[0.14, 0.2, 0.17, 1]; TEXTURE="clapboard"
ANCHOR=(-75.42054393333333, 38.90956695)
FOOTPRINTS=[
 {'gersId': 'aeb67805-dbe2-4af8-b2ad-e66d7e6b3479', 'version': 4, 'outline': [[-75.4206499, 38.9095233], [-75.4206342, 38.9095214], [-75.4206515, 38.9094346], [-75.4205441, 38.9094216], [-75.4205329, 38.9094779], [-75.4205392, 38.9094787], [-75.4205122, 38.909614], [-75.4204195, 38.9096028], [-75.4204054, 38.9096733], [-75.4205102, 38.909686], [-75.4205117, 38.9096786], [-75.4206164, 38.9096912], [-75.4206499, 38.9095233]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000d00000034e48eedebda52c099396e426b7443401025b5abebda52c08e017e326b744340dbe044f4ebda52c0e86c5c5a68744340a601cd31eada52c054234fed677443401719d302eada52c0a67796c569744340e7ab3f1deada52c04d744ccc697443406ba400ace9da52c0ebfd463b6e74434071c63027e8da52c0ce2c53dd6d744340f5030dece7da52c0afc5b82c707443409a289da3e9da52c085d041977074434077c5e7a9e9da52c07f6f2e5970744340528a0c61ebda52c0c0bae0c27074434034e48eedebda52c099396e426b744340",-75.42054393333333,38.90956695)
T,_th=uv_transform(ANG)

def massing(s):
    s.box(-8.1,10.4,5.3,13.6,0,0.4,mat='trim'); s.box(-7.6,2.1,-15.6,5.4,0,0.4,mat='trim')
    s.walls(-8.0,10.3,5.4,13.5,0,6.6)  # 2-story 5-bay main block, front north v=13.5
    s.roof_gable(-8.0,10.3,5.4,13.5,6.6,9.9,axis="u",over=0.4)
    s.walls(-7.5,2.0,-15.5,5.4,0,4.3)  # 1-story rear wing = original c.1790 house
    s.roof_gable(-7.5,2.0,-15.5,5.4,4.3,7.1,axis="v",over=0.4)
def openings(s):
    for u in (-6.0,-2.6,4.9,8.3):
        s.win(((-8.0,13.5),(10.3,13.5)),(u+8)/18.3,1.05,1.0,2.9)
        s.win(((-8.0,13.5),(10.3,13.5)),(u+8)/18.3,1.05,4.0,5.9)
    s.win(((-8.0,13.5),(10.3,13.5)),(1.15+8)/18.3,1.5,0.4,3.0,"door")
    s.win(((-8.0,13.5),(10.3,13.5)),(1.15+8)/18.3,1.3,3.6,6.0,"door")  # 2nd-floor porch door
    for v in (7.5,10.5):
        s.win(((10.3,5.4),(10.3,13.5)),(v-5.4)/8.1,1.0,4.0,5.9)
        s.win(((-8.0,13.5),(-8.0,5.4)),(13.5-v)/8.1,1.0,4.0,5.9)
    for v in (-12.0,-7.0,-2.0,2.5):
        s.win(((2.0,-15.5),(2.0,5.4)),(v+15.5)/20.9,0.95,1.1,2.9)
        s.win(((-7.5,5.4),(-7.5,-15.5)),(5.4-v)/20.9,0.95,1.1,2.9)
    s.win(((-7.5,-15.5),(2.0,-15.5)),0.5,1.2,0.4,2.7,"door")
def refine(s):
    for u in (-4.4,1.15,6.7): s.dormer(u,12.7,'N',6.4,w=1.15,h=1.5,depth=1.7)  # 3 regularly spaced dormers
    for v in (-10.0,-4.0,1.5):
        s.dormer(1.3,v,'E',4.1,w=1.0,h=1.3,depth=1.5); s.dormer(-6.8,v,'W',4.1,w=1.0,h=1.3,depth=1.5)
    # 2-story portico, paired thin Doric columns, balcony
    s.box(-0.7,3.0,13.5,15.9,0,0.4,mat='trim'); s.box(-0.7,3.0,13.5,15.9,3.35,3.6,mat='trim')
    s.roof_gable(-0.7,3.0,13.5,15.9,6.6,8.3,axis="v",over=0.25)
    for u in (-0.45,-0.15,2.45,2.75):
        s.column(u,15.65,0.4,3.35,0.11); s.column(u,15.65,3.6,6.6,0.11)
    s.rail(((-0.45,15.65),(2.75,15.65)),3.6,4.5,n=10)
    s.steps(((-0.2,15.9),(2.5,15.9)),0.5,w=2.0,top=0.4,n=2)
    s.chimney(-7.6,9.45,6.6,11.0,w=0.95); s.chimney(9.9,9.45,6.6,11.0,w=0.95)  # interior gable-end, main
    s.chimney(-2.75,-14.8,5.5,8.4,w=1.15); s.chimney(-2.75,0.5,5.5,8.4,w=1.15)  # massive wing chimneys
    s.band(-8.0,10.3,5.4,13.5,6.3,6.6,mat='trim',off=0.1)  # plain box cornice, partial returns
    for u in (-6.0,-2.6,4.9,8.3):
        for h0,h1 in ((1.0,2.9),(4.0,5.9)):
            s.box(u-0.82,u-0.58,13.5,13.62,h0,h1,mat='accent'); s.box(u+0.58,u+0.82,13.5,13.62,h0,h1,mat='accent')

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Main eave 6.6/ridge 9.9, chimneys 11.0, wing eave 4.3/ridge 7.1 from photos; Overture height 3.76 not used.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
