#!/usr/bin/env python3
"""White Farm (81000075), 144 Clinton St., Concord.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (text+photos). White Farm complex (9 contributing buildings): modelled building is the named matched footprint, the original timber-framed barn 57x195ft with sheet-metal roof, Eastlake cupola with wood-slat ventilators, intersecting transverse gables, finial and silo, behind the 1846 Greek Revival residence (144 Clinton St, 2.5-storey gable-front, inset porch, longitudinal+transverse ells; Photo 1 residence viewed, residence/garages/manager houses in complex not modelled).
MATCH: confident for barn footprint, complex flagged: score 55.0, name 'White Farm', polygon-overlap 1.00, area 1264m2, 61.9m long vs documented barn 195ft/59.4m; outline widened by merged silo/garage masses, barn modelled 57m x 15.5m within it, silo as cylinder. Residence candidates (116m2 etc, polygon-overlap only) not the named matched footprint. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at -48deg from east, v = u+90deg. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="81000075"; NAME="White Farm"; GERS="c39bb7ff-2e84-4df4-81b2-dbf180628420"
ANG=-48; EAVE=6.4; TOTAL=13.2
WALL=[0.9, 0.88, 0.82, 1]; ROOF=[0.55, 0.57, 0.58, 1]; ACCENT=[0.55, 0.48, 0.42, 1]; TEXTURE="clapboard"
ANCHOR=(-71.55908941999999, 43.18693506)
FOOTPRINTS=[
 {'gersId': 'c39bb7ff-2e84-4df4-81b2-dbf180628420', 'version': 2, 'outline': [[-71.5588704, 43.1866305], [-71.5587285, 43.186723], [-71.5590157, 43.1869575], [-71.558945, 43.1870036], [-71.5591088, 43.1871372], [-71.5591891, 43.1870849], [-71.5592469, 43.187132], [-71.5594377, 43.1870077], [-71.5592053, 43.1868181], [-71.5591468, 43.1868561], [-71.5588704, 43.1866305]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b000000f5ac5a88c4e351c0d3f71a82e3974540f6b52e35c2e351c09c340d8ae6974540d65cc9e9c6e351c0f71e2e39ee974540d0d03fc1c5e351c0fc1de5bbef974540f9b94670c8e351c0b9ee9c1cf4974540e63114c1c9e351c0a889e365f2974540ec7882b3cae351c07d04fef0f39745409169c8d3cde351c0d3cc49deef974540fecf0605cae351c083e6cea7e99745406feaa80fc9e351c0704793e6ea974540f5ac5a88c4e351c0d3f71a82e3974540",-71.55908941999999,43.18693506)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 5 scope note: named GERS footprint is the barn/complex outline;
    # 1846 residence is a separate building not in this footprint, so it is
    # not invented inside the barn outline. Barn rebuilt to documented
    # 57x195ft = 17.4x59.4m centred on the footprint barn axis.
    s.walls(-22.4,37.0,-10.3,7.1,0,6.4)  # 59.4 x 17.4m documented barn
    s.roof_gable(-22.4,37.0,-10.3,7.1,6.4,10.2,axis='u',over=0.4)
    s.walls(-2.0,6.0,-12.5,9.3,0,6.4)  # intersecting transverse gable bay
    s.roof_gable(-2.0,6.0,-12.5,9.3,6.4,10.0,axis='v',over=0.35)
    # silo attached to north barn wall (was detached by a gap)
    s.cyl(14.0,7.4,2.6,0,11.0,mat='accent',seg=16)
    s.cone(14.0,7.4,2.85,11.0,12.6,mat='roof',seg=16)
    S=((37.0,-10.3),(-22.4,-10.3)); N=((-22.4,7.1),(37.0,7.1))
    # Sparse openings only: no NPS barn elevation survives, so the invented
    # regular two-row window rhythm is removed; large doors + small high
    # square lights are the minimal barn read, kept regular where placed.
    for u in (-16,-4,10,22,34):
        s.win(S,(37.0-u)/59.4,0.8,4.7,5.9); s.win(N,(u+22.4)/59.4,0.8,4.7,5.9)
    for u in (-13,2,19,31):
        s.win(S,(37.0-u)/59.4,3.2,0.15,4.4,'door')
    s.win(((37.0,-10.3),(37.0,7.1)),0.5,3.4,0.15,4.6,'door')
    s.win(((37.0,-10.3),(37.0,7.1)),0.5,1.1,6.9,8.7)
    s.win(((-22.4,7.1),(-22.4,-10.3)),0.5,3.2,0.15,4.4,'door')
    s.win(((6.0,-12.5),(6.0,9.3)),0.12,1.0,5.2,7.2)
    # Enlarged cupola centred on transverse bay / barn centreline (v=-1.6)
    s.box(-0.4,4.4,-4.0,0.8,9.55,10.05,mat='trim')
    s.walls(0.0,4.0,-3.6,0.4,10.05,12.15,mat='trim')
    for u in (0.7,2.0,3.3): s.win(((0.0,-3.6),(4.0,-3.6)),u/4.0,0.6,10.35,11.85)
    for u in (0.7,2.0,3.3): s.win(((4.0,0.4),(0.0,0.4)),(4.0-u)/4.0,0.6,10.35,11.85)
    s.pyramid(2.0,-1.6,2.35,2.35,12.15,13.2,mat='roof')
    s.column(2.0,-1.6,13.2,13.85,0.06)
    s.band(-22.4,37.0,-10.3,7.1,6.05,6.4,mat='trim',off=0.1)
    s.band(-22.4,37.0,-10.3,7.1,0,0.7,mat='accent',off=0.07)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.4m/ridge 10.2m/total 13.2m incl cupola+finial: large dairy barn proportion from documented 57x195ft plan; Overture height 4.61m is ML underestimate, not used. Barn wall colour inferred weathered white (not stated).",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
