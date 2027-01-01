#!/usr/bin/env python3
"""Cartecay Methodist Church and Cemetery (01000383), Jct. of Roy Rd and GA 52, Ellijay.
Evidence: 1859 wood-frame front-gabled meetinghouse, novelty/drop-board siding, tin roof, fieldstone pier foundation, boxed eaves with gable returns and wide frieze, front (NW) facade two symmetrically placed four-panel doors, rectangular gable vent, no front windows, four evenly spaced 6/6 windows each side, rear gable vent; 1948 lower narrower rear gable addition + late-1950s/early-60s single-room rear addition offset south. Photo 1 viewed (front+north side, cemetery).
MATCH: score 33.6, nearest 6.4m, area 203.3m2, margin 15.7 over named modern Cartecay United Methodist Church (1214.7m2 at 62.2m, explicitly rejected as the later church). 10.4x20.4m rectangle = church + rear additions at Roy Rd/GA 52 junction; assumptive nearest<=25m, identity_held. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 50deg, main rect U-5.2..5.2 x V-10.2..10.2 m about anchor.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="01000383"; NAME="Cartecay Methodist Church and Cemetery"; GERS="c85a8664-87ea-48c0-94fb-1feb8a04d610"
ANG=50; EAVE=3.7; TOTAL=7.0
U0,U1,V0,V1=-5.2,5.2,-10.2,10.2
WALL=[0.88, 0.86, 0.8, 1]; ROOF=[0.55, 0.57, 0.58, 1]; ACCENT=[0.25, 0.24, 0.22, 1]; TEXTURE="clapboard"
ANCHOR=(-84.38962760,34.64430695)
FOOTPRINTS=[
 {'gersId': 'c85a8664-87ea-48c0-94fb-1feb8a04d610', 'version': 2, 'outline': [[-84.3896787, 34.6443998], [-84.3897483, 34.6443298], [-84.3895765, 34.6442141], [-84.3895069, 34.6442841], [-84.3896787, 34.6443998]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000a91cee7ef01855c0444651b17b524140fb8adaa2f11855c04b6b1d667952414092b245d2ee1855c0a08f8d9b755241403f4459aeed1855c0996ac1e677524140a91cee7ef01855c0444651b17b524140",-84.38962760,34.64430695)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    # original 1859 block, front gable at +v (NW)
    s.walls(-5.2,5.2,-1.5,10.2,0,EAVE)
    s.roof_gable(-5.2,5.2,-1.5,10.2,EAVE,TOTAL,axis='v',over=0.35)
    # 1948 rear addition, lower and narrower
    s.walls(-4.4,4.4,-7.5,-1.5,0,3.0)
    s.roof_gable(-4.4,4.4,-7.5,-1.5,3.0,5.2,axis='v',over=0.3)
    # late-1950s rear room, offset south (-u side)
    s.walls(-5.0,2.5,-10.2,-7.5,0,2.8)
    s.roof_gable(-5.0,2.5,-10.2,-7.5,2.8,4.6,axis='v',over=0.25)
    # Stage 2: openings/features
    for t in (0.28,0.72): s.win(F,t,1.15,0.25,2.75,'door')  # twin front doors
    for t in (0.18,0.42,0.66,0.90):
        v=-1.5+11.7*t
        s.win(((-5.2,v-0.01),(-5.2,v+0.01)),0.5,0.01,1.2,2.9) if False else None
    LF=((-5.2,-1.5),(-5.2,10.2)); RT=((5.2,10.2),(5.2,-1.5))
    for t in (0.16,0.40,0.64,0.88):
        s.win(LF,t,0.95,1.25,2.95); s.win(RT,t,0.95,1.25,2.95)
    s.win(((-4.4,-7.5),(-4.4,-1.5)),0.5,0.8,1.2,2.5)
    s.win(((4.4,-1.5),(4.4,-7.5)),0.5,0.8,1.2,2.5)
    s.win(((4.4,-7.5),(4.4,-1.5)),0.85,0.95,0.2,2.3,'door')
    # Stage 3: materials/refinement
    s.win(F,0.5,0.8,5.0,5.9)  # rectangular front gable vent
    s.band(-5.2,5.2,-1.5,10.2,3.25,3.72,mat='trim',off=0.14)  # stage-5 wide frieze/boxed eave, legible
    for u in (-5.2,5.2):  # gable returns at front corners
        s.box(u-0.18,u+0.18,9.4,10.35,3.25,3.72,mat='trim')
    s.box(-5.35,5.35,10.05,10.35,3.25,3.72,mat='trim')  # front frieze return
    for u in (-4.6,4.6):  # fieldstone piers, enlarged
        for v in (-8.5,-3,3,9): s.box(u-0.5,u+0.5,v-0.5,v+0.5,0,0.7,mat='accent')
    s.steps(F,0.28,w=1.6,top=0.35,n=2); s.steps(F,0.72,w=1.6,top=0.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.7m/total 7.0m from nomination stories/form + photo proportion; Overture height 3.6406121253967285 checked.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
