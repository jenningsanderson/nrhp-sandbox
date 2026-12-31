#!/usr/bin/env python3
"""Kojiro Yamato Store and Garage (100006354). NPS PDFs placeholder; state nomination PDF (DLNR) Section 7 + Photos 1-2 viewed. Frontage 12ft Waipio ext +44ft 2-story Main +42ft Garage =98ft vs footprint front 29.3m=96ft: identity confirmed. Shiplap false fronts, modillion cornice, totan awning/roofs, canted central entry, barn doors. Front v=-7 (Mamane), west u=-17.6."""
import math, sys
from pathlib import Path
REF = "100006354"; NAME = "Kojiro Yamato Store and Garage"
GERS = "d939cc55-9e6b-42e6-a03f-9f34fd911ebb"
FOOTPRINTS=[
 {'gersId': 'd939cc55-9e6b-42e6-a03f-9f34fd911ebb', 'version': 1, 'outline': [[-155.4651306, 20.0781318], [-155.4651763, 20.0780239], [-155.4649155, 20.0779265], [-155.464883, 20.0780034], [-155.4648698, 20.0780344], [-155.4651306, 20.0781318]]},
]
ANG = -21.5; EAVE = 4.2; TOTAL = 7.6
WALL = [0.87, 0.82, 0.70, 1]; ROOF = [0.52, 0.48, 0.42, 1]  # cream shiplap, weathered totan
ACCENT = [0.16, 0.22, 0.2, 1]; TEXTURE = "clapboard"
ANCHOR = (-155.46499504, 20.078024)
WKB = "01030000000100000006000000ce6b9159e26e63c012c7157200143440fa6b68b9e26e63c06fced25ff9133440e97c7896e06e63c0e3fdb8fdf2133440ec2e5052e06e63c010fae307f8133440bd7ca136e06e63c086f6fb0ffa133440ce6b9159e26e63c012c7157200143440"
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import (UVSculptor, footprint_from_wkb, uv_transform,
                        ModelSpec, write_model, Builder, install_panelization)
install_panelization(Builder, [True, 0.8])  # finer panels: openings read as rectangles
PTS = footprint_from_wkb(WKB, *ANCHOR)
T, _th = uv_transform(ANG)

def build():
    s = UVSculptor(PTS, T, _th); s.shed_v_step = 999  # continuous awning/roof planes, no sawtooth
    # Massing: three integrated sections along Mamane front (v=-7)
    s.walls(-17.6,-13.9,-7.0,5.9,0,4.2)          # Waipio Extension, 1 story, 12 ft
    s.walls(-13.9,-0.5,-7.0,5.9,0,7.0)           # Main Section, 2 stories, 44 ft
    s.walls(-0.5,11.7,-7.0,2.2,0,4.8)            # Garage, 42 ft, shallower plan
    s.walls(8.5,11.7,2.2,5.9,0,3.6)              # Light Testing Booth + understory, makai
    s.walls(-17.6,-13.9,-7.15,-6.85,4.2,4.75)  # matching false fronts (panelized walls)
    s.walls(-13.9,-0.5,-7.15,-6.85,7.0,7.6)
    s.walls(-0.5,11.7,-7.15,-6.85,4.8,5.35)
    s.roof_shed_v(-17.6,-13.9,-7.0,5.9,4.35,3.7,over=0.25)   # totan shed roofs
    s.roof_shed_v(-13.9,-0.5,-7.0,5.9,7.15,6.3,over=0.3)
    s.roof_hip(-0.5,11.7,-7.0,2.2,4.8,6.0,inset=3.5,over=0.25)  # garage hip roof (hip to street, behind false front)
    s.roof_shed_v(8.5,11.7,2.2,5.9,3.75,3.3,over=0.2)
    # ==OPENINGS==
    front=((-17.6,-7.0),(11.7,-7.0))
    def F(u,w,h0,h1,kind="rect"): s.win(front,(u+17.6)/29.3,w,h0,h1,kind)
    F(-16.6,0.9,0.1,2.6,"door"); F(-14.9,1.6,0.9,2.9)      # extension door + 1/1 windows
    for u in (-12.2,-9.6,-4.2,-1.8): F(u,1.9,0.7,3.1)      # main 3-over-3 bays
    # Canted central entry: dark recess panel, narrower door inside it, and
    # angled cheek panels framing the cant (judge stage-4 fix).
    F(-6.9,2.7,0.05,3.45)                                   # recess shadow panel
    F(-6.9,1.5,0.1,3.2,"door")                              # entry door within recess
    for su,sgn in ((-8.35,1),(-5.45,-1)):                   # canted cheeks, angled in plan
        cx,cy=s.T(su,-7.18)
        s.B.g.box("trim",[cx,1.72,-cy],[0.85,3.44,0.09],yaw=-s.yaw+sgn*0.7)
    for u in (-12.4,-9.2,-8.0,-5.6,-4.4,-1.6): F(u,0.95,4.6,6.5)  # 2nd-floor sash solo/pair/pair/solo
    F(0.6,1.0,0.1,2.7,"door")                               # recessed apartment doorway
    F(5.05,3.3,0.1,3.6)                                     # sliding barn doors: wide leaf
    F(7.95,2.1,0.1,3.6)                                     # narrow leaf (unequal, per Section 7)
    s.box(6.62,6.78,-7.22,-7.05,0.1,3.6,"trim")             # meeting stile
    s.box(3.3,9.1,-7.24,-7.06,3.68,3.86,"trim")             # sliding track above
    back=((11.7,5.9),(-17.6,5.9))
    for u in (-15.0,-11.0,-7.0,-3.0):
        s.win(back,(11.7-u)/29.3,1.2,1.4,3.2)
    s.win(back,(11.7+7.0)/29.3,1.2,4.6,6.4)
    # ==MATERIALS==
    s.roof_shed_v(-17.6,11.7,-8.6,-7.0,3.35,3.95,over=0.05)  # totan pedestrian awning, one continuous plane, lifted clear of bays
    # Modillion brackets at each section's own false-front cornice, proud of the front plane
    s.brackets(((-17.6,-7.22),(-13.9,-7.22)),4.62,n=4)       # Extension parapet 4.75
    s.brackets(((-13.9,-7.22),(-0.5,-7.22)),7.47,n=14)       # Main cornice, just below 7.6
    s.brackets(((-0.5,-7.22),(11.7,-7.22)),5.22,n=12)        # Garage parapet 5.35
    # Light Testing Booth tied to garage: understory skirt + posts + opening
    s.band(8.5,11.7,2.2,5.9,0,0.85,mat="accent",off=0.06)    # understory (makai slope itself not modelled: flat datum)
    for pu,pv in ((8.6,2.3),(11.6,2.3),(8.6,5.8),(11.6,5.8)):
        s.column(pu,pv,0,3.6,r=0.09)
    s.win(((11.7,2.2),(11.7,5.9)),0.5,1.1,1.2,2.9)           # booth window, east face
    s.band(-13.9,-0.5,-7.0,5.9,3.85,4.1,mat="trim",off=0.05) # floor band, main section
    s.band(-17.6,11.7,-7.0,2.2,0,0.35,mat="trim",off=0.05)

    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "Main eave/false-front 7.6 total; garage parapet 5.2, ext 4.2 (photo proportions).")

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate", stage=5,
                      texture_from_stage=5, wall_color_from_stage=5,
                      extras={"held": True, "heldReason": "pending independent judge; state nomination substitute for placeholder NPS PDFs"}))
