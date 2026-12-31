#!/usr/bin/env python3
"""Washington County Courthouse (87001602), E. Court St., Weiser, Idaho.
Evidence read/viewed: Detached two-story Moderne courthouse, concrete with mixed paint-and-sand veneer, long rectangular plan horizontal massing, flat roof; front north elevation nine bays (centered entrance, four window bays each side, concrete steps with lamps, small vertical windows flanking entry, band of three vertical second-story windows above entry), east elevation centered entrance 3 bays north/2 south, west centered entrance 2 bays each side, rear twelve window bays. Photo view from northwest.
MATCH: Chosen candidate 0 score 51.6 (>=34) dist 7.3m area 569.6m2 name 'Washington County', margin 11.6; rejected larger Sheriff's Office merged block candidate 1. No duplicate GERS.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 180deg (front facade at low v), v inward.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="87001602"; NAME='Washington County Courthouse'; GERS="cdd8d088-3d13-4859-80de-00367bc69eb0"
ANG=180; EAVE=7.8; TOTAL=8.6
WALL=[0.82, 0.79, 0.72, 1]; ROOF=[0.45, 0.43, 0.4, 1]; ACCENT=[0.13, 0.15, 0.17, 1]; TEXTURE="concrete"
ANCHOR=(-116.966302600,44.247452220)
FOOTPRINTS=[
 {'gersId': 'cdd8d088-3d13-4859-80de-00367bc69eb0', 'version': 2, 'outline': [[-116.9662817, 44.2473919], [-116.9660942, 44.2473901], [-116.9660916, 44.2475405], [-116.9665214, 44.2475444], [-116.9665241, 44.2473942], [-116.9662817, 44.2473919]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000060000004a0e338fd73d5dc0cce5ab89aa1f4640bd76c47cd43d5dc0556d927aaa1f46402ebcdc71d43d5dc0bef73768af1f464096f8927cdb3d5dc06b27ef88af1f4640ef12e687db3d5dc02c1cf79caa1f46404a0e338fd73d5dc0cce5ab89aa1f4640",-116.966302600,44.247452220)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-16.8,17.7,-10.2,6.9,0,8.6)
    s.box(-16.95,17.849999999999998,-10.35,7.050000000000001,7.8,7.9799999999999995,mat='roof')
    s.band(-16.8,17.7,-10.2,6.9,8.25,8.6)
    s.box(-2.5,2.5,-11.0,-10.2,0,7.8,mat='wall')
    s.win(((-16.8,-11.0),(17.7,-11.0)),0.487,2.0,0.3,3.2,'door')
    s.win(((-16.8,-10.2),(17.7,-10.2)),0.096,1.3,1.2,3.2,'rect')
    s.win(((-16.8,-10.2),(17.7,-10.2)),0.212,1.3,1.2,3.2,'rect')
    s.win(((-16.8,-10.2),(17.7,-10.2)),0.328,1.3,1.2,3.2,'rect')
    s.win(((-16.8,-10.2),(17.7,-10.2)),0.646,1.3,1.2,3.2,'rect')
    s.win(((-16.8,-10.2),(17.7,-10.2)),0.762,1.3,1.2,3.2,'rect')
    s.win(((-16.8,-10.2),(17.7,-10.2)),0.878,1.3,1.2,3.2,'rect')
    s.win(((-16.8,-10.2),(17.7,-10.2)),0.096,1.2,4.6,6.8,'rect')
    s.win(((-16.8,-10.2),(17.7,-10.2)),0.212,1.2,4.6,6.8,'rect')
    s.win(((-16.8,-10.2),(17.7,-10.2)),0.328,1.2,4.6,6.8,'rect')
    s.win(((-16.8,-10.2),(17.7,-10.2)),0.441,1.2,4.6,6.8,'rect')
    s.win(((-16.8,-10.2),(17.7,-10.2)),0.487,1.2,4.6,6.8,'rect')
    s.win(((-16.8,-10.2),(17.7,-10.2)),0.533,1.2,4.6,6.8,'rect')
    s.win(((-16.8,-10.2),(17.7,-10.2)),0.646,1.2,4.6,6.8,'rect')
    s.win(((-16.8,-10.2),(17.7,-10.2)),0.762,1.2,4.6,6.8,'rect')
    s.win(((-16.8,-10.2),(17.7,-10.2)),0.878,1.2,4.6,6.8,'rect')
    s.win(((17.7,-10.2),(17.7,6.9)),0.503,1.6,0.3,3.2,'door')
    s.win(((17.7,-10.2),(17.7,6.9)),0.246,1.2,4.6,6.8,'rect')
    s.win(((17.7,-10.2),(17.7,6.9)),0.743,1.2,4.6,6.8,'rect')
    s.win(((-16.8,6.9),(-16.8,-10.2)),0.503,1.6,0.3,3.2,'door')
    s.win(((-16.8,6.9),(-16.8,-10.2)),0.246,1.2,4.6,6.8,'rect')
    s.win(((-16.8,6.9),(-16.8,-10.2)),0.743,1.2,4.6,6.8,'rect')
    s.win(((17.7,6.9),(-16.8,6.9)),0.081,1.1,4.6,6.8,'rect')
    s.win(((17.7,6.9),(-16.8,6.9)),0.197,1.1,4.6,6.8,'rect')
    s.win(((17.7,6.9),(-16.8,6.9)),0.313,1.1,4.6,6.8,'rect')
    s.win(((17.7,6.9),(-16.8,6.9)),0.429,1.1,4.6,6.8,'rect')
    s.win(((17.7,6.9),(-16.8,6.9)),0.545,1.1,4.6,6.8,'rect')
    s.win(((17.7,6.9),(-16.8,6.9)),0.661,1.1,4.6,6.8,'rect')
    s.win(((17.7,6.9),(-16.8,6.9)),0.777,1.1,4.6,6.8,'rect')
    s.win(((17.7,6.9),(-16.8,6.9)),0.893,1.1,4.6,6.8,'rect')
    s.band(-16.8,17.7,-10.2,6.9,3.85,4.1)
    s.band(-16.8,17.7,-10.2,6.9,7.35,7.75)
    s.steps(((-16.8,-11.0),(17.7,-11.0)),0.487,w=4.0,top=0.4,n=4)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.8m/total 8.6m from nomination form, documented dimensions and photo proportion.",photo_credit='NRHP nomination Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
