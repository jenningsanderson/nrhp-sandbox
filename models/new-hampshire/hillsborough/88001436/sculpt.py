#!/usr/bin/env python3
"""Milford Town House and Library Annex (88001436), Nashua St., Milford.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (text+photos).
Milford Town House (1870s Italianate/Second Empire brick, granite trim, asphalt hip roof with dormers/towers, 2 floors+balcony+basement) union with later flat-roofed glazed-brick Library Annex (3 floors, molded brick/terra-cotta trim, shared east wall); west facade 5 bays, granite entrance stair, arched windows with granite beltcourses/keystones, bracketed cornice, TOWN HALL panel, 2-stage SW clock tower (steep mansard base, flushboard clock stage, pyramidal roof), NW pyramidal corner tower, pedimented central dormer; south Town House elevation 9 bays, center 3 projecting under pediment, varied storefronts/doors below; library repeats arches/beltcourses. Photo 1 west+south viewed.
MATCH: Chosen 51c47e25 833.7m2 score105.1 dist0 point-in-footprint, OSM name 'Milford Town Hall', long block u -25.1..18.8 (Town House west + Library east) depth 19.6m. Confident.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 6.9deg.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="88001436"; NAME="Milford Town House and Library Annex"; GERS="51c47e25-0f55-49d3-9977-c217d91102af"
ANG=6.9; EAVE=11.2; TOTAL=19.0
WALL=[0.52, 0.27, 0.21, 1]; ROOF=[0.3, 0.29, 0.31, 1]; ACCENT=[0.72, 0.68, 0.6, 1]; TEXTURE="brick"
ANCHOR=(-71.6487685,42.835689699999996)
FOOTPRINTS=[
 {'gersId': '51c47e25-0f55-49d3-9977-c217d91102af', 'version': 1, 'outline': [[-71.6490928, 42.8357759], [-71.6490635, 42.8355994], [-71.6486811, 42.8356336], [-71.6486832, 42.8356461], [-71.6485316, 42.8356596], [-71.6485588, 42.8358236], [-71.6490928, 42.8357759]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000070000006c0487bc8ae951c07aa466b4fa6a4540bf61a2418ae951c053c7cfebf46a45402282bbfd83e951c029b8b30af66a4540bc5d8a0684e951c0d5438f73f66a45400b1baf8a81e951c0524bcee4f66a45401de2c4fc81e951c0cc9c8944fc6a45406c0487bc8ae951c07aa466b4fa6a4540",-71.6487685,42.835689699999996)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)

    # u east, west facade -u, south -v; Town House west, Library east
    s.walls(-25.1,6.3,-7.0,12.6,0,11.2)
    s.roof_hip(-25.1,6.3,-7.0,12.6,11.2,14.6,6.0,over=0.5)
    s.walls(6.3,18.8,-5.6,12.6,0,12.0)  # library annex, flat roof
    s.box(6.1,19.0,-5.8,12.8,12.0,12.45,mat='trim')
    s.walls(-25.1,-20.2,-7.0,-2.1,11.2,14.8)  # clock tower mansard base zone
    s.roof_hip(-25.1,-20.2,-7.0,-2.1,13.6,15.6,1.7,over=0.25)
    s.walls(-24.4,-20.9,-6.3,-2.8,15.6,17.6)  # clock stage
    s.pyramid(-22.65,-4.55,1.95,1.95,17.6,19.0)
    s.walls(-25.1,-21.6,9.1,12.6,11.2,13.4); s.pyramid(-23.35,10.85,1.9,1.9,13.4,15.0)  # NW corner tower

    W=((-25.1,-7.0),(-25.1,12.6))  # west facade 5 bays
    for t in (0.12,0.31,0.5,0.69,0.88):
        s.win(W,t,1.25,1.2,4.2,'arch'); s.win(W,t,1.35,5.6,9.8,'arch')
    s.win(W,0.5,1.9,0.5,4.4,'door')
    S=((-25.1,-7.0),(6.3,-7.0))  # south 9 bays
    for i in range(9):
        u=-23.2+i*3.45; t=(u+25.1)/31.4
        s.win(S,t,1.35,5.6,9.8,'arch')
        if i in (1,4,7): s.win(S,t,1.6,0.2,3.9,'door')
        else: s.win(S,t,1.9,0.7,4.1)
    L=((6.3,-5.6),(18.8,-5.6))  # library south
    for i in range(5):
        u=7.9+i*2.45; t=(u-6.3)/12.5
        s.win(L,t,1.15,1.0,3.6,'arch'); s.win(L,t,1.15,4.8,7.6,'arch'); s.win(L,t,1.15,8.6,11.2,'arch')
    for t in (0.2,0.45,0.7,0.9):
        s.win(((18.8,-5.6),(18.8,12.6)),t,1.15,4.8,7.6,'arch'); s.win(((18.8,-5.6),(18.8,12.6)),t,1.15,8.6,11.2,'arch')
    for t in (0.15,0.35,0.55,0.75,0.92):
        s.win(((18.8,12.6),(-25.1,12.6)),t,1.2,5.6,9.6,'arch')
    # clock faces S/W
    s.win(((-24.4,-6.3),(-20.9,-6.3)),0.5,1.7,15.95,17.35,'disc')
    s.win(((-24.4,-6.3),(-24.4,-2.8)),0.5,1.7,15.95,17.35,'disc')

    for h0,h1 in ((4.9,5.35),(10.55,11.2)):
        s.band(-25.1,6.3,-7.0,12.6,h0,h1,mat='trim',off=0.14)
    for h0,h1 in ((4.15,4.45),(8.0,8.3),(11.55,12.0)):
        s.band(6.3,18.8,-5.6,12.6,h0,h1,mat='trim',off=0.12)
    s.brackets(((-25.1,-7.35),(6.3,-7.35)),11.1,n=26)
    s.dormer(-9.4,-6.2,'S',11.6,w=2.6,h=2.0,depth=1.8)  # pedimented central dormer
    for u in (-19.0,-15.5,0.5,4.0): s.dormer(u,-6.2,'S',11.5,w=1.3,h=1.7,depth=1.5)
    for v in (-1.0,3.5,8.0): s.dormer(-24.3,v,'W',11.5,w=1.3,h=1.7,depth=1.5)
    s.chimney(-2.0,6.0,13.2,15.4,0.95,mat='wall'); s.chimney(3.5,8.0,13.0,15.0,0.85,mat='wall')
    s.steps(W,0.5,w=3.0,top=0.5,n=5)
    s.cone(-22.65,-4.55,0.13,19.0,19.7)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 11.2m Town House/hip 14.6m, library 12.0m, total 19.0m clock pyramid (finial 19.7m) from photo.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
