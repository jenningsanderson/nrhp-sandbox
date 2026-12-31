#!/usr/bin/env python3
"""Smith--Mason Farm (86003255), NW of Meadow and Old Roxbury Rds. intersection, Harrisville.
Evidence read/viewed: NPS Text Section 7 + Photos (guest-house south front, barn, east side of main+barn). Farm complex: 1.5-story white clapboard farmhouse, older east ell, south porches, 3 large south gabled dormers, 1904 fieldstone chimney west gable, shed to large red 3-story barn with square cupola; small white cottage west of main house, two 1.5-story gabled sections at right angles, covered entry porch. Modelled building is the west cottage/guest house in Photo 1 (white, pedimented porch, two chimneys), the only defensible single footprint; main house+barn not modelled.
MATCH: ASSUMPTIVE identity_held: chosen c419a1c4 125.5m2 dist26.3m score13.7, nearest footprint, west of the large complex = cottage west of main house per text. REJECTED 308d20e0 496.9m2 dist62.4m merged L-shaped main-house/barn blob (>50m, no defensible single-building outline); de230f46 209m dist209m freestanding barn across road. Complex partial: principal farmhouse+barn unmodelled.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0deg from east.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="86003255"; NAME='Smith--Mason Farm'; GERS="c419a1c4-1024-4f5f-b435-22ace714a88d"
ANG=0; EAVE=3.6; TOTAL=6.2
WALL=[0.93, 0.92, 0.88, 1]; ROOF=[0.35, 0.33, 0.32, 1]; ACCENT=[0.45, 0.24, 0.18, 1]; TEXTURE="clapboard"
ANCHOR=(-72.156471, 42.9314934)
FOOTPRINTS=[
 {'gersId': 'c419a1c4-1024-4f5f-b435-22ace714a88d', 'version': 2, 'outline': [[-72.156409, 42.931457], [-72.156409, 42.931548], [-72.156564, 42.931548], [-72.156564, 42.931457], [-72.156409, 42.931457]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000034f3e49a020a52c0ad50a4fb3977454034f3e49a020a52c0bd5301f73c774540c8ee0225050a52c0bd5301f73c774540c8ee0225050a52c0ad50a4fb3977454034f3e49a020a52c0ad50a4fb39774540",-72.156471,42.9314934)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Cottage/guest house in chosen footprint: two 1.5-story sections at
    # RIGHT ANGLES (stage-5: east section ridge turned north-south).
    s.walls(-7.4,0.2,-2.0,5.8,0,3.6); s.roof_gable(-7.4,0.2,-2.0,5.8,3.6,6.2,axis='u',over=0.3)
    s.walls(0.2,5.0,-3.0,4.2,0,3.0); s.roof_gable(0.2,5.0,-3.0,4.2,3.0,5.4,axis='v',over=0.3)
    F=((-7.4,-2.0),(0.2,-2.0)); Bk=((0.2,5.8),(-7.4,5.8)); Wf=((-7.4,5.8),(-7.4,-2.0)); Ef=((5.0,-3.0),(5.0,4.2)); F2=((0.2,-3.0),(5.0,-3.0))
    for t in (0.18,0.82): s.win(F,t,0.85,1.0,2.6); s.win(Bk,t,0.85,1.0,2.6)
    s.win(F,0.5,1.05,0.15,2.45,'door')
    for t in (0.3,0.7): s.win(Wf,t,0.8,1.0,2.5); s.win(Ef,t,0.8,1.0,2.4); s.win(F2,t,0.85,0.9,2.4)
    s.win(F2,0.5,0.8,3.6,4.7)  # gable window, turned section (no undocumented dormers)
    # pedimented entry porch, south
    s.box(-5.2,-2.0,-3.9,-2.0,2.75,2.95,mat='trim'); s.roof_gable(-5.2,-2.0,-3.9,-2.0,2.95,3.75,axis='v',over=0.15)
    s.column(-4.95,-3.65,0,2.75,0.09); s.column(-2.25,-3.65,0,2.75,0.09)
    s.rail(((-4.95,-3.65),(-2.25,-3.65)),0.1,0.95,n=9)
    s.band(-7.4,0.2,-2.0,5.8,0,0.45,mat='roof',off=0.05)
    s.chimney(-6.2,1.9,5.2,7.0,0.65,mat='accent'); s.chimney(-1.2,1.9,5.2,7.0,0.65,mat='accent')  # brick-red accent
    s.box(-7.55,0.35,-2.15,5.95,3.45,3.65,mat='trim')
    # Stage-5: principal farmhouse + shed + red barn east/north of cottage
    # (documented complex; beyond cottage footprint, placement from text:
    # cottage west of main house, shed to barn. Footprint remains complex.)
    s.walls(9.0,19.0,-2.5,4.5,0,3.6); s.roof_gable(9.0,19.0,-2.5,4.5,3.6,6.4,axis='u',over=0.3)
    s.walls(19.0,23.0,-1.0,4.0,0,3.0); s.roof_gable(19.0,23.0,-1.0,4.0,3.0,5.0,axis='u',over=0.25)  # older east ell
    MF=((9.0,-2.5),(19.0,-2.5))
    for t in (0.15,0.38,0.62,0.85): s.win(MF,t,0.9,1.0,2.6)
    s.win(MF,0.5,1.05,0.15,2.5,'door')
    for u in (11.0,14.0,17.0): s.dormer(u,-1.9,'S',3.75,w=1.5,h=1.3,depth=1.5)  # 3 large south gabled dormers
    s.box(9.5,18.5,-4.0,-2.5,2.7,2.9,mat='trim')  # south porch
    for u in (9.8,12.5,15.5,18.2): s.column(u,-3.8,0,2.7,0.09)
    s.chimney(9.4,1.0,0,7.2,w=0.95,mat='roof')  # 1904 fieldstone west-gable chimney (grey)
    s.walls(12.0,16.0,4.5,7.0,0,2.6); s.roof_shed_v(12.0,16.0,4.5,7.0,3.2,2.7,over=0.2)  # shed
    s.walls(10.0,20.0,7.0,14.0,0,5.0,mat='accent'); s.roof_gable(10.0,20.0,7.0,14.0,5.0,8.5,axis='u',over=0.35)  # large red barn
    s.win(((10.0,7.0),(20.0,7.0)),0.5,3.0,0.1,3.6,'door')
    for t in (0.18,0.82): s.win(((10.0,7.0),(20.0,7.0)),t,0.9,1.4,2.8); s.win(((10.0,7.0),(20.0,7.0)),t,0.9,3.6,4.8)
    s.box(14.3,15.7,9.8,11.2,8.3,9.6,mat='trim'); s.pyramid(15.0,10.5,0.95,0.95,9.6,10.5)  # square cupola
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 6.2m from nomination form + photo proportion; Overture height not relied on.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
