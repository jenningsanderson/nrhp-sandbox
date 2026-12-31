#!/usr/bin/env python3
"""Hillsborough Mills (13000383), 37 Wilton Rd., Milford.
Evidence: NPS Text+Photos(1p): Hillsborough Mills, main mill 1866 3-story flat-roof brick 180x50ft facing south, central 4-story tower, 8 bays arched windows either side, corbelled cornice, parapet ends, segmental arches granite sills; c.1880+c.1915 west additions 2-story 16+12 bays low gable bracketed eaves; ancillary machine shop/engine room/boiler house east/south, blacksmith/annex. Mapillary pano (Lanka6359, CC BY-SA) viewed brick mill behind trees.
MATCH: assumptive fragmented-complex: four adjoining N-S strips 916f95b2/259219cc/3baca964/c62c4927 scores30 dist42-58 areas435-581 form one 74x73m complex south of NRHP point at 37 Wilton Rd; no single defensible footprint, modelled main mill+west additions+ancillary across strips, primary GERS nearest 259219cc; identity_held. Overture 2026-12-16.0. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0deg from east. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="13000383"; NAME='Hillsborough Mills'; GERS="259219cc-3ffa-427f-8368-8381d4f3cfb5"
ANG=0; EAVE=11.0; TOTAL=16.0
WALL=[0.56, 0.3, 0.22, 1]; ROOF=[0.32, 0.32, 0.34, 1]; ACCENT=[0.7, 0.68, 0.62, 1]; TEXTURE="brick"
ANCHOR=(-71.72159975625, 42.8405884)
FOOTPRINTS=[{'gersId': '916f95b2-bb04-4d7d-99ac-ae46c9b3c7f0', 'version': 4, 'outline': [[-71.7218973, 42.8402653], [-71.7219237, 42.8406794], [-71.7220415, 42.8406753], [-71.7220151, 42.8402612], [-71.7218973, 42.8402653]]}, {'gersId': '259219cc-3ffa-427f-8368-8381d4f3cfb5', 'version': 4, 'outline': [[-71.7218206, 42.8407491], [-71.7217982, 42.8403368], [-71.7216428, 42.8403413], [-71.7216653, 42.8407537], [-71.7218206, 42.8407491]]}, {'gersId': '3baca964-3828-4d11-be13-782a72974acb', 'version': 4, 'outline': [[-71.72139, 42.8404231], [-71.7214087, 42.8408357], [-71.7215641, 42.8408319], [-71.7215454, 42.8404194], [-71.72139, 42.8404231]]}, {'gersId': 'c62c4927-9347-40f4-8d81-3c64b73a6385', 'version': 4, 'outline': [[-71.7211327, 42.8405061], [-71.7211509, 42.8409187], [-71.721309, 42.840915], [-71.7212908, 42.8405024], [-71.7211327, 42.8405061]]}]
UVPTS=[(-24.29, -35.72), (-26.44, 10.06), (-36.06, 9.61), (-33.9, -36.17), (-18.03, 17.76), (-16.2, -27.81), (-3.51, -27.31), (-5.35, 18.27), (17.12, -18.27), (15.6, 27.34), (2.91, 26.92), (4.44, -18.68), (38.12, -9.1), (36.64, 36.51), (23.73, 36.1), (25.22, -9.51)]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000010a5074f32ee51c01a52a0aa9d6b4540f2d313f131ee51c00ad00028906b4540355948652fee51c0337dc04d906b45401d8aa7c32fee51c0d9be36d19d6b454010a5074f32ee51c01a52a0aa9d6b4540",-71.72159975625,42.8405884)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage-5 re-proportioned to documented dimensions: main mill 180x50ft
    # (55x15m, u-12..43) with central 4-storey tower; west additions as two
    # parallel ranges with 16 and 12 bays (was a ~36m main block, 14 bays).
    s.walls(-12,43,-20,-5,0,11); s.box(-12.3,43.3,-20.3,-4.7,11,11.6,mat='roof')  # main mill, flat roof/parapet
    s.walls(12,19,-23,-17,0,15); s.box(11.7,19.3,-23.3,-16.7,15,15.6,mat='roof')  # central tower
    s.walls(-36,-24,-20,28,0,7.5); s.roof_gable(-36,-24,-20,28,7.5,9.6,axis='v',over=0.4)  # west addition, 16 bays
    s.walls(-24,-12,-20,16,0,7.5); s.roof_gable(-24,-12,-20,16,7.5,9.6,axis='v',over=0.4)  # west addition, 12 bays
    s.walls(8,38,-36,-24,0,5.5); s.roof_gable(8,38,-36,-24,5.5,7.6,axis='u',over=0.3)  # ancillary east/south
    s.walls(-36,-20,-36,-26,0,4.2); s.roof_gable(-36,-20,-36,-26,4.2,6.0,axis='u',over=0.3)  # blacksmith/annex
    for seg in [((-12,-20),(12,-20)),((19,-20),(43,-20))]:  # 8 bays either side of tower, south
        for i in range(8):
            t=(i+0.5)/8
            for h0,h1 in [(1.2,3.8),(4.6,7.2),(8.0,10.4)]: s.win(seg,t,1.15,h0,h1,'arch')
    for i in range(16):  # north face, 16 bays
        t=(i+0.5)/16
        for h0,h1 in [(1.2,3.8),(4.6,7.2),(8.0,10.4)]: s.win(((43,-5),(-12,-5)),t,1.15,h0,h1,'arch')
    s.win(((12,-23),(19,-23)),0.5,1.8,0.3,3.2,'door')
    for h0,h1 in [(4.2,6.6),(7.6,10.0),(11.4,13.8)]: s.win(((12,-23),(19,-23)),0.5,1.5,h0,h1,'arch')
    for i in range(16):  # 16-bay west addition, west face
        t=(i+0.5)/16; s.win(((-36,28),(-36,-20)),t,1.1,1.1,3.4,'arch'); s.win(((-36,28),(-36,-20)),t,1.1,4.4,6.8,'arch')
    for i in range(12):  # 12-bay west addition, east face
        t=(i+0.5)/12; s.win(((-12,-20),(-12,16)),t,1.1,1.1,3.4,'arch'); s.win(((-12,-20),(-12,16)),t,1.1,4.4,6.8,'arch')
    for t in (0.3,0.7):
        s.win(((-36,-20),(-24,-20)),t,1.1,1.1,3.4,'arch'); s.win(((-24,-20),(-12,-20)),t,1.1,1.1,3.4,'arch')
    for i in range(6):
        t=(i+0.5)/6; s.win(((8,-36),(38,-36)),t,1.2,1.4,4.4,'arch')
    for t in (0.3,0.7): s.win(((-36,-36),(-20,-36)),t,1.1,1.2,3.4)
    s.band(-12,43,-20,-5,10.4,11.0,mat='trim',off=0.14); s.band(12,19,-23,-17,14.4,15.0,mat='trim',off=0.14)  # corbelled cornice
    s.brackets(((-36.4,28),(-36.4,-20)),7.5,n=32); s.brackets(((-11.6,-20),(-11.6,16)),7.5,n=24)
    s.chimney(33,-30,6,13.5,w=1.4,mat='wall')
    s.box(13.5,17.5,-24.6,-23,0,0.5,mat='accent')
    s.band(-12,43,-20,-5,0,0.9,mat='accent',off=0.08); s.band(-36,-24,-20,28,0,0.9,mat='accent',off=0.08); s.band(-24,-12,-20,16,0,0.9,mat='accent',off=0.08)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 11.0m/total 16.0m from nomination form/story count + photo proportion; no Overture height used.",photo_credit="NRHP nomination / NH DHR / Mapillary CC BY-SA where noted in README")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
