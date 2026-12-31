#!/usr/bin/env python3
"""Howe--Quimby House (80000295), NW of Hopkinton on Sugar Hill Rd., Hopkinton.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (text+photos). c.1780 central-chimney 2.5-storey frame Georgian dwelling, 1.5-storey ell, facade south five bays, gable end to road, 9/6 sash, Greek Revival remodelled entries with projecting cornices/pilasters/half sidelights, fieldstone foundation, projecting eaves with corner returns, clapboards, dormers on ell, screened rear porch, asphalt gable roof. Photo 1 (south+east elevations) viewed.
MATCH: assumptive identity_held: polygon-overlap candidates only (NRHP polygon, dist to polygon point meaningless). REJECTED 456c79c2 448m2 L-shaped complex 109m (barn-scale merged outline, too large for house+ell); chosen a01b484b 131m2 10.9x12.2m rectangle 63.7m as house+ell merged outline, main 5-bay block at south front, ell behind within footprint. Identity not address-proven. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0deg from east, v = u+90deg. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="80000295"; NAME="Howe--Quimby House"; GERS="a01b484b-1f0c-47b7-9cb6-964fd77b93f2"
ANG=0; EAVE=5.6; TOTAL=8.5
WALL=[0.92, 0.9, 0.84, 1]; ROOF=[0.34, 0.33, 0.33, 1]; ACCENT=[0.5, 0.42, 0.36, 1]; TEXTURE="clapboard"
ANCHOR=(-71.699701, 43.158451)
FOOTPRINTS=[
 {'gersId': 'a01b484b-1f0c-47b7-9cb6-964fd77b93f2', 'version': 4, 'outline': [[-71.699768, 43.158396], [-71.699634, 43.158396], [-71.699634, 43.158506], [-71.699768, 43.158506], [-71.699768, 43.158396]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000064b2b8ffc8ec51c09be8f35146944540dc4aafcdc6ec51c09be8f35146944540dc4aafcdc6ec51c0221cb3ec4994454064b2b8ffc8ec51c0221cb3ec4994454064b2b8ffc8ec51c09be8f35146944540",-71.699701,43.158451)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-5.4,5.4,-6.1,2.6,0,5.6)  # main 5-bay block, facade south -v
    s.roof_gable(-5.4,5.4,-6.1,2.6,5.6,8.5,axis='u',over=0.45)
    s.walls(-1.5,5.4,2.6,6.1,0,4.2)  # 1.5-storey ell behind, east offset
    s.roof_gable(-1.5,5.4,2.6,6.1,4.2,6.6,axis='v',over=0.35)
    F=((5.4,-6.1),(-5.4,-6.1)); E=((5.4,-6.1),(5.4,2.6)); W=((-5.4,2.6),(-5.4,-6.1))
    s.win(F,0.5,1.25,0.25,2.75,'door')
    # half sidelights flanking front door
    for u in (-0.95,0.95): s.win(F,(5.4-u)/10.8,0.38,0.9,2.6)
    for u in (-4.3,-2.15,2.15,4.3):
        s.win(F,(5.4-u)/10.8,0.85,0.95,2.75); s.win(F,(5.4-u)/10.8,0.85,3.55,5.15)
    for v in (-4.2,-1.4,1.4):  # regular side rhythm; colliding east door removed
        s.win(E,(v+6.1)/8.7,0.8,0.95,2.7); s.win(E,(v+6.1)/8.7,0.8,3.55,5.1)
        s.win(W,(2.6-v)/8.7,0.8,0.95,2.7); s.win(W,(2.6-v)/8.7,0.8,3.55,5.1)
    for u in (0.5,3.6): s.win(((5.4,6.1),(-1.5,6.1)),(5.4-u)/6.9,0.8,1.0,2.6)
    s.dormer(1.8,4.6,'E',4.35,w=0.95,h=1.25,depth=1.2); s.dormer(1.8,4.6,'W',4.35,w=0.95,h=1.25,depth=1.2)
    # Stage 5: ell entry on east face of ell with sunburst fanlight + sidelights
    EE=((5.4,2.6),(5.4,6.1))
    s.win(EE,0.5,1.05,0.25,2.55,'door')
    s.win(EE,0.5,1.05,2.62,3.25,'arch')  # fanlight over ell door
    for t in (0.28,0.72): s.win(EE,t,0.36,0.9,2.5)  # half sidelights
    s.box(5.35,5.95,3.35,5.35,3.32,3.52,mat='trim')  # projecting cornice
    for v in (3.55,5.15): s.box(5.38,5.62,v-0.13,v+0.13,0.2,3.32,mat='trim')
    # Stage 5: screened rear porch in NW quadrant inside footprint rectangle
    # (rear of main block, west of ell): posts, screen panels, shed roof.
    s.box(-5.4,-1.5,2.6,6.1,0,0.22,mat='accent')  # porch deck/foundation
    for u,v in ((-5.25,5.95),(-3.45,5.95),(-1.65,5.95),(-5.25,4.3)):
        s.column(u,v,0.22,3.05,0.09)
    # screen panels: thin accent panels between posts, rail below
    s.box(-5.3,-1.6,5.98,6.08,1.0,2.95,mat='accent')
    s.box(-5.38,-5.28,2.7,6.05,1.0,2.95,mat='accent')
    s.rail(((-5.3,6.02),(-1.6,6.02)),0.25,1.0,n=12)
    s.roof_shed_v(-5.4,-1.5,2.6,6.1,3.45,3.05,over=0.22)
    s.win(((-1.5,2.6),(-5.4,2.6)),0.35,1.0,0.25,2.5,'door')  # rear door to porch
    s.chimney(0.6,-1.75,7.2,9.3,w=1.5,mat='accent')  # massive central chimney
    s.box(-1.05,1.05,-6.65,-6.05,2.95,3.18,mat='trim')
    for u in (-0.85,0.85): s.box(u-0.14,u+0.14,-6.28,-6.05,0.2,2.95,mat='trim')
    s.band(-5.4,5.4,-6.1,2.6,5.25,5.6,mat='trim',off=0.1)
    s.band(-5.4,5.4,-6.1,2.6,0,0.55,mat='accent',off=0.07)
    s.steps(F,0.5,w=2.0,top=0.25,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.6m/total 8.5m: 2.5 storeys + steep gable from Photo 1; Overture height 3.24m is ML underestimate, not used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
