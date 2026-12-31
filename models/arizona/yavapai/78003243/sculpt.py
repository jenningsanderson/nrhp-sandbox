#!/usr/bin/env python3
"""Morrison House (78003243), 300 S. Marina, Prescott, Arizona.
Evidence read/viewed: NPS nomination inventory Text PDF (physical description) + Photos PDF viewed in cache-az5-1. 1902 Queen Anne derivation, two-story frame approx 45ft square, asymmetrical massing hinging about round corner turret, gabled+hipped roofs, shingles in upper turret level and front gable, windows grouped in sets of two/three forming horizontal bands. Photo viewed, partly tree-obscured: porch/balcony, grouped windows.
MATCH: Chosen 93d0f56d (score 11.1, dist 28.9m, area 213.7m2, bbox 14.0x15.6m vs 45ft square=13.7x13.7m plus turret/porch, west side S Marina = even 300, Overture height 5.57m). East candidate c6f02340 rejected wrong side of Marina. Dist exceeds 25m assumptive rule; dimension/side/height convergence, identity_held flagged prominently. Anchor = footprint ring vertex-mean (-112.46775500,34.53768680), never NRHP point [-112.46743679899998, 34.53792390500007].
Frame: u along front facade (W=14.02m), v depth (D=15.61m), front facade at +v, ANG=-90deg. Openings placed on modelled walls (porch/main-block walls inset from footprint bbox where noted), porches attached to those walls.
No procedural generator; explicit dimensions/features from evidence above. Unseen elevations follow documented rhythm; inference flagged in README."""
import math, sys
from pathlib import Path
REF="78003243"; NAME="Morrison House"; GERS="93d0f56d-74fe-4450-8f06-476a21793aad"
ANG=-90; EAVE=6.2; TOTAL=9.4; W=14.016; D=15.607
U0=-7.008; U1=7.008; V0=-7.804; V1=7.804
WALL=[0.9, 0.86, 0.79, 1]; ROOF=[0.3, 0.28, 0.27, 1]; ACCENT=[0.16, 0.2, 0.24, 1]; TEXTURE="clapboard"
ANCHOR=(-112.46775500,34.53768680)
FOOTPRINTS=[
 {'gersId': '93d0f56d-74fe-4450-8f06-476a21793aad', 'version': 2, 'outline': [[-112.4676717, 34.5377502], [-112.4678401, 34.5377486], [-112.4678383, 34.5376234], [-112.4676699, 34.537625], [-112.4676717, 34.5377502]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000f1304855ee1d5cc06f35a1ffd444414079509a17f11d5cc0223c35f2d44441403d940d10f11d5cc03c48f4d7d0444140b674bb4dee1d5cc0894160e5d0444140f1304855ee1d5cc06f35a1ffd4444140",-112.46775500,34.53768680)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing/roof
    # front east=+v, u=south; turret at front/north corner (u-low)
    s.walls(U0+2.5,U1,V0,V1-2.0,0,EAVE)
    s.roof_hip(U0+2.5,U1,V0,V1-2.0,EAVE,8.7,3.0,over=0.45)
    s.roof_gable(U0+5.2,U1,V0+3.0,V1-2.0,EAVE-0.3,TOTAL,axis='v',over=0.35)  # front gable, legible
    s.cyl(U0+2.1,V1-2.2,2.05,0,7.9,mat='wall',seg=12)  # round corner turret, shingled upper level
    s.cone(U0+2.1,V1-2.2,2.5,7.9,10.35,mat='roof',seg=12)
    s.box(U0+2.5,U1,V1-2.0,V1,0,0.4,mat='trim')
    # Stage 2: openings/features on modelled walls
    Fm=((U0+2.5,V1-2.0),(U1,V1-2.0))
    s.win(Fm,0.38,1.25,0.4,2.72,'door')
    # grouped windows in horizontal bands (sets of two/three)
    s.win(Fm,0.72,2.3,0.98,2.85); s.win(Fm,0.72,2.3,3.98,5.95)
    s.win(Fm,0.38,1.7,3.98,5.95)
    s.win(Fm,0.72,1.05,6.95,8.5)
    for t in (0.35,0.7):
        s.win(Rt,t,1.7,1.0,2.85); s.win(Rt,t,1.7,4.0,5.95)
    s.win(Bk,0.45,1.5,4.0,5.95); s.win(Bk,0.65,1.05,0.35,2.5,'door')
    s.win(((U0+0.3,V1-0.58),(U0+3.9,V1-0.58)),0.5,0.95,4.05,6.1)
    s.win(((U0+0.3,V1-0.58),(U0+3.9,V1-0.58)),0.5,0.9,6.6,7.75)
    # Stage 3: materials/refinement
    for u in (U0+4.8,U0+7.8,U0+10.8,U1-0.4):
        s.column(u,V1-0.28,0.4,3.32,0.12)
    s.box(U0+4.5,U1+0.12,V1-2.18,V1+0.12,3.32,3.56,mat='roof')
    s.rail(((U0+4.7,V1-0.15),(U1,V1-0.15)),0.4,1.2,n=10)
    s.band(U0+2.5,U1,V0,V1-2.0,5.95,6.2,mat='trim',off=0.08)
    s.steps(((U0,V1),(U1,V1)),0.45,w=2.1,top=0.4,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.2m/total 9.4m from nomination stories/form + photo proportion; Overture height not used as eave.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
