#!/usr/bin/env python3
"""Meisch House (86000387), 213 Seventeenth St., South Sioux City.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF. 1888 one-story square brick house, approx 38ft square, truncated hipped roof with large gabled dormers, decorative brick pilasters/corbelling, segmentally arched 2/2 windows, two bays on east/south/west elevations, single-bay Eastlake front porch on south main elevation with lattice balustrade, bay window on east northern bay, rear side porch east, one-story north addition approx 32x15ft frame with embossed tin siding and flat-topped hipped roof. Photo 1 (looking NW, south+east facades) viewed: painted light brick, big dormers south and east.
MATCH: score 34.7, dist 5.3m, area 118.6m2 chosen over nearer 49.1m2 candidate (score 35.5, dist 4.5m, 5.5x9.6m) explicitly rejected as too small for 38ft-square house+addition; chosen 8.3x15.1m depth matches house+north addition (~16.2m) though width under nomination 11.6m. Margin only 0.8: identity_held flag. Mapillary nearest pano 102m away, not used. Anchor = footprint ring vertex-mean, never NRHP point.
Stage-5 fix (judge largest discrepancy): width correction to documented ~38ft-square (11.6x11.6m) main house + 32x15ft (9.75x4.57m) north addition, centred on footprint anchor; no square rematch candidate exists (next candidate 23.1m, 15.7x20.2m bbox, score 16.9), so chosen GERS retained and footprint flagged too-small. Large two-window gabled dormers (S/E/W) with gables approaching ridge, glazed east bay (no wall window behind it), rear east side porch, west exterior staircase, wall/corner pilasters in relief, prominent invented ridge chimney replaced by small finial/chimney (Photos 1-3).
Frame: u at 0deg from east. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="86000387"; NAME="Meisch House"; GERS="84698ccb-9a03-4833-8bff-20860ef5db68"
ANG=0; EAVE=4.3; TOTAL=8.25
WALL=[0.82, 0.78, 0.7, 1]; ROOF=[0.32, 0.3, 0.3, 1]; ACCENT=[0.18, 0.21, 0.24, 1]; TEXTURE="brick"
ANCHOR=(-96.4150798, 42.473861175)
FOOTPRINTS=[
 {'gersId': '84698ccb-9a03-4833-8bff-20860ef5db68', 'version': 4, 'outline': [[-96.4151258, 42.4737931], [-96.4150293, 42.4737948], [-96.4150338, 42.4739293], [-96.4151303, 42.4739275], [-96.4151258, 42.4737931]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000074aecd6b911a58c005c99640a53c45406f980dd78f1a58c0e781d94ea53c4540046fede98f1a58c0df0e1eb7a93c45400985ad7e911a58c0689604a8a93c454074aecd6b911a58c005c99640a53c4540",-96.4150798,42.473861175)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Documented dimensions (Section 7/HABS): main house ~38ft square,
    # north addition ~32x15ft; centred on the footprint anchor. The chosen
    # ML footprint (8.3x15.1m) is too small/narrow for the square house.
    s.walls(-5.8,5.8,-8.1,3.5,0,EAVE)          # 11.6 x 11.6m main house
    s.walls(-4.88,4.88,3.5,8.1,0,3.4)          # 9.75 x 4.6m north addition
    s.roof_hip(-5.8,5.8,-8.1,3.5,EAVE,7.9,4.0,over=0.45)   # truncated hip
    s.roof_hip(-4.88,4.88,3.5,8.1,3.4,4.4,2.2,over=0.3)    # flat-topped hip

    F=((-5.8,-8.1),(5.8,-8.1)); Bk=((4.88,8.1),(-4.88,8.1))
    Lf=((-5.8,3.5),(-5.8,-8.1)); Rt=((5.8,-8.1),(5.8,3.5))
    # Two bays on east/south/west; south door centred between windows,
    # east northern bay is the bay window, west northern bay has the stair.
    for t in (0.207,0.793):
        s.win(F,t,0.95,1.15,3.5,'arch')
    s.win(F,0.5,1.1,0.7,3.3,'door')
    s.win(Rt,0.25,0.95,1.15,3.5,'arch')        # east southern bay only
    s.win(Lf,0.75,0.95,1.15,3.5,'arch')        # west southern bay only
    for t in (0.3,0.7):
        s.win(Bk,t,0.85,1.0,2.9,'arch')
    s.win(((4.88,3.5),(4.88,8.1)),0.62,0.95,0.6,2.9,'door')   # to side porch
    s.win(((-4.88,8.1),(-4.88,3.5)),0.5,0.85,1.0,2.9,'arch')
    # Large two-window gabled dormers, gables approaching the ridge (Photos 1-3)
    def dormer2(u0,u1,v0,v1,sides,seg):
        s.walls(u0,u1,v0,v1,4.5,6.3,sides=sides)
        axis='v' if sides.endswith('S') else 'u'
        s.roof_gable(u0,u1,v0,v1,6.3,7.7,axis=axis,over=0.12)
        for t in (0.3,0.7):
            s.win(seg,t,0.85,4.75,6.1,'arch')
    dormer2(-1.8,1.8,-7.9,-4.0,"EWS",((-1.8,-7.9),(1.8,-7.9)))          # south
    dormer2(2.2,5.6,-4.0,-0.6,"NSE",((5.6,-4.0),(5.6,-0.6)))            # east
    dormer2(-5.6,-2.2,-4.0,-0.6,"NSW",((-5.6,-0.6),(-5.6,-4.0)))        # west
    # Single-bay Eastlake south porch, lattice rail simplified
    s.box(-1.9,1.9,-9.9,-8.1,0.65,0.85,mat='trim')
    s.box(-2.05,2.05,-10.1,-8.0,3.35,3.6,mat='roof')
    for u in (-1.75,0.0,1.75):
        s.column(u,-9.75,0.85,3.35,0.08,mat='trim')
    s.rail(((-1.85,-9.8),(1.85,-9.8)),0.85,1.65,n=9)
    # Glazed bay window, east northern bay (no wall window behind it)
    s.box(5.8,6.7,-0.7,1.9,0.4,3.4,mat='wall')
    s.roof_hip(5.8,6.7,-0.7,1.9,3.4,3.85,0.7,over=0.18)
    s.win(((6.7,-0.7),(6.7,1.9)),0.5,1.2,1.1,3.1,'arch')
    s.win(((5.8,-0.7),(6.7,-0.7)),0.5,0.55,1.1,3.1,'arch')
    s.win(((6.7,1.9),(5.8,1.9)),0.5,0.55,1.1,3.1,'arch')
    # Rear side porch, east facade of addition (Section 7; Photo 1)
    s.box(4.88,6.4,4.6,7.6,0.55,0.75,mat='trim')
    s.box(4.8,6.55,4.45,7.75,3.0,3.25,mat='roof')
    for v in (4.8,6.1,7.4):
        s.column(6.25,v,0.75,3.0,0.08,mat='trim')
    s.rail(((6.3,4.7),(6.3,7.5)),0.75,1.55,n=7)
    # West exterior staircase to attic apartment (Section 7; Photos 2-3)
    for i in range(10):
        v=-1.6+i*0.46; h=0.45+i*0.42
        s.box(-6.7,-5.85,v,v+0.46,0,h,mat='trim')
    s.box(-6.7,-5.85,3.0,3.8,0,4.25,mat='trim')
    # Corbelled cornice/base bands; corner+wall pilasters in brick relief
    s.band(-5.8,5.8,-8.1,3.5,3.95,4.3,mat='trim',off=0.1)
    s.band(-5.8,5.8,-8.1,3.5,0.0,0.65,mat='trim',off=0.08)
    for u,v in ((-5.8,-8.1),(5.8,-8.1),(-5.8,3.5),(5.8,3.5)):
        s.box(u-0.28,u+0.28,v-0.28,v+0.28,0,EAVE,mat='wall')
    s.box(-0.24,0.24,-8.28,-8.1,0,EAVE,mat='wall')
    s.box(5.8,5.98,-2.54,-2.06,0,EAVE,mat='wall')
    s.box(-5.98,-5.8,-2.54,-2.06,0,EAVE,mat='wall')
    # Small finial/chimney only (Photos 2-3); no prominent ridge chimney.
    s.box(-2.38,-2.02,-2.48,-2.12,7.7,8.25,mat='trim')
    s.steps(F,0.5,w=1.7,top=0.65,n=3)

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"eave 4.3/total 8.25m incl. small finial (ridge 7.9, dormer gables 7.7) from photo proportion; Overture height 4.18m approx eave only. Main house modelled at documented 11.6m square; ML footprint too small.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
