#!/usr/bin/env python3
"""Chicago, Rock Island and Pacific Railroad: Stuart Passenger Station, Front St. Stuart (80001428). Evidence: 1868-69, long one-storey side-gable, heavy wood frame on limestone foundation, brick veneer; segmental-arched openings with brick hoods, limestone keystones/imposts/sills; rooms E-W baggage, men's waiting, ticket office, ladies' waiting; ticket office marked trackside by projecting polygonal bay. Photo viewed: dark brick long block, steep side gable, two chimneys, arched openings. Match: Index match retained (24.7 m, assumptive): 30.4x6.7 m rectangle is the long narrow station; polygonal bay not in ML outline, modelled protruding trackside (south). Anchor = footprint ring vertex-mean, unverified. Stage-5 fix per independent JUDGE.md (2026-12-31); held pending re-judge. No arguments; writes candidate.gltf beside itself. No generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': 'c4def7bb-9394-46be-9f3c-08cdc658ceb8', 'version': 4, 'outline': [[-94.315256, 41.503043], [-94.315621, 41.503044], [-94.315621, 41.502984], [-94.315257, 41.502983], [-94.315256, 41.503043]]},
]
import math, sys
from pathlib import Path
REF="80001428"; NAME='Chicago, Rock Island and Pacific Railroad: Stuart Passenger Station'; GERS="c4def7bb-9394-46be-9f3c-08cdc658ceb8"
ANG=0; EAVE=3.7; TOTAL=5.7
WALL=[0.48, 0.27, 0.2, 1]; ROOF=[0.32, 0.29, 0.27, 1]; ACCENT=[0.18, 0.2, 0.22, 1]; TEXTURE="brick"
ANCHOR=(-94.31543875, 41.5030135)
WKB="010300000001000000050000008a7780272d9457c0a9bd88b663c04440923b6c22339457c07a39ecbe63c04440923b6c22339457c0a4349bc761c044407235b22b2d9457c0d4b837bf61c044408a7780272d9457c0a9bd88b663c04440"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)

def massing(s):
    s.walls(-15.2,15.2,-3.35,3.35,0,EAVE)
    s.roof_gable(-15.2,15.2,-3.35,3.35,EAVE,TOTAL,axis="u",over=0.45)
    s.prism([(-2.2,-3.35),(2.2,-3.35),(1.4,-4.6),(-1.4,-4.6)],0,3.5,mat="wall")  # polygonal ticket bay, trackside
    # stage-5: low polygonal bay roof (judge: flat cap) + limestone cornice band;
    # oversize platform slab removed (judge: dominated trackside elevation)
    s.prism([(-2.3,-3.32),(2.3,-3.32),(1.5,-4.7),(-1.5,-4.7)],3.32,3.52,mat="trim")
    _bay=[(-2.5,-3.25),(2.5,-3.25),(1.65,-4.9),(-1.65,-4.9)]
    for _i in range(4):
        s.B.g.triangle("roof",P(s.T(*_bay[_i]),3.52),P(s.T(*_bay[(_i+1)%4]),3.52),P(s.T(0,-3.85),4.35))
def openings(s):
    S=((-15.2,-3.35),(15.2,-3.35)); N=((15.2,3.35),(-15.2,3.35))
    for u in (-12.5,-9.5,-6.0,6.0,9.5,12.5):
        s.win(S,(u+15.2)/30.4,1.05,1.0,2.9,kind="arch")
    for u in (-13.8,-4.2,4.2,13.8):
        s.win(S,(u+15.2)/30.4,1.15,0.35,2.9,kind="door")
    for u in (-11,-7,-3,3,7,11):
        s.win(N,(15.2-u)/30.4,1.05,1.0,2.9,kind="arch")
    s.win(N,(15.2+13.8)/30.4,1.15,0.35,2.9,kind="door")  # stage-5: north west-end door in photo (judge)
    s.win(((-2.2,-3.35),(-1.4,-4.6)),0.5,0.8,1.1,2.8,kind="arch")
    s.win(((1.4,-4.6),(2.2,-3.35)),0.5,0.8,1.1,2.8,kind="arch")
    s.win(((-1.4,-4.6),(1.4,-4.6)),0.5,1.2,1.1,2.8,kind="arch")
    for seg in (((15.2,-3.35),(15.2,3.35)),((-15.2,3.35),(-15.2,-3.35))):
        s.win(seg,0.5,1.0,1.1,2.8,kind="arch")  # stage-5: undocumented gable attic window removed (judge)
def refinement(s):
    s.band(-15.2,15.2,-3.35,3.35,0,0.55,mat="trim",off=0.09)  # limestone foundation
    s.band(-15.2,15.2,-3.35,3.35,3.35,3.7,off=0.1)
    s.prism([(-2.28,-3.32),(2.28,-3.32),(1.48,-4.68),(-1.48,-4.68)],0,0.55,mat="trim")  # bay limestone foundation
    s.chimney(-8.5,0,4.6,6.3,w=0.8); s.chimney(7.5,0,4.6,6.3,w=0.8)

def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4); s.B.c=s.T(0,0)
    massing(s); openings(s); refinement(s)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Stage-5 held pending re-judge; bay given low polygonal roof + limestone cornice/foundation, platform slab removed, north west-end door added, gable attic windows removed; bay/window counts still regularised from photos.')
if __name__=="__main__":
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=3,wall_color_from_stage=3,extras={"held":True,"stage":5,"status":"held-pending-rejudge"}))
