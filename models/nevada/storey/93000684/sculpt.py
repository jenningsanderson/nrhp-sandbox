#!/usr/bin/env python3
"""Piper--Beebe House (93000684), 2 S. A St., Virginia City.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF. 1876 two-story Italianate shiplap residence, east facing A St small setback, rectangular, two-bay front: square bay window three low-arched 1/1 sash with paired 1/1 above, adjacent front door arched transom recessed paneled vestibule entry canopy brackets single window above, asphalt hipped roof boxed cornice paneled frieze paired brackets, one-story rear shed. Photo 1 viewed (looking west).
MATCH: REJECTED top candidate c2954d54 Pipers Opera House 795.8m2 score50.1 - that is 97000217, point-in-footprint there; shared-footprint flag resolved by rejection. Rejected d5dfffcc ML fragment SE toward Opera/Courthouse. Stage-5 identity check: d5dfffcc 154.1m2 is an irregular 8-sided ML fragment abutting Piper's Opera House south edge (centroid east of the A-St house row, toward Opera/Courthouse), not a rectangular house; c033e7fa and sister 88a20162 form an aligned pair of rectangular 10-11x14-14.5m houses west/behind the Opera House as Section 7 states, c033 the southern of the pair for 2 S. A St. Kept c033e7fa, still assumptive flagged. Bay side verified: looking west in Photo 1 bay is right=north=-u, entry left=south=+u, as modelled. Plan depth/rear shed rooted inside footprint (main v -4.65..6.45, bay/canopy to v 7.25, rear shed to v -7.25). Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 10.1m at -107.0deg, v depth 14.5m, front facade at +v.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="93000684"; NAME="Piper--Beebe House"; GERS="c033e7fa-4e23-4bf1-9a30-87e0470dddf3"
ANG=-107.0; EAVE=7.0; TOTAL=8.6; W=10.1; D=14.5
WALL=[0.92, 0.9, 0.85, 1]; ROOF=[0.32, 0.3, 0.3, 1]; ACCENT=[0.45, 0.42, 0.38, 1]; TEXTURE="clapboard"
ANCHOR=(-119.650967825,39.31099485)
FOOTPRINTS=[
 {'gersId': 'c033e7fa-4e23-4bf1-9a30-87e0470dddf3', 'version': 3, 'outline': [[-119.6508699, 39.3110195], [-119.6510316, 39.3110574], [-119.6510658, 39.3109702], [-119.650904, 39.3109323], [-119.6508699, 39.3110195]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000da9c39daa7e95dc08a75aa7ccfa7434067aa7180aae95dc0e31698bad0a74340d2a2e30fabe95dc0ea831bdfcda743407a354069a8e95dc091e22da1cca74340da9c39daa7e95dc08a75aa7ccfa74340",-119.650967825,39.31099485)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2; V0,V1=-4.65,6.45  # main block; bay/canopy to v=7.25, rear shed to v=-7.25 = footprint
F=((-W2,V1),(W2,V1)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,V0),(-W2,V1)); Rt=((W2,V1),(W2,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 5: identity verified in docstring; bay/rear shed pulled inside
    # the 10.1x14.5m footprint, pediment hoods/bay panel from Photo 1.
    s.walls(-W2,W2,V0,V1,0,EAVE)
    s.roof_hip(-W2,W2,V0,V1,EAVE,TOTAL,2.6,over=0.4)
    s.walls(-4.4,-0.5,V1,7.25,0.8,3.9)  # square bay, north (-u), right in Photo 1
    s.walls(-W2,W2,-D2,V0,0,3.2)  # rear one-story shed, inside footprint
    s.roof_shed_v(-W2,W2,-D2,V0,2.8,3.5,over=0.2)
    s.band(-W2,W2,V0,V1,0,0.8,mat='trim',off=0.06)  # raised basement
    # Openings
    for t in (0.2,0.5,0.8): s.win(((-4.4,7.25),(-0.5,7.25)),t,0.78,1.15,3.55,'arch')
    s.box(-4.55,-0.35,V1,7.4,3.9,4.12,mat='trim')  # bay cornice
    s.box(-4.2,-0.7,7.25,7.33,0.35,0.75,mat='accent')  # paneled apron below bay
    for u in (-3.3,-1.6,3.4):  # paired over bay + single over entry
        s.win(F,(u+W2)/W,0.8,4.4,6.5,'arch')
        s.box(u-0.65,u+0.65,V1,V1+0.22,6.62,6.82,mat='trim')  # pediment hood slab
        s.box(u-0.12,u+0.12,V1,V1+0.22,6.82,7.02,mat='trim')
    s.win(F,(3.4+W2)/W,1.2,0.85,3.5,'door')
    for t in (0.22,0.5,0.78):
        s.win(Lf,t,0.85,1.2,3.3,'arch'); s.win(Lf,t,0.85,4.4,6.4,'arch')
        s.win(Rt,t,0.85,1.2,3.3,'arch'); s.win(Rt,t,0.85,4.4,6.4,'arch')
    s.win(Bk,0.35,0.85,1.2,2.7,'arch'); s.win(Bk,0.65,0.85,1.2,2.7,'arch')
    # Refinement
    s.box(2.15,4.65,V1,7.25,3.72,3.92,mat='trim')  # entry canopy, inside footprint
    s.column(2.35,7.05,0.85,3.72,0.09); s.column(4.45,7.05,0.85,3.72,0.09)
    s.brackets(((2.15,7.3),(4.65,7.3)),3.72,n=5)
    s.band(-W2,W2,V0,V1,6.55,7.0,mat='trim',off=0.1)
    s.brackets(((-W2,V1+0.35),(W2,V1+0.35)),6.95,n=10)
    s.steps(F,(3.4+W2)/W,w=1.9,top=0.85,n=4)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.0m/total 8.6m from nomination form + photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
