#!/usr/bin/env python3
"""Sandpoint Community Hall (86002148), 204 S. First Ave., Sandpoint, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-2).
One-story peeled-tamarack log hall, rectangular plan, two small front (east) ells with lower gables, larger rear ell, five-bay symmetrical facade, centered shallow gabled porch on log posts, semicircular louvered vent in porch pediment, 1/1 sash in groups of three, cobblestone chimney in north wall, 1944 frame south addition under extended main gable. Photo: view from northeast.
MATCH: Top candidate exact-name 'Sandpoint Community Hall' score 40.1, area 568m2; rejected Bonner County Courthouse footprint across First Ave (score 18.2). Footprint includes ells/addition; historic log core modelled at documented scale inset, south addition demoted as lower clapboard wing. Merged-footprint flag.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 90deg.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="86002148"; NAME='Sandpoint Community Hall'; GERS="14f75cb6-f833-4103-b4ce-54d0b1e75646"
ANG=90; EAVE=3.4; TOTAL=5.6
x0,x1,y0,y1=(-16, 12, -6, 6)
WALL=[0.34, 0.23, 0.15, 1]; ROOF=[0.29, 0.26, 0.23, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="log"
ANCHOR=(-116.54811967142857,48.27160105714286)
FOOTPRINTS=[
 {'gersId': '14f75cb6-f833-4103-b4ce-54d0b1e75646', 'version': 2, 'outline': [[-116.5482081, 48.2716883], [-116.548287, 48.2716875], [-116.548284, 48.2715558], [-116.5482058, 48.2715566], [-116.5482051, 48.2715228], [-116.5482775, 48.2715221], [-116.5482754, 48.2714287], [-116.5480595, 48.2714309], [-116.5480613, 48.2715096], [-116.5480175, 48.2715101], [-116.548019, 48.2715752], [-116.5480589, 48.2715748], [-116.5480593, 48.2715957], [-116.5480409, 48.2715959], [-116.5480422, 48.271651], [-116.54806, 48.2716508], [-116.5480604, 48.2716705], [-116.5480174, 48.271671], [-116.5480191, 48.2717424], [-116.5480454, 48.2717421], [-116.5482093, 48.2717404], [-116.5482081, 48.2716883]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000016000000bf396dd715235dc0599aa5aec62248409b745b2217235dc0b29defa7c6224840e23ac61517235dc002052857c2224840909ec7cd15235dc0a801de5dc22248400700d8ca15235dc0260f5542c12248407de882fa16235dc014d2753cc1224840e20cb4f116235dc010d9f62cbe224840c630276813235dc0da4f6b3fbe22484002edb36f13235dc068469ad3c0224840af08feb712235dc05004ccd7c02248408ba548be12235dc0cc33e5f9c222484008f2a26513235dc079358af6c22248403271506713235dc0fb9ddca5c3224840b597231a13235dc0251d8aa7c3224840fc74971f13235dc07d76c075c5224840bb0f406a13235dc054f71274c5224840e48eed6b13235dc0dc645419c6224840e5a892b712235dc0c422861dc62248405605b4be12235dc0e1777874c82248404a6e032d13235dc02239f471c82248403cb775dc15235dc04080b163c8224840bf396dd715235dc0599aa5aec6224840",-116.54811967142857,48.27160105714286)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th); s.B.c=tuple(T(2,0))  # model centre for outward normals (merged footprint)
    # Footprint-true plan (u=north, v=-east): original log hall u-10..15.6,
    # east facade v-4.4, ells protruding east to v-7.5, rear ell west to v12.4,
    # 1944 addition at the SOUTH end (u-19..-10), clapboard painted to match logs.
    s.walls(-10,15.6,-4.4,6.5,0,EAVE)
    s.roof_gable(-10,15.6,-4.4,6.5,EAVE,TOTAL,axis='u',over=0.3)
    s.walls(-19,-10,-4.5,11.5,0,3.1)  # 1944 south addition, log-brown (not cream)
    s.roof_gable(-19,-10,-4.5,11.5,3.1,5.2,axis='u',over=0.3)
    for a,b in ((-10,-2.9),(7.7,15.6)):  # two front ells, gables slightly below main ridge
     s.walls(a,b,-7.5,-4.4,0,2.9); s.roof_gable(a,b,-7.5,-4.4,2.9,4.65,axis='v',over=0.28)
    s.walls(-5,9.6,6.5,12.4,0,2.9); s.roof_gable(-5,9.6,6.5,12.4,2.9,4.5,axis='v',over=0.28)  # larger rear ell
    # white eave trim separates the roof planes (photo: white barge/eave lines)
    s.band(-10,15.6,-4.4,6.5,3.16,3.4,mat='trim',off=0.1)
    s.band(-19,-10,-4.5,11.5,2.88,3.1,mat='trim',off=0.1)
    for a,b in ((-10,-2.9),(7.7,15.6)): s.band(a,b,-7.5,-4.4,2.68,2.9,mat='trim',off=0.1)
    s.band(-5,9.6,6.5,12.4,2.68,2.9,mat='trim',off=0.1)
    # Five-bay east facade: south ell / grouped triple sash / centre porch door /
    # grouped triple sash / north ell. White trim backing panel behind each
    # triple group so the grouping reads as one unit, as in the photo.
    for cu,vface in ((-6.45,-7.5),(-1.3,-4.4),(6.2,-4.4),(11.65,-7.5),(-14.5,-4.5)):
     s.box(cu-1.32,cu+1.32,vface-0.04,vface+0.02,0.78,2.72,mat='trim')
     for du in (-0.84,0,0.84): s.win(((cu-2,vface),(cu+2,vface)),0.5+du/4,0.72,0.88,2.62)
    F=((-10,-4.4),(15.6,-4.4))
    s.win(F,(2.45+10)/25.6,1.25,0.15,2.5,'door')  # single door, one light
    for cu in (1.3,3.6): s.win(((cu-1,-4.4),(cu+1,-4.4)),0.5,0.45,0.7,2.5)  # sidelights
    for a,b in ((-10,-2.9),(7.7,15.6)):  # small rectangular vents in ell gables
     s.win(((a,-7.5),(b,-7.5)),0.5,0.5,3.25,3.8)
    # rear (west) ell grouped sash + vent; north end pair; south end pair (minimal unseen faces)
    s.box(0.98,3.62,12.38,12.44,0.78,2.72,mat='trim')
    for du in (-0.84,0,0.84): s.win(((0.3,12.4),(4.3,12.4)),0.5+du/4,0.72,0.88,2.62)
    s.win(((-5,12.4),(9.6,12.4)),0.5,0.5,3.2,3.72)
    for t in (0.35,0.65): s.win(((15.6,-4.4),(15.6,6.5)),t,0.8,0.95,2.55)
    for t in (0.3,0.55): s.win(((-19,11.5),(-19,-4.5)),t,0.8,0.95,2.5)
    # centred shallow gabled porch: deck, low porch wall, log posts on the wall,
    # beam, semicircular louvered vent in the pediment
    s.box(0.25,4.65,-7.0,-4.4,0,0.22,mat='trim')
    s.box(0.25,4.65,-7.0,-6.72,0.22,0.78,mat='wall')  # low porch wall, front
    s.box(0.25,0.53,-7.0,-4.4,0.22,0.78,mat='wall'); s.box(4.37,4.65,-7.0,-4.4,0.22,0.78,mat='wall')
    for u in (0.6,2.45,4.3): s.column(u,-6.86,0.78,2.55,0.15,mat='wall')
    s.box(0.25,4.65,-7.02,-6.7,2.5,2.74,mat='wall')  # porch beam seated on posts
    s.roof_gable(0.25,4.65,-7.0,-4.3,2.74,3.95,axis='v',over=0.25)
    s.win(((0.25,-7.0),(4.65,-7.0)),0.5,1.35,2.85,3.72,'arch')  # semicircular louvered vent
    for h in (3.02,3.2,3.38): s.box(1.95,2.95,-7.16,-7.09,h,h+0.07,mat='trim')
    s.steps(((0.25,-7.0),(4.65,-7.0)),0.5,2.2,0.3,2)
    s.chimney(14.3,1.0,3.8,5.9,1.1,mat='trim')  # cobblestone chimney, north wall
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.4m/total 5.6m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
