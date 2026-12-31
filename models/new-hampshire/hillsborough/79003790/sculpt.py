#!/usr/bin/env python3
"""Zimmerman House (79003790), 223 Heather St., Manchester.
Evidence read/viewed: NPS nomination Section 7 text + Photos PDF (cache-hillsborough-3). Frank Lloyd Wright 1951 one-level Prairie/Usonian: floating concrete slab, massive central L chimney, tee plan, two bedrooms + two-car carport under long low floating gable roof deep overhangs, cypress interior; photo1 front small square clerestory band over brick, photo2 rear glass wall/doors under deep eaves.
MATCH: confident: score35.8 dist4.2 area302, elongated tee footprint matches house+carport, next candidate 249m away. GERS 358e018a-0ef5-46e1-9bd7-f4e1670af013 v1 score35.8 dist4.2m area302.4m2, Overture 2026-12-16.0. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u at -35.5deg from east, dimensions explicit in build(). No procedural generator.
Heights eave 3.2m total 5.6m from nomination form/photo proportion.
"""
import math, sys
from pathlib import Path
REF="79003790"; NAME='Zimmerman House'; GERS="358e018a-0ef5-46e1-9bd7-f4e1670af013"
ANG=-35.5; EAVE=3.2; TOTAL=5.6
WALL=[0.58, 0.32, 0.24, 1]; ROOF=[0.38, 0.3, 0.24, 1]; ACCENT=[0.35, 0.22, 0.15, 1]; TEXTURE="brick"
ANCHOR=(-71.46285578333334, 43.02175706666667)
FOOTPRINTS=[{'gersId': '358e018a-0ef5-46e1-9bd7-f4e1670af013', 'version': 1, 'outline': [[-71.4626379, 43.0216569], [-71.462596, 43.0217075], [-71.4629369, 43.0218586], [-71.4629447, 43.0218491], [-71.4629752, 43.0218626], [-71.463011, 43.0218193], [-71.4629261, 43.0217817], [-71.4629457, 43.0217581], [-71.462862, 43.021721], [-71.4628805, 43.0216988], [-71.4627966, 43.0216616], [-71.4627568, 43.0217096], [-71.4626379, 43.0216569]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d000000f898fedb9bdd51c0cb9d3ea7c5824540abd0402c9bdd51c0f949b54fc7824540256717c2a0dd51c074113a43cc824540d196cee2a0dd51c038f988f3cb824540fbb6bb62a1dd51c0b500c864cc8245400cace3f8a1dd51c0f7f58df9ca824540c0fdca94a0dd51c05d9324bec9824540ba5400e7a0dd51c028f62bf8c8824540ea23f0879fdd51c07651f4c0c7824540315d88d59fdd51c0652eba06c7824540cd6ca1759edd51c01ecaabcec58245401a80b2ce9ddd51c02f015361c7824540f898fedb9bdd51c0cb9d3ea7c5824540",-71.46285578333334,43.02175706666667)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-14,10,-5,5,0,3.2); s.roof_gable(-14,10,-5,5,3.2,4.35,axis='u',over=1.3)  # stage5: lower/flatter gable, deeper overhangs
    s.walls(10,20.5,-1,7.5,0,0.4); s.roof_gable(10,20.5,-1,7.5,3.05,4.15,axis='u',over=1.2)  # carport under same floating plane
    s.walls(-8,-3,-6.2,-1,0,2.9); s.roof_gable(-8,-3,-6.2,-1,2.9,3.55,axis='v',over=0.9)  # tee stem, no shed wing

    F=((-14,-5),(10,-5)); B=((10,5),(-14,5))
    for i in range(11): s.win(F,0.08+i*0.075,0.55,2.25,2.8)
    s.win(F,0.92,1.0,0.2,2.4,'door')
    for u in (-11,-7,-3,1,5,8): s.win(B,(10-u)/24,1.7,0.5,2.7)
    for v in (-3,0,3): s.win(((-14,5),(-14,-5)),(5-v)/10,1.2,0.6,2.6)

    s.box(-2.2,1.2,-2.0,0.2,0,5.6,mat='wall'); s.box(-2.2,-0.4,0.2,1.8,0,5.6,mat='wall')  # massive L chimney (stage5)
    s.box(-2.4,1.4,-2.2,0.4,5.35,5.6,mat='accent'); s.box(-2.4,-0.2,0.4,2.0,5.35,5.6,mat='accent')
    s.box(10.0,10.35,-1,7.5,0.4,3.0,mat='accent')  # dark carport void back wall
    for u,v in [(11,-0.5),(11,7),(20,-0.5),(20,7),(15.5,-0.5),(15.5,7)]: s.column(u,v,0.4,3.1,0.14)
    s.band(-14,10,-5,5,2.95,3.2,mat='accent',off=0.08)
    s.box(-14.4,10.4,-5.4,5.4,0,0.35,mat='trim'); s.box(10.0,20.9,-1.4,7.9,0,0.35,mat='trim'); s.box(-8.4,-2.6,-6.6,-0.6,0,0.35,mat='trim')  # tee-plan floating slab, notch open (stage5)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.2m/total 5.6m from nomination form + photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
