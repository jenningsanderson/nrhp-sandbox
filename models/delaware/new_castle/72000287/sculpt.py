#!/usr/bin/env python3
"""Rotheram Mill House (318 Harmony Rd., Newark).
Evidence: NPS Text Sec.7 + Photos viewed (front NE exterior, south exterior, NE wall detail). Originally c.1740 storey-and-a-half gambrel brick, raised 1740-1775 to full second storey with attic; front Flemish bond with black headers, pent eaves converted from eaves, stone kitchen adjoining (in poor repair 1775) with three-flue chimney, fireplaces at each end, side doors converted to windows, later two-over-two windows, low pillared porches front/back added later, roof burned/replaced c.1930. Photos: two-storey brick main block, pent-eave band between floors, central door, shuttered sash, end chimneys, lower kitchen ell to west with its own chimney. MATCH: Top candidate chosen: exact name 'Rotheram Mill House', score 52.4, dist 12.6 m, area 191.7 m2. Footprint L-shape reads as main block (east, u-0.5..10.1, v-9.2..3.1 in frame at 37.6 deg) + kitchen ell (west/north, u-6.4..2.8, v-4.8..6.9); front NE is the +u face. Anchor unverified.
Frame u at 37.6 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. No Mapillary used; NPS photos sufficient."""
import math, sys
from pathlib import Path
REF="72000287"; NAME="Rotheram Mill House"; GERS="7f7a2dc2-ae4d-41a3-93ea-227434a4f125"
ANG=37.6; EAVE=6.2; TOTAL=9.4
WALL=[0.62, 0.42, 0.34, 1]; ROOF=[0.3, 0.3, 0.32, 1]; ACCENT=[0.15, 0.18, 0.16, 1]; TEXTURE="brick"
ANCHOR=(-75.69450632307692, 39.696880307692304)
FOOTPRINTS=[
 {'gersId': '7f7a2dc2-ae4d-41a3-93ea-227434a4f125', 'version': 2, 'outline': [[-75.6945914, 39.6968707], [-75.6945498, 39.6968294], [-75.694523, 39.6968418], [-75.6945069, 39.6968273], [-75.694476, 39.6968438], [-75.6944452, 39.6968119], [-75.6943495, 39.6968691], [-75.6944331, 39.6969563], [-75.6945028, 39.6969181], [-75.6945216, 39.6969377], [-75.6945431, 39.6969377], [-75.6945793, 39.696913], [-75.6945605, 39.6968872], [-75.6945914, 39.6968707]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000e0000004dc57c2f74ec52c03305210f33d94340601c018173ec52c016f2adb431d9434078d4981073ec52c02ebeb21c32d943402a9611cd72ec52c0e13a10a331d94340d7f6764b72ec52c0cfb5792d32d943404fb747ca71ec52c058fbe02131d943409d9fe23870ec52c0e60bb50133d94340a270879771ec52c0de9e31dd35d94340bf3edfbb72ec52c0c7bebf9c34d943406697b90a73ec52c0bb6c2a4135d94340660ae76473ec52c0bb6c2a4135d94340a17ebcfc73ec52c02194f77134d94340fa25e2ad73ec52c021808a9933d943404dc57c2f74ec52c03305210f33d94340",-75.69450632307692,39.696880307692304)
T,_th=uv_transform(ANG)

def massing(s):
    s.box(-0.7,10.3,-9.4,3.3,0,0.35,mat='trim'); s.box(-6.6,3.0,-5.0,7.1,0,0.35,mat='trim')
    s.walls(-0.5,10.1,-9.2,3.1,0,6.2)  # main brick block, front NE (+u)
    s.roof_gable(-0.5,10.1,-9.2,3.1,6.2,9.4,axis="v",over=0.4)
    s.walls(-6.4,2.8,-4.8,6.9,0,4.6,mat='trim')  # stone kitchen ell, west/north (pale stone tone)
    s.roof_gable(-6.4,2.8,-4.8,6.9,4.6,7.2,axis="v",over=0.35)
def openings(s):
    W=lambda seg,ts,w,h0,h1,k="rect": [s.win(seg,t,w,h0,h1,k) for t in ts]
    W(((10.1,-9.2),(10.1,3.1)),[0.12,0.32,0.68,0.88],1.0,0.9,2.7)  # front ground sash
    W(((10.1,-9.2),(10.1,3.1)),[0.5],1.15,0.1,2.75,"door")  # central front door
    W(((10.1,-9.2),(10.1,3.1)),[0.2,0.5,0.8],1.0,3.9,5.7)  # front upper, 3-bay raised storey
    W(((-0.5,3.1),(-0.5,-9.2)),[0.25,0.55,0.85],0.95,1.0,2.6)
    W(((-0.5,3.1),(-0.5,-9.2)),[0.3,0.7],0.95,3.9,5.6)
    W(((10.1,3.1),(-0.5,3.1)),[0.5],0.8,4.6,6.0); W(((-0.5,-9.2),(10.1,-9.2)),[0.5],0.8,4.6,6.0)  # gable attic
    W(((-6.4,-4.8),(-6.4,6.9)),[0.3,0.65],0.9,1.0,2.5)
    W(((-6.4,6.9),(2.8,6.9)),[0.5],0.9,1.0,2.5)
    W(((2.8,6.9),(2.8,3.1)),[0.5],0.9,0.1,2.4,"door")
def refine(s):
    s.band(-0.5,10.1,-9.2,3.1,3.05,3.35,mat='roof',off=0.22)  # pent eave band
    s.band(-0.5,10.1,-9.2,3.1,5.95,6.2,mat='trim',off=0.08)
    s.chimney(4.8,-8.6,6.0,10.0,w=1.0); s.chimney(4.8,2.5,6.0,10.0,w=1.0)  # end chimneys
    s.chimney(-1.8,5.8,4.4,8.0,w=1.1)  # kitchen ell chimney (three flues)
    s.roof_shed_u(10.1,11.6,-5.6,-0.4,3.0,2.55,over=0.1)  # low pillared front porch
    s.column(11.35,-5.3,0,2.55,0.09); s.column(11.35,-0.7,0,2.55,0.09)
    s.steps(((10.1,-9.2),(10.1,3.1)),0.5,w=1.8,top=0.35,n=2)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Main eave 6.2 m, ridge 9.4 m (two storeys + attic, Photo front proportions; Overture height 5.75 m is below eave+attic, not used as total). Ell eave 4.6/ridge 7.2 m.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
