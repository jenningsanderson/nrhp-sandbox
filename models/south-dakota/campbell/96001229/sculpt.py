#!/usr/bin/env python3
"""Pollock Depot, Pollock (96001229). Soo Line Class Two depot 1901, plan 3104, 24x80 ft wood frame: two-story west section (side gable, bracketed eaves, north bay window, 4/4 windows) + one-story east freight section (gable, panel freight doors N/S, brackets), lap siding, steel roof (1995). No generic generator, no photo textures, no Mapillary needed. Held pending re-judge after stage-5 fix."""
FOOTPRINTS=[
 {'gersId': '5bc5b1f0-8c88-4b82-b6b7-5ed7517a276c', 'version': 4, 'outline': [[-100.285703, 45.89771], [-100.285366, 45.897713], [-100.285368, 45.897795], [-100.285704, 45.897792], [-100.285703, 45.89771]]},
]
import math, sys
from pathlib import Path
REF="96001229"; NAME="Pollock Depot"
GERS="5bc5b1f0-8c88-4b82-b6b7-5ed7517a276c"
ANG=0; EAVE=6.2; TOTAL=8.6
WALL=[0.45, 0.34, 0.24, 1]; ROOF=[0.55, 0.57, 0.58, 1]; ACCENT=[0.18, 0.16, 0.14, 1]; TEXTURE="clapboard"
ANCHOR=(-100.28553525, 45.8977525)
WKB="010300000001000000050000009f573cf5481259c065a54929e8f24640fb58c16f431259c0d7187442e8f24640ccd42478431259c094c151f2eaf2464087156ef9481259c0234e27d9eaf246409f573cf5481259c065a54929e8f24640"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)

def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4); s.B.c=s.T(0,0)
    # Footprint x -13..13.1 (E-W), y -4.7..4.7. Two-story west, freight east.
    s.prism([(-13.0,-3.65),(-3.5,-3.65),(-3.5,3.65),(-13.0,3.65)],0,EAVE,mat="wall")
    s.roof_gable(-13.0,-3.5,-3.65,3.65,EAVE,TOTAL,axis="u",over=0.45)
    s.prism([(-3.5,-3.65),(12.2,-3.65),(12.2,3.65),(-3.5,3.65)],0,3.6,mat="wall")
    s.roof_gable(-3.5,12.2,-3.65,3.65,3.6,5.3,axis="u",over=0.45)
    N=((-13.0,3.65),(-3.5,3.65)); S=((-3.5,-3.65),(-13.0,-3.65))
    for t in (0.22,0.5,0.78):
        s.win(N,t,1.0,4.0,5.7,"rect"); s.win(S,t,1.0,4.0,5.7,"rect")  # 2nd-floor 4/4
    # North bay: true projection (1.1 m), 3 front 4/4 windows, six-light
    # side windows, bracketed eave cap (four brackets per Section 7)
    s.box(-9.7,-6.7,3.65,4.75,0.55,3.35,"wall")
    s.box(-9.7,-6.7,3.65,4.75,0,0.55,"trim")  # bay base
    for x in (-9.15,-8.2,-7.25):
        s.win(((x-0.36,4.75),(x+0.36,4.75)),0.5,0.72,1.05,2.95,"rect")
    s.win(((-9.7,3.75),(-9.7,4.65)),0.5,0.62,1.05,2.95,"rect")  # six-light sides
    s.win(((-6.7,4.65),(-6.7,3.75)),0.5,0.62,1.05,2.95,"rect")
    s.box(-9.92,-6.48,3.55,4.97,3.35,3.58,"roof")  # bracketed bay eave
    s.brackets(((-9.7,4.82),(-6.7,4.82)),3.35,n=4)
    # North first floor: entrance + 4/4 window WEST of the bay, none east
    s.win(N,0.115,1.0,0.1,2.6,"door"); s.win(N,0.255,1.0,1.1,2.9,"rect")
    s.win(S,0.25,1.0,0.1,2.6,"door"); s.win(S,0.62,1.0,1.1,2.9,"rect")
    W=((-13.0,3.65),(-13.0,-3.65))
    for t in (0.3,0.7):
        s.win(W,t,1.0,4.0,5.7,"rect"); s.win(W,t,1.0,1.1,2.9,"rect")  # west gable end
    NF=((-3.5,3.65),(12.2,3.65)); SF=((12.2,-3.65),(-3.5,-3.65))
    for seg in (NF,SF):  # panel freight doors with transoms, centred
        s.win(seg,0.5,2.4,0.1,2.75,"door"); s.win(seg,0.5,2.4,2.85,3.25,"rect")
    s.win(NF,0.15,1.0,1.2,2.8,"rect"); s.win(SF,0.85,1.0,1.2,2.8,"rect")
    E=((12.2,-3.65),(12.2,3.65))
    s.win(E,0.35,0.8,1.6,2.7,"rect"); s.win(E,0.65,0.8,1.6,2.7,"rect")  # east small windows
    s.chimney(-8.2,0,7.6,8.9,w=0.45,mat="accent")  # small ridge chimney
    s.box(-13.2,12.4,3.70,4.95,0,0.35,"trim")   # north platform (full length/depth)
    s.band(-13.0,-3.5,-3.65,3.65,0,0.45,mat="trim",off=0.04)
    s.band(-3.5,12.2,-3.65,3.65,0,0.45,mat="trim",off=0.04)  # concrete foundation
    # Eave brackets: two-story N+S, freight seven per side (Section 7)
    s.brackets(((-13.0,3.82),(-3.5,3.82)),EAVE,n=10)
    s.brackets(((-13.0,-3.82),(-3.5,-3.82)),EAVE,n=10)
    s.brackets(((-3.5,3.82),(12.2,3.82)),3.6,n=7)
    s.brackets(((-3.5,-3.82),(12.2,-3.82)),3.6,n=7)
    for z in (1.6,3.2,4.8):
        s.band(-13.0,-3.5,-3.65,3.65,z,z+0.09,mat="accent",off=0.03)  # lap-siding shadow lines
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Heights photo-estimated (see README); held pending re-judge after stage-5 fix.")
if __name__=="__main__":
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=5,
        extras={"held":True,"stage":5,"footprintProblem":'too-big',
                "heldReason":'held pending re-judge after stage-5 bay/bracket fix; stage-3 mean 3.40; footprint slightly too-big'}))
