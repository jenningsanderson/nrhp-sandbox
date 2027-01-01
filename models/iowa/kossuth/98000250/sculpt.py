#!/usr/bin/env python3
"""Land and Loan Office Building, 123 E./W. State St, Algona (98000250).
Evidence: nomination Section 7 + Photos PDF viewed. Identity verified:
also known as Henry C. Adams Building (Section 7 first line; Overture name
'Henry Adams Building'), Louis Sullivan 1913 jewel box, NW corner of State
and Moore. One story, 22 ft wide x 22 ft high x 70 ft deep; wire-cut brick
varied reds/browns, terra cotta plinth/cornice/medallions, checkerboard
header implied cornice, parapet concealing sloping roof; south entry
elevation 15x13.5 ft opening to 6 ft recessed loggia, green opalescent art
glass band above entry, low walls + brick piers with terra cotta urns;
east facade nine openings between eight piers with green/white/blue terra
cotta capitals, continuous green terra cotta sill, lower casements + upper
4x4 ft art-glass panels; west/north party walls.
Footprint 7.0x20.9 m = 23x69 ft, matches nomination dims.
u=east, v=north; origin = footprint ring vertex-mean. No arguments."""
FOOTPRINTS=[
 {'gersId': 'd6ce60a0-6a07-44cc-b9e8-419fbfbb2a84', 'version': 1, 'outline': [[-94.235624, 43.0691569], [-94.2357099, 43.0691569], [-94.2357098, 43.0689675], [-94.235624, 43.0689675], [-94.235624, 43.0691569]]},
]
import math, sys
from pathlib import Path
REF="98000250"; NAME="Land and Loan Office Building"; GERS="d6ce60a0-6a07-44cc-b9e8-419fbfbb2a84"
EAVE=6.7; TOTAL=6.95
WALL=[0.52,0.28,0.20,1]; ROOF=[0.36,0.33,0.31,1]; ACCENT=[0.30,0.55,0.42,1]; TEXTURE="brick"
ANCHOR=(-94.23566693,43.0690622)
WKB="01030000000100000005000000c689af76148f57c079e51f22da884540fbf5f9de158f57c079e51f22da88454030968ede158f57c0527e52edd3884540c689af76148f57c0527e52edd3884540c689af76148f57c079e51f22da884540"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline/manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(0)
NE,NW,SW,SE=(3.49,10.47),(-3.49,10.47),(-3.49,-10.47),(3.49,-10.47)
EAST=(SE,NE); SOUTH=(SW,SE); NORTH=(NE,NW); WEST=(NW,SW)
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4)
    def strip(seg,t,w,h0,h1,mat="trim",off=0.16):
        s.B.poly(s.T(*seg[0]),s.T(*seg[1]),t,w,[(-.5,h0),(.5,h0),(.5,h1),(-.5,h1)],mat,off)
    # Stage 1: massing - 22x70 ft block, parapet, sloping roof behind it
    s.prism([NE,NW,SW,SE],0,EAVE,mat="wall")
    s.roof_shed_v(-3.3,3.3,-10.3,10.3,6.15,6.65,over=0.05)
    # --- stage 2: openings/features ---
    for i in range(9):                                # east facade nine openings
        t=(i+0.5)/9
        s.win(EAST,t,1.25,1.05,2.75,mat="trim")                  # lower casements
        strip(EAST,t,1.25,3.05,4.35,mat="accent",off=0.14)  # art-glass panel
        strip(EAST,t,1.4,2.78,2.98,mat="trim",off=0.18)     # millwork band
    for i in range(8):                                # piers + terra cotta capitals
        v=-10.47+(i+1)*20.94/9
        s.box(3.42,3.72,v-0.3,v+0.3,4.4,4.85,"accent")
    strip(EAST,0.5,20.6,0.82,1.02,mat="accent",off=0.18)    # continuous green sill
    # south loggia: recessed dark opening, inner entry wall, art-glass band
    strip(SOUTH,0.5,4.6,0.1,4.15,mat="roof",off=0.06)
    strip(SOUTH,0.5,4.85,4.15,4.45,mat="trim",off=0.14)     # header/stretcher frame
    for d in (-2.42,2.42): strip(SOUTH,0.5+d/7.0,0.35,0.1,4.45,mat="trim",off=0.14)
    s.win(SOUTH,0.38,1.15,0.1,2.7,"door")             # offset entry door
    s.win(SOUTH,0.68,1.7,0.75,2.7)                    # plate glass, private office
    strip(SOUTH,0.5,4.3,3.0,4.05,mat="accent",off=0.2)      # green art-glass band
    for u in (-2.65,2.65):                            # low walls, piers, urns
        s.box(u-0.55,u+0.55,-11.35,-10.5,0,0.85,"wall")
        s.box(u-0.24,u+0.24,-11.35,-10.9,0,1.25,"wall")
        s.cone(u,-11.12,0.3,1.25,1.75,mat="trim",seg=10)
    # --- stage 3: materials/refinement ---
    for seg in (SOUTH,EAST):                          # checkerboard header cornice
        L=math.hypot(seg[1][0]-seg[0][0],seg[1][1]-seg[0][1])
        strip(seg,0.5,L-0.2,5.55,6.45,mat="wall",off=0.09)
        n=int(L/0.55)
        for i in range(n):
            if i%2==0: strip(seg,(i+0.5)/n,0.3,5.65,6.35,mat="trim",off=0.16)
        strip(seg,0.5,L-0.1,6.45,6.78,mat="trim",off=0.16)  # terra cotta cornice
        strip(seg,0.5,L-0.1,0,0.36,mat="trim",off=0.14)     # terra cotta plinth
    for i in range(9):                                # medallions over east windows
        s.win(EAST,(i+0.5)/9,0.42,4.95,5.37,"disc",mat="accent")
    s.win(SOUTH,0.5,0.42,4.95,5.37,"disc",mat="accent")
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "One-story Sullivan block 22 ft (6.7 m) high parapet, terra cotta cornice to 6.78 m (nomination dims).")
if __name__=="__main__":
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=3,texture_from_stage=3,wall_color_from_stage=3,
      extras={"held":True,"stage":3,"status":"pending-judge",
        "heldReason":"pending-judge; identity verified Henry C. Adams Building = Land and Loan Office, footprint matches 22x70 ft nomination dims; anchor unverified"}))
