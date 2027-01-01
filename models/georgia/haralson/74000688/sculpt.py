#!/usr/bin/env python3
"""Haralson County Courthouse (74000688), Courthouse Sq., Buchanan, Georgia.
Evidence: 1891-92 Haralson County Courthouse, Bruce & Morgan, Queen Anne, brick, multi-hipped roofs, two towers above two-story main portion: square bell/clock turret with terracotta/brickwork, small coloured panes, long vertical windows, stone foundation; round turret on other front corner. First story two-over-two windows + arched front entrance; second story round-arched multi-coloured stained-glass windows. Dimensions 64x92ft; newspaper says large corner tower about 110ft. Photo 1 viewed (front facade looking west): square clock tower left (south), conical round turret right (north), arched entrance, tall arched windows, stone base.
MATCH: Chosen b3d8724d score 103.8 point-in-footprint, dist 0.0m, area 460.8m2, height 6.55m, OSM name Buchanan-Haralson County Public Library (reuse of courthouse), margin 102.8. 64ft front = 19.5m north-south matches footprint width; east tower protrusion in outline used for square tower.
Frame: u at 2.9deg, explicit dimensions/features from evidence; no generator."""
import sys
from pathlib import Path
REF="74000688"; NAME="Haralson County Courthouse"; GERS="b3d8724d-b8d5-41cb-9bb5-27906896e8db"
ANG=2.9; EAVE=9.0; TOTAL=33.5
WALL=[0.48, 0.27, 0.22, 1]; ROOF=[0.3, 0.3, 0.34, 1]; ACCENT=[0.82, 0.78, 0.68, 1]; TEXTURE="brick"
ANCHOR=(-85.18962249,33.80184880)
FOOTPRINTS=[{'gersId': 'b3d8724d-b8d5-41cb-9bb5-27906896e8db', 'version': 2, 'outline': [[-85.1896714, 33.8019401], [-85.1897424, 33.8019371], [-85.1897396, 33.8018926], [-85.1897565, 33.8018919], [-85.1897519, 33.8018168], [-85.189729, 33.8018178], [-85.1897264, 33.8017764], [-85.1896538, 33.8017795], [-85.1896532, 33.801771], [-85.1894948, 33.8017777], [-85.1894954, 33.8017878], [-85.1894164, 33.8017911], [-85.18942, 33.80185], [-85.1895152, 33.8018459], [-85.1895219, 33.8019557], [-85.189672, 33.8019494], [-85.1896714, 33.8019401]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000001100000023ff8293234c55c0ed6c23f9a5e6404088aa4ebd244c55c07cf9f8dfa5e64040643090b1244c55c0c4f3ad6aa4e64040056d72f8244c55c0b2b6ce64a4e64040a63627e5244c55c012b1d2eea1e6404094861a85244c55c0e32c36f7a1e6404005cc327a244c55c0315aec9ba0e64040fa23b149234c55c0378dedb5a0e640403be52c47234c55c0ccf09f6ea0e64040c630ccae204c55c0c014d4a6a0e64040846f50b1204c55c078aa8dfba0e64040ded4f6651f4c55c0a85c3c17a1e64040554d10751f4c55c018265305a3e6404013865c04214c55c04177eee2a2e640400d987620214c55c09f2b007ca6e64040e23d0796234c55c0fe052747a6e6404023ff8293234c55c0ed6c23f9a5e64040",-85.18962249,33.80184880)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)

    s.walls(-11,10,-8.4,11.3,0.7,EAVE)
    s.box(-11.2,10.2,-8.6,11.5,0,0.7,mat='accent')      # stone foundation
    s.roof_hip(-11,10,-8.4,11.3,EAVE,12.6,5.5,over=0.45)  # multi-hipped roof
    # stage-5: tower to documented ~110ft/33.5m, clock+belfry stage, steep spire;
    # no finial (nomination: weathervane lost)
    s.walls(10,17.5,-8.2,-1.2,0,20.5)                   # square clock tower (SE front corner)
    s.pyramid(13.75,-4.7,4.0,3.7,20.5,33.5)             # tall tower spire
    s.cyl(10,10.2,2.7,0.7,11.0)                         # round turret (NE front corner)
    s.cone(10,10.2,3.05,11.0,12.6,seg=14)               # bell-shaped turret dome (stacked cones)
    s.cone(10,10.2,2.6,12.6,14.4,seg=14)
    s.cone(10,10.2,1.7,14.4,16.0,seg=14)
    s.cone(10,10.2,0.7,16.0,16.9,seg=14)

    F=((10,-8.4),(10,11.3))                              # east front facade
    s.win(F,0.42,2.4,0.7,4.2,'arch')                     # arched front entrance
    for t in (0.12,0.68,0.86):
        s.win(F,t,1.5,1.4,4.6); s.win(F,t,1.6,5.6,8.4,'arch')  # 1st story two-over-two rect
    for seg in (((-11,-8.4),(10,-8.4)),((10,11.3),(-11,11.3))):
        for t in (0.18,0.42,0.66,0.88):
            s.win(seg,t,1.35,1.5,4.4); s.win(seg,t,1.45,5.6,8.3,'arch')
    Bk=((-11,11.3),(-11,-8.4))
    for t in (0.25,0.5,0.75): s.win(Bk,t,1.3,1.5,4.4); s.win(Bk,t,1.4,5.6,8.3,'arch')
    # tower: long vertical windows + paired arched belfry openings
    s.win(((17.5,-8.2),(17.5,-1.2)),0.5,1.7,1.4,6.8,'arch')
    s.win(((17.5,-8.2),(17.5,-1.2)),0.5,1.4,8.0,12.5,'arch')       # long vertical window
    for t in (0.32,0.68): s.win(((17.5,-8.2),(17.5,-1.2)),t,1.05,13.5,17.0,'arch')  # paired belfry
    for t in (0.32,0.68): s.win(((10,-8.2),(17.5,-8.2)),t,1.05,13.5,17.0,'arch')
    for v in (8.6,10.2,11.8): s.win(((12.65,v-0.55),(12.65,v+0.55)),0.5,0.8,2.0,9.6,'arch')

    s.win(((17.55,-8.2),(17.55,-1.2)),0.5,2.5,17.7,20.2,'disc')  # clock stage, east
    s.win(((10,-8.25),(17.5,-8.25)),0.5,2.5,17.7,20.2,'disc')    # clock stage, south
    s.band(-11,10,-8.4,11.3,8.6,9.0,mat='trim',off=0.1)
    s.band(-11,10,-8.4,11.3,5.05,5.35,mat='trim',off=0.07)
    s.box(9.9,17.6,-8.3,-1.1,10.9,11.25,mat='trim')
    s.box(9.9,17.6,-8.3,-1.1,17.3,17.65,mat='trim')
    s.box(9.9,17.6,-8.3,-1.1,20.2,20.55,mat='trim')   # spire-base cornice
    s.steps(((10, -1.2),(10,3.4)),0.5,w=3.0,top=0.7,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 9.0m/total 33.5m (documented ~110ft tower, stage-5) from nomination/photo proportion; Overture height 6.554591178894043.",photo_credit="NRHP nomination Text/Photos PDFs (cache-ga2)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
