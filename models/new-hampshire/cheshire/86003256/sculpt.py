#!/usr/bin/env python3
"""Point Comfort (86003256), S. Skatutakee Rd., Harrisville.
Evidence read/viewed: NPS Text + Photos (front with screened porch, rear/side with garage). 1892 2.5-story yellow-shingled T-shaped summer cottage, steeply pitched gables, original lakeside porch incorporated + early-20c porch skirting south/east, oriel-like triangular bay west, staggered-butt shingle bands, multi-paned windows, scored rake boards. Front gable: two windows + small attic window over full-width screened porch (photo).
MATCH: ASSUMPTIVE identity_held: chosen 977603c4 140.0m2 dist39.7m score0.3, by far nearest (next 79.2m), isolated lakeside cottage footprint size/T-plan convergence, S Skatutakee Rd south/lake north. REJECTED ee14a98a 117.9m2 dist79.2m implausible 13.0m ML height (trees/outbuilding); southern candidates 181-211m are other shore cottages/outbuildings.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0deg from east.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="86003256"; NAME='Point Comfort'; GERS="977603c4-444c-4d01-b8c5-dcfaa6d586a5"
ANG=0; EAVE=5.2; TOTAL=8.6
WALL=[0.85, 0.72, 0.42, 1]; ROOF=[0.3, 0.28, 0.27, 1]; ACCENT=[0.25, 0.3, 0.3, 1]; TEXTURE="shingle"
ANCHOR=(-72.0841233, 42.936346099999994)
FOOTPRINTS=[
 {'gersId': '977603c4-444c-4d01-b8c5-dcfaa6d586a5', 'version': 4, 'outline': [[-72.0841381, 42.9363652], [-72.0841903, 42.9363643], [-72.0841876, 42.936276], [-72.0840335, 42.9362785], [-72.0840368, 42.9363876], [-72.0841387, 42.9363859], [-72.0841381, 42.9363652]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000070000003ff6c484620552c0668e9bd0da774540fd48b65f630552c02bd20ec9da774540a42e6354630552c0cd0358e4d77745402e910bce600552c056b950f9d777454046eae2db600552c0a230838cdb774540fd344987620552c0bf77407edb7745403ff6c484620552c0668e9bd0da774540",-72.0841233,42.936346099999994)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)

    s.walls(-3.0,5.0,-4.6,3.2,0,5.2); s.roof_gable(-3.0,5.0,-4.6,3.2,5.2,8.6,axis='v',over=0.35)
    s.walls(-5.2,7.0,-7.5,-3.4,0,4.6); s.roof_gable(-5.2,7.0,-7.5,-3.4,4.6,7.3,axis='u',over=0.35)

    F=((-3.0,3.2),(5.0,3.2)); Bk=((7.0,-7.5),(-5.2,-7.5)); Wf=((-3.0,3.2),(-3.0,-4.6)); Ef=((5.0,-4.6),(5.0,3.2))
    for t in (0.32,0.68): s.win(F,t,0.9,3.4,5.0)
    s.win(F,0.5,0.6,6.2,7.3)
    for t in (0.2,0.5,0.8): s.win(Bk,t,0.9,1.1,2.7); s.win(Bk,t,0.9,3.2,4.4)
    for t in (0.3,0.7): s.win(Wf,t,0.85,3.3,4.9); s.win(Ef,t,0.85,1.1,2.7); s.win(Ef,t,0.85,3.3,4.9)
    # screened lakeside porch (north, +v)
    s.walls(-3.0,5.0,3.2,4.55,0,0.5,mat='accent'); s.box(-3.1,5.1,3.1,4.65,2.85,3.05,mat='roof')
    for u in (-2.6,-0.7,1.2,3.1,4.7): s.column(u,4.45,0.5,2.85,0.07)
    Pf=((-3.0,4.55),(5.0,4.55))
    for t in (0.14,0.32,0.5,0.68,0.86): s.win(Pf,t,1.25,0.6,2.75)
    s.win(F,0.5,1.0,0.15,2.5,'door')
    # triangular oriel bay, west
    s.prism([(-3.0,-0.6),(-4.1,0.5),(-3.0,1.6)],1.2,4.4,mat='wall',cap='roof')

    for h in (1.7,3.1,4.55): s.band(-3.0,5.0,-4.6,3.2,h,h+0.22,mat='trim',off=0.05)
    s.chimney(3.8,-5.4,6.0,8.2,0.7,mat='accent')
    s.band(-5.2,7.0,-7.5,-3.4,0,0.5,mat='accent',off=0.05)

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.2m/total 8.6m from nomination form + photo proportion; Overture height not relied on.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
