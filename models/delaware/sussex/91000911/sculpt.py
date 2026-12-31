#!/usr/bin/env python3
"""Teddy's Tavern (E side Du Pont Blvd., Ellendale), 1923 Blue Hen Garage. Evidence: NPS Text Sec.7 + Photos 1-15 viewed (1991 exterior Photos 4-6, historic ca.1925 Photos 1-3). One-story Mission-Spanish Colonial Revival, polychrome brick Flemish bond, low gable hidden by stepped west parapet, flat drive-in porch on four massive conical brick/concrete columns with exposed rafter ends, five symmetric west bays (centre glass block, flanking entrances, outer barred multi-pane), rear/SE addition and walk-in cooler, NW brick + SE white chimneys. MATCH: top candidate, exact Overture name, score 46.8, dist 18.2 m, area 265.2 m2; L footprint = porch west strip + main block + SE addition. Anchor unverified.
Frame u at 0 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="91000911"; NAME="Teddy's Tavern"; GERS="076b5f70-f939-4458-94fb-0929ee728761"
ANG=0; EAVE=3.6; TOTAL=5.0
WALL=[0.45, 0.3, 0.24, 1]; ROOF=[0.25, 0.23, 0.22, 1]; ACCENT=[0.18, 0.22, 0.24, 1]; TEXTURE="brick"
ANCHOR=(-75.43842892857143, 38.814861771428575)
FOOTPRINTS=[
 {'gersId': '076b5f70-f939-4458-94fb-0929ee728761', 'version': 2, 'outline': [[-75.4383882, 38.8149106], [-75.4385726, 38.8149087], [-75.4385704, 38.8147779], [-75.438347, 38.8147803], [-75.4383486, 38.8148724], [-75.4383875, 38.8148719], [-75.4383882, 38.8149106]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000007000000f37c618d0edc52c0f51494fd4e684340fd7acf9211dc52c0e9dca3ed4e684340983f958911dc52c0750069a44a6843402e5393e00ddc52c069f68ab84a684340d54f49e70ddc52c0de3422bd4d6843406ade718a0edc52c0f676f0b84d684340f37c618d0edc52c0f51494fd4e684340",-75.43842892857143,38.814861771428575)
T,_th=uv_transform(ANG)

def massing(s):
    s.box(-12.55,-8.35,-9.25,5.45,0,0.25,mat='trim')   # porch slab / concrete at grade
    s.box(-8.75,3.65,-9.25,5.45,0,0.25,mat='trim')
    s.box(3.4,7.15,-9.15,1.25,0,0.25,mat='trim')
    s.walls(-8.6,3.5,-9.1,5.3,0,3.6)                    # one-story main block
    s.roof_gable(-8.6,3.5,-9.1,5.3,3.6,5.0,axis="u",over=0.3)  # low gable hidden by west parapet
    s.walls(3.5,7.0,-9.0,1.1,0,3.1)                     # rear / southeast addition + cooler
    s.box(3.35,7.15,-9.15,1.25,3.1,3.35,mat='roof')     # flat addition roof
    s.box(-12.5,-8.4,-9.2,5.4,3.05,3.3,mat='roof')      # flat drive-in porch roof
    for v in (-8.2,-3.4,1.4,4.7):                       # four massive conical brick columns
        s.cyl(-12.05,v,0.46,0.2,3.05,mat='wall',seg=14)
        s.box(-12.55,-11.55,v-0.5,v+0.5,2.72,3.05,mat='wall')  # stretcher-on-end capital
def openings(s):
    west=((-8.6,-9.1),(-8.6,5.3))  # five symmetric bays, v=-7.8,-4.85,-1.9,1.05,4.0
    for v in (-7.8,4.0): s.win(west,(v+9.1)/14.4,1.9,0.85,2.75)       # outer barred multi-pane
    for v in (-4.85,1.05): s.win(west,(v+9.1)/14.4,1.15,0.1,2.75,"door")  # package store / tavern
    s.win(west,0.5,1.7,0.95,2.75)                                     # centre glass-block window
    north=((-8.6,5.3),(3.5,5.3))
    for t in (0.28,0.55,0.82): s.win(north,t,1.0,1.0,2.6)             # Photo 4 north windows
    south=((3.5,-9.1),(-8.6,-9.1))
    for t in (0.3,0.68): s.win(south,t,1.0,1.0,2.6)
    east=((7.0,-9.0),(7.0,1.1))
    for t in (0.3,0.7): s.win(east,t,0.95,1.0,2.5)
    s.win(((3.5,1.1),(7.0,1.1)),0.5,0.95,1.0,2.5)
def refine(s):
    # stepped Mission parapet on the west facade (historic + 1991 photos)
    for v0,v1,h in ((-9.1,-5.5,4.0),(-5.5,-3.2,4.5),(-3.2,-0.6,5.0),(-0.6,1.7,4.5),(1.7,5.3,4.0)):
        s.box(-8.88,-8.42,v0,v1,3.55,h,mat='wall')
    for i in range(13):  # exposed rafter ends under porch roof, west edge
        v=-8.9+i*1.18; s.box(-12.75,-12.35,v-0.09,v+0.09,2.78,3.06,mat='trim')
    s.chimney(-7.9,4.65,3.4,5.35,w=0.85,mat='wall')      # NW brick chimney
    s.chimney(6.25,-8.15,3.3,4.65,w=0.75,mat='trim')     # SE white-painted chimney
    s.band(-8.6,3.5,-9.1,5.3,3.38,3.6,mat='trim',off=0.07)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"One-story eave 3.6 m, parapet/ridge 5.0 m from Photos 4-6 proportions; Overture height 3.27 m is porch/eave scale, not parapet.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
