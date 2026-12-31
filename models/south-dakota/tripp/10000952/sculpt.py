#!/usr/bin/env python3
"""Wewela Hall (10000952), tripp County, South Dakota. Nomination Section 7 read + photos viewed 2026-12-31 (NPS cache). 1926 one-story tin-clad false-front hall: semi-circular-centred parapet, centred gabled entry addition, arch roof (steel over tin), stamped tin siding, 6/6 windows flanking entry, 3 windows one long side, shed kitchen + basement-access additions on other long side, stage at rear. Photos PDF is 1.9KB placeholder; exterior photos embedded in Text PDF viewed. MATCH: top candidate 27348aed (66m2 square) rejected; candidate #1 78cfa32b (15.3x9.1m, 131m2) matches hall dimensions in photos/sketch but long axis E-W vs nomination north facade/N-S axis - modelled to footprint with false front west, additions south, compass discrepancy flagged. Held. No Mapillary used. Stage-5 fix round; candidate = stage 5, quality pending re-judge."""
FOOTPRINTS=[
 {'gersId': '78cfa32b-e4dd-46e5-a286-e7b6bf6aa8c2', 'version': 4, 'outline': [[-99.7844442, 43.0143603], [-99.7842593, 43.0143563], [-99.7842561, 43.0144347], [-99.784441, 43.0144387], [-99.7844442, 43.0143603]]},
]
import math, sys
from pathlib import Path
REF='10000952'; NAME='Wewela Hall'
GERS='78cfa32b-e4dd-46e5-a286-e7b6bf6aa8c2'
ANG=0; EAVE=3.7; TOTAL=5.6
WALL=[0.58, 0.54, 0.5, 1]; ROOF=[0.62, 0.63, 0.64, 1]; ACCENT=[0.18, 0.17, 0.16, 1]; TEXTURE='stucco'
ANCHOR=(-99.78435015, 43.0143975)
WKB='010300000001000000050000005c22725534f258c02d6eed8ed68145405e45eb4d31f258c0ec7e5f6dd6814540104c7f4031f258c0bb360affd88145400f29064834f258c0fc259820d98145405c22725534f258c02d6eed8ed6814540'
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)

def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4); s.B.c=s.T(0,0)
    # Stage 1 massing: hall long E-W in footprint, false front west (see README compass note)
    s.prism([(-6.2,-4.35),(7.45,-4.35),(7.45,4.35),(-6.2,4.35)],0,EAVE,mat="wall")
    s.prism([(-7.55,-1.7),(-6.2,-1.7),(-6.2,1.7),(-7.55,1.7)],0,2.9,mat="wall")       # entry addition W
    s.roof_gable(-7.55,-6.2,-1.7,1.7,2.9,3.85,axis="u",over=0.25)
    # Smooth arch roof (steel over tin), slight eave overhangs, end caps.
    def arch_h(v): return 3.82+1.78*math.cos(math.pi*v/10.4)
    for i in range(18):
        v0=-4.65+9.3*i/18; v1=-4.65+9.3*(i+1)/18
        s.B.g.quad("roof",P(s.T(-6.35,v0),arch_h(v0)),P(s.T(7.6,v0),arch_h(v0)),
                   P(s.T(7.6,v1),arch_h(v1)),P(s.T(-6.35,v1),arch_h(v1)))
    for u in (-6.35,7.6):  # arch end caps above false front / rear wall
        for i in range(18):
            v0=-4.5+9.0*i/18; v1=-4.5+9.0*(i+1)/18
            s.B.g.triangle("wall",P(s.T(u,0),EAVE),P(s.T(u,v0),arch_h(v0)),P(s.T(u,v1),arch_h(v1)))
    s.prism([(3.6,-6.15),(7.45,-6.15),(7.45,-4.35),(3.6,-4.35)],0,2.85,mat="wall")    # kitchen shed S-east
    s.roof_shed_v(3.6,7.45,-6.15,-4.35,2.75,3.35,over=0.2)
    s.prism([(-0.6,-5.75),(1.4,-5.75),(1.4,-4.35),(-0.6,-4.35)],0,2.5,mat="wall")     # basement access S-centre
    s.roof_shed_v(-0.6,1.4,-5.75,-4.35,2.4,3.0,over=0.2)
    # Stage 2 openings/features
    W=((-6.2,4.35),(-6.2,-4.35))
    for t in (0.14,0.86): s.win(W,t,1.0,1.25,2.95,"rect")                              # flanking entry 6/6
    s.win(((-7.55,1.7),(-7.55,-1.7)),0.36,0.68,1.45,2.6,"rect")                       # entry paired four-pane
    s.win(((-7.55,1.7),(-7.55,-1.7)),0.64,0.68,1.45,2.6,"rect")                       # (nomination north; door S=model east, N side blank)
    s.win(((-7.55,-1.7),(-6.2,-1.7)),0.5,1.05,0.25,2.5,"door")                        # entry door S side
    N=((-6.2,4.35),(7.45,4.35))  # nomination west elevation (model north)
    for tt in (0.38,0.62,0.86): s.win(N,tt,1.0,1.25,2.95,"rect")                       # three windows
    s.box(-5.95,-5.05,4.3,4.5,1.25,2.95,"accent")                                      # 4th tin-covered, SW-corner end
    S=((7.45,-4.35),(-6.2,-4.35))
    s.win(((7.45,4.35),(7.45,-4.35)),0.88,1.05,0.35,2.55,"door")                      # rear door SE
    for tt in (0.3,0.7): s.win(((7.45,-6.15),(3.6,-6.15)),tt,0.85,1.15,2.45,"rect")    # kitchen windows (nom. east)
    s.win(((3.6,-4.35),(3.6,-6.15)),0.5,0.95,0.25,2.35,"door")                        # kitchen door (nom. north)
    s.win(((-0.6,-4.35),(-0.6,-5.75)),0.5,0.95,0.25,2.3,"door")                       # basement door (nom. north)
    for tt in (0.3,0.72): s.win(S,tt,1.0,1.25,2.95,"rect")                             # nom. east elev. two 6/6 (model south, clear of additions)
    # Stage 3 refinement: false-front parapet (stepped semi-circle), tin bands, steps
    # False-front parapet: semi-circular centre, horizontal ends (smooth
    # extruded profile, not stepped boxes).
    prof=[(-4.45,EAVE),(-4.45,4.55)]
    for i in range(17):
        v=-2.3+4.6*i/16; prof.append((v,4.55+1.08*math.sqrt(max(0.0,1-(v/2.3)**2))))
    prof += [(4.45,4.55),(4.45,EAVE)]
    for i in range(len(prof)):
        v0,h0=prof[i]; v1,h1=prof[(i+1)%len(prof)]
        s.B.g.quad("wall",P(s.T(-6.48,v0),h0),P(s.T(-6.48,v1),h1),P(s.T(-6.15,v1),h1),P(s.T(-6.15,v0),h0))
    for u in (-6.48,-6.15):
        for i in range(1,len(prof)-1):
            s.B.g.triangle("wall",P(s.T(u,0),EAVE),P(s.T(u,prof[i][0]),prof[i][1]),
                           P(s.T(u,prof[i+1][0]),prof[i+1][1]))
    for z in (0.95,1.9,2.85): s.band(-6.2,7.45,-4.35,4.35,z,z+0.09,mat="accent",off=0.04)  # tin sheet seams
    s.band(-6.2,7.45,-4.35,4.35,0,0.45,mat="trim",off=0.05)                           # concrete foundation
    s.steps(((-7.55,-1.7),(-6.2,-1.7)),0.5,w=1.6,top=0.35,n=3)
    s.box(7.45,8.15,-4.5,-3.55,0,0.55,"trim")                                          # rear stair approx
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Heights photo-estimated (see README); stage-5 fix round applied; quality pending independent re-judge.")
if __name__=="__main__":
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=5,extras={"held":True,"stage":5,"heldReason":'stage-5 fix: smooth semi-circular parapet + smooth arch roof, entry paired four-pane/door/blank side per Section 7 (compass-mapped), additions on model-south with kitchen/basement doors and west-elevation 3+tin-covered windows corrected; orientation/identity still unverified, quality pending re-judge',"footprintProblem":'wrong-shape'}))
