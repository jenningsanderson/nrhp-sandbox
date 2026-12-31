#!/usr/bin/env python3
"""Wakefield Public Library (83001132), Mountain Laurel Rd., Wakefield.
Evidence read/viewed: NPS nomination Section 7 (OCR text) + Photos PDF page 1 rendered/viewed. Wooden library, two-story main block facing street (east), 1.5-story rear wing, one-story privy/rear entry, brick vault behind connected by enclosed bridge; clapboard, granite foundation, truncated hip roof main, lower gable over shallow pedimented entry pavilion centre east facade, monumental fluted Composite pilasters at corners/pavilion, wide sillboard/watertable, first-story 1/1 windows with shutters and cornice trim, short double casements second story on moulded board, heavy box cornice modillions/dentils/pulvinated frieze pedimented over pavilion, tall brick chimney north slope, three-bay facade, double doors, granite steps; wing gable intersecting hip, plainer cornice, 6/6 sash. Photo 1 viewed: white, pedimented pavilion, dark shutters, hip roof.
MATCH: confident reassignment: REJECTED top 1a95367b unnamed ML 296m2 at 3.9m (merged/oversize) and ad34622f Old Town Hall; chosen e1fee1a6 named Wakefield Public Library exact, 128m2, main-block+rear-wing shape matching Section 7 despite 33m NRHP point offset. Chosen e1fee1a6-22cd-4a54-9fbb-8033e14c9577 v2 score 32.0 dist 33.0m area 128m2 sources ['OpenStreetMap', 'Microsoft ML Buildings']. Anchor = footprint ring vertex-mean, never NRHP point [-71.02959408599997, 43.56916085200004].
Frame: u at -66.1deg, front toward +v unless noted in build comments.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="83001132"; NAME="Wakefield Public Library"; GERS="e1fee1a6-22cd-4a54-9fbb-8033e14c9577"
ANG=-66.1; EAVE=6.8; TOTAL=9.2
WALL=[0.94, 0.93, 0.88, 1]; ROOF=[0.3, 0.3, 0.32, 1]; ACCENT=[0.18, 0.22, 0.2, 1]; TEXTURE="clapboard"
ANCHOR=(-71.02997132499999,43.5693986875)
FOOTPRINTS=[
 {'gersId': 'e1fee1a6-22cd-4a54-9fbb-8033e14c9577', 'version': 2, 'outline': [[-71.0298522, 43.5693928], [-71.0298999, 43.5694712], [-71.030002, 43.5694386], [-71.0299895, 43.5694181], [-71.0300766, 43.5693903], [-71.030048, 43.5693432], [-71.0299545, 43.5693731], [-71.0299479, 43.5693622], [-71.0298522, 43.5693928]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000acad3319e9c151c0f849ffdce1c84540d62945e1e9c151c0c701aa6ee4c845402234828debc151c03e0a325de3c845404c6e1459ebc151c00fa03ab1e2c84540fe5767c6ecc151c06f9406c8e1c84540da53724eecc151c09919ec3ce0c845408e7747c6eac151c06fdcbd37e1c845405ec598aaeac151c0104a4edce0c84540acad3319e9c151c0f849ffdce1c84540",-71.02997132499999,43.5693986875)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)

    # Stage 1: main u -5.0..4.5 v -0.5..8.5 (front +v east); rear wing
    # u -2.6..3.1 v -8.1..0.0; entry pavilion projecting at centre u=-0.25.
    s.walls(-5.0,4.5,-0.5,8.5,0,6.8); s.roof_hip(-5.0,4.5,-0.5,8.5,6.8,9.2,3.2,over=0.4)
    s.walls(-2.6,3.1,-8.1,0.0,0,5.0); s.roof_gable(-2.6,3.1,-8.1,0.0,5.0,7.8,axis="v",over=0.3)
    s.walls(-1.7,1.2,8.5,9.35,0,6.8); s.roof_gable(-1.7,1.2,8.5,9.35,6.8,8.3,axis="v",over=0.25)
    s.walls(-1.2,1.4,-9.6,-8.1,0,3.0); s.roof_shed_v(-1.2,1.4,-9.6,-8.1,3.0,3.4,over=0.15)  # rear entry/bridge
    # STAGE2 openings/features
    F=((-5.0,8.5),(4.5,8.5))
    s.win(((-1.7,9.35),(1.2,9.35)),0.5,1.7,0.35,3.0,'door')
    s.win(((-1.7,9.35),(1.2,9.35)),0.5,1.0,4.1,5.7)
    for t in (0.18,0.82): s.win(F,t,1.25,1.0,3.4); s.win(F,t,1.5,4.35,5.75)
    for seg in (((-5.0,8.5),(-5.0,-0.5)),((4.5,-0.5),(4.5,8.5))):
        for t in (0.3,0.7): s.win(seg,t,1.15,1.0,3.4); s.win(seg,t,1.35,4.35,5.75)
    for t in (0.25,0.5,0.75):
        s.win(((-2.6,0.0),(-2.6,-8.1)),t,1.0,1.0,3.0)
        s.win(((3.1,-8.1),(3.1,0.0)),t,1.0,1.0,3.0)
    s.win(((-2.6,-8.1),(3.1,-8.1)),0.35,1.0,1.0,3.0); s.win(((-2.6,-8.1),(3.1,-8.1)),0.5,0.8,5.6,6.8)
    s.box(-0.6,1.6,-12.2,-9.8,0,3.2,mat='accent')  # brick vault behind, documented
    # STAGE3 refinement: pilasters, cornice/sill bands, shutters, chimney, steps
    for u in (-4.85,4.35,-1.6,1.1): s.box(u-0.28,u+0.28,8.42,8.72,0.4,6.8,mat='trim')
    s.band(-5.0,4.5,-0.5,8.5,6.25,6.8,mat='trim',off=0.16)
    s.band(-5.0,4.5,-0.5,8.5,4.05,4.35,mat='trim',off=0.1)
    s.band(-5.0,4.5,-0.5,8.5,0,0.7,mat='accent',off=0.08)
    for u in (-3.3,2.8):
        s.box(u-1.05,u-0.68,8.5,8.62,1.0,3.4,mat='accent'); s.box(u+0.68,u+1.05,8.5,8.62,1.0,3.4,mat='accent')
    s.chimney(-3.6,3.6,7.6,10.4,w=1.1,mat='accent')
    s.steps(((-1.7,9.35),(1.2,9.35)),0.5,w=2.6,top=0.4,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.8m/total 9.2m from nomination form, stated dimensions where given, and photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
