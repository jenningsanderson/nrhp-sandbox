#!/usr/bin/env python3
"""Samuel Tenney House (80000306), 65 High St., Exeter.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (text+photos). c.1798 two-story frame house, front block 22x48ft five-bay facade, central Doric-pedimented projecting doorway, partial third story/clerestory 22x30ft over central three bays with closed-pediment gable + arched attic window, low hip roofs with lattice balustrades/urn finials over outer bays, end-wall chimneys, corner pilasters; 1893 rear two-story wing 30x22ft with porches. Photo 1 viewed (facade + east end + wing).
MATCH: assumptive (reassigned by size/complex convergence). REJECTED top 6bd6113c 41.0m2 dist10.0 (far too small, outbuilding) and 5cbe4be1 128.8m2 dist11.7 east (neighbour/partial, no clerestory complex). Chosen c7dcd8c1 v2 score25.4 dist14.6m area185.0: north strip 13.6x5.5m = front block 48x22ft, south block = rear wing+porches - size/complex convergence, assumptive flagged. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at -4.5deg from east, v = u+90deg. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="80000306"; NAME="Samuel Tenney House"; GERS="c7dcd8c1-b8df-43fe-b7a5-87f08277e5f6"
ANG=-4.5; EAVE=7.0; TOTAL=12.0
WALL=[0.62, 0.66, 0.68, 1]; ROOF=[0.3, 0.3, 0.32, 1]; ACCENT=[0.92, 0.92, 0.9, 1]; TEXTURE="clapboard"
ANCHOR=(-70.9395843625,42.9804890875)
FOOTPRINTS=[
 {'gersId': 'c7dcd8c1-b8df-43fe-b7a5-87f08277e5f6', 'version': 2, 'outline': [[-70.9394995, 42.9805454], [-70.9396662, 42.980555], [-70.9396715, 42.9805051], [-70.9396466, 42.9805037], [-70.9396563, 42.9804135], [-70.9395194, 42.9804057], [-70.9395101, 42.9804923], [-70.9395053, 42.980492], [-70.9394995, 42.9805454]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000efc682c220bc51c0229ffc82827d4540068ab37d23bc51c0f37684d3827d4540ee5eee9323bc51c0d607ed30817d45400c337e2b23bc51c0b28d2e25817d4540be7e2d5423bc51c0488787307e7d4540483dfa1521bc51c0ef2719ef7d7d4540c070f8ee20bc51c06b3d8dc5807d4540cb7ad6da20bc51c0acfe08c3807d4540efc682c220bc51c0229ffc82827d4540",-70.9395843625,42.9804890875)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-7.6,6.8,0.6,6.7,0,7.0)  # front block 48x22ft (14.4m wide), facade +v north
    s.walls(-4.6,5.4,-7.6,0.6,0,5.6)  # 1893 rear wing lowered so it no longer dominates
    s.roof_gable(-4.6,5.4,-7.6,0.6,5.6,7.8,axis='v',over=0.3)
    s.walls(-5.0,4.2,0.6,6.7,7.0,10.0)  # clerestory 30ft wide over central bays
    s.roof_gable(-5.0,4.2,0.6,6.7,10.0,12.0,axis='v',over=0.3)
    s.roof_hip(-7.6,-5.0,0.6,6.7,7.0,7.7,0.8,over=0.2)  # low hips over outer bays
    s.roof_hip(4.2,6.8,0.6,6.7,7.0,7.7,0.8,over=0.2)

    F=((-7.6,6.7),(6.8,6.7)); Bk=((5.4,-7.6),(-4.6,-7.6))
    for u in (-6.2,-3.3,2.5,5.4):
        s.win(F,(u+7.6)/14.4,1.0,1.1,3.5); s.win(F,(u+7.6)/14.4,1.0,4.3,6.5)
    s.win(F,(-0.4+7.6)/14.4,1.35,0.35,3.3,'door')
    for u in (-3.4,-0.4,2.6): s.win(((-5.0,6.7),(4.2,6.7)),(u+5.0)/9.2,1.0,7.7,9.7)
    s.win(((-5.0,6.7),(4.2,6.7)),0.5,0.8,10.35,11.5,'arch')  # pediment attic window
    for v in (2.0,5.0):
        s.win(((-7.6,0.6),(-7.6,6.7)),(v-0.6)/6.1,0.95,1.1,3.5); s.win(((-7.6,0.6),(-7.6,6.7)),(v-0.6)/6.1,0.95,4.3,6.5)
        s.win(((6.8,6.7),(6.8,0.6)),(6.7-v)/6.1,0.95,1.1,3.5); s.win(((6.8,6.7),(6.8,0.6)),(6.7-v)/6.1,0.95,4.3,6.5)
    for u in (-3.0,0.4,3.6): s.win(Bk,(5.4-u)/10.0,0.95,1.1,3.3); s.win(Bk,(5.4-u)/10.0,0.95,4.1,5.9)

    s.band(-7.6,6.8,0.6,6.7,6.6,7.0,mat='trim',off=0.1)
    for u in (-7.6,6.8): s.box(u-0.28,u+0.28,6.45,6.85,0,7.0,mat='trim')  # corner pilasters
    # Projecting Doric-pedimented doorway: paired columns + entablature + pediment,
    # door left visible (no solid surround block).
    for u in (-1.55,0.75): s.column(u,7.3,0.35,3.55,r=0.16)
    for u in (-1.85,1.05): s.box(u-0.16,u+0.16,6.68,6.92,0.3,3.55,mat='trim')  # door pilasters
    s.box(-1.95,1.15,6.65,7.55,3.55,3.95,mat='trim')  # entablature
    s.roof_gable(-1.95,1.15,6.6,7.6,3.95,4.75,axis='v',over=0.08,gable='trim')  # triangular pediment
    # Lattice balustrades with urn finials over BOTH outer-bay hip roofs:
    # rails on front, outer and rear edges of each hip, urns at the corners.
    for u0,u1 in ((-7.6,-5.0),(4.2,6.8)):
        s.rail(((u0,6.75),(u1,6.75)),7.5,8.35,n=7)
        s.rail(((u1,0.7),(u0,0.7)),7.5,8.35,n=7)
        s.rail(((u0 if u0<0 else u1,0.7),(u0 if u0<0 else u1,6.75)),7.5,8.35,n=13)
        for u,v in ((u0,6.75),(u1,6.75),(u0,0.7),(u1,0.7)):  # urn finials
            s.cyl(u,v,0.15,8.35,8.65,mat='trim',seg=8); s.cone(u,v,0.19,8.65,9.05,mat='trim',seg=8)
    s.chimney(-6.4,3.6,7.0,11.6,w=1.15,mat='accent'); s.chimney(5.6,3.6,7.0,11.6,w=1.15,mat='accent')  # end-wall chimneys
    s.box(-5.6,6.0,-8.15,-7.6,0.25,0.5,mat='trim')  # rear porch deck
    for u in (-5.2,-1.5,2.2,5.6): s.column(u,-7.95,0.5,3.1,r=0.09)
    s.box(-5.6,6.0,-8.2,-7.55,3.1,3.35,mat='roof')
    s.steps(F,(-0.4+7.6)/14.4,w=2.2,top=0.45,n=3)
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.0m two stories; total 12.0m clerestory ridge from photo; Overture height 8.55m between eave and ridge, corroborating scale.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
