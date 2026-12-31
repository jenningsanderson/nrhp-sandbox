#!/usr/bin/env python3
"""Hearn and Rawlins Mill (N of Seaford on U.S. 13A, Seaford). Evidence: NPS Text Sec.7 + Photos 1-3 exterior (4-8 wheels/interior) viewed. Frame mill + two warehouses, metal-sheathed, on brick footings on dam; two overshot iron wheels (1912) under mill; metal canopy over main entrance. MATCH: top candidate score 36.7 dist 3.3m area 371.6; T-shaped footprint = tall main block N/W + lower warehouse leg SE, second warehouse/silo merged or adjacent. Anchor unverified.
Frame u at -10 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="78000928"; NAME="Hearn and Rawlins Mill"; GERS="17da8cfb-b1b5-4b43-ad84-11e77da65d25"
ANG=-10; EAVE=8.8; TOTAL=13.2
WALL=[0.62, 0.63, 0.6, 1]; ROOF=[0.45, 0.46, 0.44, 1]; ACCENT=[0.16, 0.18, 0.2, 1]; TEXTURE="metal"
ANCHOR=(-75.59373904, 38.67886598)
FOOTPRINTS=[
 {'gersId': '17da8cfb-b1b5-4b43-ad84-11e77da65d25', 'version': 4, 'outline': [[-75.5937404, 38.6788318], [-75.5937152, 38.6787257], [-75.5936333, 38.6787375], [-75.59366, 38.6788497], [-75.5936341, 38.6788535], [-75.5936618, 38.67897], [-75.5937981, 38.6789503], [-75.5938026, 38.6789694], [-75.5938893, 38.6789568], [-75.5938556, 38.6788151], [-75.5937404, 38.6788318]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000b0000001814bcd7ffe552c00e3edef5e3564340d7c8096effe552c0343ad67be056434042548616fee552c0ce88d2dee0564340603c8386fee552c02033068ce45643409652e119fee552c038a3e6abe45643409cf80f8efee552c0897b2c7de856434053fbbec900e652c0000eebd7e7564340e8d19edc00e652c00cfe2378e8564340703c444802e652c0cbb2710ee8564340f922ebba01e652c0f743c769e35643401814bcd7ffe552c00e3edef5e3564340",-75.59373904,38.67886598)
T,_th=uv_transform(ANG)
def _sculptor(): return UVSculptor(PTS,T,_th)

def massing(s):
    s.box(-13,7,-7.2,11.2,0,0.35,mat='trim'); s.box(0,11.2,-15.2,-0.5,0,0.35,mat='trim')
    s.walls(-12.5,6.5,-6.5,10.5,0,8.8)  # tall main mill block
    s.roof_gable(-12.5,6.5,-6.5,10.5,8.8,11.0,axis="u",over=0.45)
    s.walls(-8.5,-4.5,0.5,3.2,10.4,12.3)  # small roof monitor, Photo 1 (stage-5: was 7x4.5m, grossly oversized)
    s.roof_gable(-8.5,-4.5,0.5,3.2,12.3,12.8,axis="u",over=0.25)
    s.walls(0.5,10.5,-14.5,-1,0,3.4)  # SE warehouse leg of footprint
    s.roof_gable(0.5,10.5,-14.5,-1,3.4,5.8,axis="v",over=0.4)
    s.walls(-2,6.5,-6.5,-1,0,4.6)  # lower connecting shed, Photo 2
    s.roof_shed_v(-2,6.5,-6.5,-1,4.0,4.9)
def openings(s):
    W=lambda p,q,ts,w,h0,h1,k="rect": [s.win((p,q),t,w,h0,h1,k) for t in ts]
    W((-12.5,-6.5),(6.5,-6.5),[0.18,0.42,0.66],0.95,1.1,2.6)  # SW front windows
    W((-12.5,-6.5),(6.5,-6.5),[0.30],1.15,0.15,2.6,"door")  # main entrance under canopy
    W((-12.5,-6.5),(6.5,-6.5),[0.55,0.82],0.85,5.2,6.7)
    W((-12.5,10.5),(-12.5,-6.5),[0.3,0.55,0.8],0.9,1.2,2.7)  # NW side, Photo 2
    W((-12.5,10.5),(-12.5,-6.5),[0.45],0.85,5.4,6.9)
    W((6.5,-6.5),(6.5,10.5),[0.25,0.5,0.75],0.95,1.2,2.8)  # east side, Photo 3
    W((6.5,-6.5),(6.5,10.5),[0.35,0.65],0.8,4.0,5.2)
    W((-8.5,0.5),(-4.5,0.5),[0.3,0.7],0.7,11.0,11.9)  # monitor windows
    W((0.5,-14.5),(10.5,-14.5),[0.5],1.2,0.15,2.6,"door")  # warehouse gable door
    W((0.5,-14.5),(10.5,-14.5),[0.22,0.78],0.95,1.1,2.5)
    W((10.5,-14.5),(10.5,-1),[0.3,0.65],0.95,1.1,2.5)
    W((0.5,-1),(0.5,-14.5),[0.45],1.4,0.15,2.7,"door")
def refine(s):
    s.roof_shed_v(-8.2,-4.2,-8.3,-6.4,2.75,3.25)  # metal entrance canopy (text)
    s.column(-7.9,-8.0,0,2.75,0.08); s.column(-4.5,-8.0,0,2.75,0.08)
    s.cyl(2.5,-8.6,1.4,0,3.1,mat='wall',seg=14); s.cone(2.5,-8.6,1.6,3.1,3.8,mat='roof',seg=14)  # grain bin in front yard R of entrance, Photo 1 (stage-5: was through warehouse roof)
    for i in range(10):  # diagonal auger chute on east wall, Photo 3 (stepped boxes)
        vv=-3.0+i*0.8; hh=5.2+i*0.46; s.box(6.5,6.95,vv,vv+0.85,hh,hh+0.5,mat='accent')
    s.cyl(-6.5,1.85,0.25,12.6,13.2,mat='accent',seg=8)  # monitor vent
    s.box(-13,7,-7.2,-6.4,8.45,8.8,mat='trim')  # eave band SW
    s.box(1,10,-15.2,-14.4,0,0.5,mat='trim')  # warehouse loading dock
    s.steps(((-12.5,-6.5),(6.5,-6.5)),0.30,w=1.8,top=0.35,n=2)

def build():
    s=_sculptor(); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Main mill eave 8.8/ridge 11.0/monitor 13.2 m from Photos 1-3 proportions (tall metal-clad block + roof monitor); warehouse eave 3.4/ridge 5.8 m. Overture height 4.99 m is a footprint-average, not used as total.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
