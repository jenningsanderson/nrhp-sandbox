#!/usr/bin/env python3
"""Holland House, 312 N Main St, Buffalo (93001185).
Evidence: nomination Section 7 + Photos 1,3,5,7 viewed. 1883 1.5-story
L-shaped red-brick (common bond) hall-parlor house, rectangular rear addition,
main side gable intersected by smaller front/rear gables, decorative shingles
in front gable end, boxed cornice/overhanging eaves, cedar shingle roof,
rowlock brick arches, two 1/1 windows flanking off-centre front entry,
1930s colonial-revival door + fanlight + gabled hood, south bay window
(3 windows, hipped cap) with round-headed 2/2 window above, south screened/
sun porch (shed roof), rear large gabled dormer (4 windows, 1956), north
shed dormer + 3 rowlock windows, red stucco over foundation (~1/4 facade).
Match: exact-named candidate 6293d94c 'Holland House' 12.3x10.0 m accepted
despite 45.6 m from NRHP point; nearer unnamed rectangles rejected on exact
name + dimension convergence (10 m facade, 12.3 m depth incl. rear addition)
-- NRHP point apparently ~50 m north of the house; flag for coordinator.
Local u east (front west u=-6.16), v north. Origin = footprint vertex-mean.
No arguments; writes candidate.gltf beside itself. No generator, no textures."""
FOOTPRINTS=[
 {'gersId': '6293d94c-8b65-4b9e-8c8a-0696320684be', 'version': 1, 'outline': [[-106.6993161, 44.3508719], [-106.6994705, 44.3508722], [-106.6994708, 44.3507817], [-106.6993164, 44.3507814], [-106.6993161, 44.3508719]]},
]
import math, sys
from pathlib import Path
REF="93001185"; NAME='Holland House'
GERS="6293d94c-8b65-4b9e-8c8a-0696320684be"
ANG=0.0; EAVE=3.6; TOTAL=7.4
WALL=[0.52, 0.35, 0.28, 1]; ROOF=[0.32, 0.26, 0.22, 1]  # desaturated local red brick (stage 5)

ACCENT=[0.85, 0.82, 0.75, 1]; TEXTURE="brick"
ANCHOR=(-106.69939345, 44.3508268)
WKB="010300000001000000050000003ec45098c1ac5ac0eecad35ee92c46401381ea1fc4ac5ac0ac095861e92c464072a02c21c4ac5ac084c42c6ae62c46409de39299c1ac5ac0c685a867e62c46403ec45098c1ac5ac0eecad35ee92c4640"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)

def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4)
    # Stage 5 (judge fixes, regression-checked vs stage 3): south bay
    # projected properly (1.35 m, angled sides, three tall windows, boxed
    # cornice, low hipped cap) with a true round-headed window centred
    # above it low in the south brick gable wall; rear dormer rebuilt as a
    # cream four-window gabled dormer with its own cheeks/roof; north
    # dormer changed to the documented shed form with paired windows;
    # off-centre front entry with fanlight/gabled hood verified; brick
    # desaturated, dark-red stucco foundation ~1/4 facade height, cream
    # rear addition lowered/subordinate. Bay/sun-porch protrude beyond the
    # simplified Overture rectangle (footprintProblem, see README).
    s.walls(-6.16,1.5,-5,5,0,3.6)                        # main brick block
    s.roof_gable(-6.16,1.5,-5,5,3.6,7.4,axis="v",over=0.4)
    s.walls(-6.16,-2.3,-2.2,2.2,0,3.6)                   # front cross-gable projection
    s.roof_gable(-6.5,-2.0,-2.2,2.2,3.6,6.5,axis="u",over=0.25,gable="accent")
    s.walls(1.5,6.16,-4,4,0,3.0,mat="accent")             # rear frame addition, subordinate
    s.roof_gable(1.5,6.16,-4,4,3.0,5.2,axis="v",over=0.3)
    s.prism([(-4.7,-5),(-0.3,-5),(-0.8,-6.35),(-4.2,-6.35)],0.55,3.05,mat="wall")  # south bay, projected
    s.box(-4.85,-0.15,-6.5,-4.95,3.05,3.28,"trim")        # bay boxed cornice
    s.roof_hip(-4.7,-0.3,-6.35,-4.9,3.28,3.95,inset=0.85,over=0.12)  # low hipped bay cap
    s.walls(1.8,6.0,-5.6,-4.0,0.3,2.7,mat="accent")       # south sun porch
    s.roof_shed_v(1.8,6.0,-5.6,-4.0,2.7,3.3,over=0.2)
    # rear four-window gabled dormer (cream cheeks, own roof)
    s.walls(4.4,6.25,-2.1,2.1,3.15,4.75,mat="accent")
    s.roof_gable(4.4,6.45,-2.1,2.1,4.75,5.65,axis="u",over=0.15,gable="accent")
    # north shed dormer (documented form, paired windows below)
    s.walls(-2.3,0.1,4.35,5.35,3.65,5.0,mat="accent")
    s.roof_shed_v(-2.3,0.1,4.35,5.35,5.35,5.02,over=0.15)
    # openings: front (off-centre entry), bay, round-headed, north, rear
    front=((-6.16,-5),(-6.16,5))
    s.win(front,0.555,1.15,0.35,2.6,"door")               # colonial-revival door, off-centre
    s.win(front,0.555,1.0,2.65,3.2,"arch",mat="trim")     # fanlight
    for v in (-2.9,3.55): s.win(front,(v+5)/10,1.05,1.15,3.0,mat="roof")  # flanking 1/1 windows
    s.box(-6.24,-6.14,-1.7,1.7,3.65,5.3,"accent")         # decorative shingle gable panel
    s.win(((-6.3,-5),(-6.3,5)),0.5,0.95,4.0,5.75,mat="roof")         # front-gable window in shingle panel
    bay=((-4.2,-6.35),(-0.8,-6.35))
    for t in (0.2,0.5,0.8):
        s.win(bay,t,0.85,1.0,2.9,mat="roof")                         # three tall bay windows
    s.win(((-4.7,-5),(-4.2,-6.35)),0.5,0.6,1.1,2.85,mat="roof")     # bay side windows
    s.win(((-0.8,-6.35),(-0.3,-5)),0.5,0.6,1.1,2.85,mat="roof")
    s.win(((-6.16,-5),(1.5,-5)),0.478,1.0,3.6,5.2,"arch",mat="roof")  # round-headed window centred over bay
    north=((1.5,5),(-6.16,5))
    for t in (0.25,0.5,0.75): s.win(north,t,1.0,1.15,3.0,mat="roof")  # north rowlock windows
    for u in (-3.0,-1.7): s.win(north,(1.5-u)/7.66,0.8,3.95,5.35,mat="roof")  # north upper pair
    s.win(((-2.3,5.35),(0.1,5.35)),0.3,0.75,3.9,4.9,mat="roof")     # shed dormer paired windows
    s.win(((-2.3,5.35),(0.1,5.35)),0.7,0.75,3.9,4.9,mat="roof")
    rear=((6.16,-4),(6.16,4))
    for t in (0.3,0.7): s.win(rear,t,1.0,1.1,2.7,mat="roof")
    dorm=((6.25,-2.1),(6.25,2.1))
    for t in (0.16,0.39,0.61,0.84): s.win(dorm,t,0.7,3.45,4.6,mat="roof")  # four dormer windows, regular
    porch=((1.8,-5.6),(6.0,-5.6))
    for t in (0.25,0.55,0.85): s.win(porch,t,1.15,0.8,2.45,mat="roof")  # sun-porch glass
    s.win(porch,0.08,0.95,0.35,2.4,"door")
    # refinement: stucco foundation, rowlock arches, hood, cornice, chimney
    s.band(-6.16,1.5,-5,5,0,0.9,mat="roof",off=0.07)      # dark-red stucco foundation, 1/4 facade
    s.box(-7.05,-6.1,-0.6,1.7,3.05,3.22,"trim")           # gabled hood over stoop (off-centre)
    s.pyramid(-6.6,0.55,0.55,1.15,3.22,3.85,mat="roof")
    for v in (-0.45,1.55): s.column(-6.95,v,0.35,3.05,r=0.08)
    s.band(-6.16,1.5,-5,5,3.42,3.62,mat="trim",off=0.14)  # boxed cornice
    s.chimney(0.6,2.6,5.6,7.7,w=0.65)                     # brick chimney
    s.steps(front,0.555,w=1.7,top=0.35,n=2)
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Heights from nomination proportions/photos and Overture height where present; see README.")
if __name__=="__main__":
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=3,wall_color_from_stage=3,
        extras={"held":True,"stage":5,"status":"pending-rejudge","heldReason":'stage-5 fix pending rejudge; exact-named footprint 45.6m from NRHP point accepted over nearer unnamed candidates, anchor unverified'}))
