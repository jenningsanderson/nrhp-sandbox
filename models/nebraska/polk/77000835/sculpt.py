#!/usr/bin/env python3
"""Mickey, Gov. John Hopwood, House (77000835), State St., Osceola.
Evidence: Section 7 + Photos 1-2 viewed (NE facade; SE facade). Ca.1884 2.5-story frame house, main tee-shaped portion with moderately pitched gable roof and Victorian cresting, rear (south) 1.5-story extension with hipped roof giving cross plan, two one-story lean-to enclosed porches flanking rear extension, ell-shaped porch at main entrance facades, light gray asbestos siding over original wood, three fireplaces (two chimneys visible in photos). Museum grounds contain many moved-in buildings, complicating identity.
MATCH: Nearest candidate (39.4m2, h1.93m, dist 5.0m, score 35.0) explicitly REJECTED as shed/outbuilding, far too small/low for 2.5-story 14-room house. Chosen 148.7m2 rectangle dist 10.7m score 29.3 as nearest defensible house-sized footprint (assumptive, identity_held): a near-identical 148.6m2 footprint 19.4m away to the north is a plausible alternative (museum complex; a secondary web coordinate falls nearer it), so identity must be verified by judge/coordinator before publishing as confirmed. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 13.4m at 0.8deg, v depth 11.0m.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="77000835"; NAME="Mickey, Gov. John Hopwood, House"; GERS="87f389dd-6db6-4098-841c-45593228674a"
ANG=0.8; EAVE=6.4; TOTAL=9.0; W=13.4; D=11.0
WALL=[0.78, 0.79, 0.77, 1]; ROOF=[0.3, 0.3, 0.32, 1]; ACCENT=[0.22, 0.24, 0.27, 1]; TEXTURE="clapboard"
ANCHOR=(-97.54801970,41.16977010)
FOOTPRINTS=[
 {'gersId': '87f389dd-6db6-4098-841c-45593228674a', 'version': 2, 'outline': [[-97.5481007, 41.1698191], [-97.5480988, 41.1697194], [-97.5479387, 41.1697211], [-97.5479406, 41.1698208], [-97.5481007, 41.1698191]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000008b5af514146358c03a5edca1bc954440853efd0c146358c0953f845db99544409e2d7b6d116358c077f8c66bb9954440a4497375116358c01c171fb0bc9544408b5af514146358c03a5edca1bc954440",-97.54801970,41.16977010)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,-D2),(W2,D2))
Nn=((-W2,D2),(W2,D2)); Ss=((W2,-D2),(-W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing (main block, rear hip wing, lean-tos)
    s.walls(-W2,5.5,-0.5,4.3,0,EAVE)
    s.roof_gable(-W2,5.5,-0.5,4.3,EAVE,TOTAL,axis='u',over=0.35)
    s.walls(-2.2,2.2,-D2,-0.5,0,4.2)
    s.roof_hip(-2.2,2.2,-D2,-0.5,4.2,6.1,inset=1.6,over=0.3)
    s.walls(-W2,-2.2,-D2,-0.5,0,3.0,sides='SW')
    s.walls(2.2,5.5,-D2,-0.5,0,3.0,sides='SE')
    s.roof_shed_v(-W2,-2.2,-D2,-0.5,2.7,3.4,over=0.2)
    s.roof_shed_v(2.2,5.5,-D2,-0.5,2.7,3.4,over=0.2)
    # Stage 2: openings/features
    Nseg=((-W2,4.3),(5.5,4.3)); Eseg=((5.5,4.3),(5.5,-0.5)); Wseg=((-W2,-0.5),(-W2,4.3))
    for t in (0.14,0.36,0.62,0.86):
        s.win(Nseg,t,0.95,1.0,2.7); s.win(Nseg,t,0.95,3.9,5.9)
    s.win(Nseg,0.5,1.15,0.15,2.85,'door')
    for t in (0.3,0.7):
        s.win(Eseg,t,0.95,1.0,2.7); s.win(Eseg,t,0.95,3.9,5.9)
        s.win(Wseg,t,0.95,1.0,2.7); s.win(Wseg,t,0.95,3.9,5.9)
    for t in (0.3,0.7): s.win(((-2.2,-D2),(2.2,-D2)),t,0.9,1.0,2.6)
    for seg in (((-W2,-D2),(-2.2,-D2)),((2.2,-D2),(5.5,-D2))):
        s.win(seg,0.5,1.3,0.9,2.5)
    # Stage 3: materials/refinement (ell porch north+east, chimneys, cresting)
    s.box(-W2,6.7,4.3,D2,0,0.35,mat='trim')
    s.roof_shed_v(-W2,6.7,4.3,D2,3.55,3.15,over=0.15)
    s.box(5.5,6.7,-0.5,4.3,0,0.35,mat='trim')
    s.roof_shed_u(5.5,6.7,-0.5,4.3,3.15,3.55,over=0.15)
    for u in (-6.2,-3.5,-0.8,1.9,4.6,6.4): s.column(u,5.3,0.35,3.15,0.09,mat='trim')
    for v in (0.2,2.2,4.0): s.column(6.5,v,0.35,3.15,0.09,mat='trim')
    s.chimney(-3.6,1.9,7.6,9.7,0.75,mat='accent'); s.chimney(2.4,1.9,7.6,9.7,0.75,mat='accent')
    s.box(-W2+0.3,5.2,1.84,1.96,TOTAL,TOTAL+0.18,mat='accent')  # roof cresting
    s.steps(Nseg,0.5,w=2.0,top=0.35,n=2)
    # Stage 5 fix (judge): tee cross-gable articulation + gable-end attic windows
    # visible in Photos 1-2. Identity vs northern twin footprint remains
    # unresolved/identity_held -- geometry cannot settle it (see README).
    s.roof_gable(1.5,5.5,-0.5,4.3,EAVE,TOTAL-0.2,axis='v',over=0.3)
    s.win(Nseg,0.836,0.8,6.9,8.1)   # cross-gable attic window, north
    s.win(Eseg,0.5,0.8,6.9,8.1)     # east gable-end attic window
    s.win(Wseg,0.5,0.8,6.9,8.1)     # west gable-end attic window
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.4m/ridge 9.0m from 2.5-story form + photo proportion; Overture height 5.97m treated as eave-ish ML estimate.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
