#!/usr/bin/env python3
"""Fremont, Elkhorn & Missouri Valley Railroad Passenger Depot, 121 Brownfield Rd., Douglas (94000741).
Evidence read/seen: NPS nomination Section 7 + Photos (digitized Text+Photos,
fetched to shared Wyoming NPS cache 2026-12-30; photos viewed as contact sheet).
1886 one-story wood passenger depot, documented 64ft2in x 26ft2in, shingled gable roof on ornamental brackets (6/side), horizontal siding, tie foundation, two brick chimneys, 4-window bay on west/main facade, symmetrical door+window each side of bay, larger freight door at south end, double-hung 2-pane sash, transoms over doors. Nearest rotated footprint (17.8x9.7m) accepted provisionally on dimension/rail-alignment convergence; axis-aligned neighbour rejected; museum-grounds identity provisional.
Local frame u east / v north (angle -22.1 deg); origin = footprint ring
vertex-mean, never the NRHP point. No arguments; writes candidate.gltf beside
itself. No generic generator, no photo textures. HELD at stage 3 (mean 2.7); stage 5 fix PENDING-REJUDGE."""
FOOTPRINTS=[
 {'gersId': '74a7dd6c-e022-4c53-93a9-5c68733a2e4d', 'version': 3, 'outline': [[-105.400382, 42.759127], [-105.40018, 42.759067], [-105.400136, 42.759148], [-105.400337, 42.759208], [-105.400382, 42.759127]]},
]
import math, sys
from pathlib import Path
REF="94000741"; NAME="Fremont, Elkhorn & Missouri Valley Railroad Passenger Depot"
GERS="74a7dd6c-e022-4c53-93a9-5c68733a2e4d"
ANG=-22.1; EAVE=3.4; TOTAL=6.8
WALL=[0.78, 0.74, 0.66, 1]; ROOF=[0.32, 0.29, 0.26, 1]; ACCENT=[0.33, 0.31, 0.29, 1]; TEXTURE="clapboard"
ANCHOR=(-105.4002588,42.7591375)
WKB="010300000001000000050000000dfad2db9f595ac05b41d3122b614540da20938c9c595ac0863c821b29614540f27c06d49b595ac07369fcc22b6145403d98141f9f595ac0486e4dba2d6145400dfad2db9f595ac05b41d3122b614540"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)
# footprint bounds in local u/v (m about anchor): u -8.9..8.9, v -4.87..4.85
U0,U1,V0,V1=-8.9,8.9,-4.87,4.85
X0,X1,Y0,Y1=U0,U1,V0,V1
OUTLINE_UV=[(-8.9, -4.87), (8.9, -4.8), (8.86, 4.85), (-8.86, 4.81)]

def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4)
    s.B.c=s.T(0,0)
    # Stage 5 (HELD stage-3 mean 2.7, footprintProblem wrong-shape,
    # identity PROVISIONAL): plan narrowed to the documented 26'2"
    # (8.0 m) width inside the 17.8x9.7 m footprint so the 4-window bay
    # projects clearly to the footprint edge; length cannot reach the
    # documented 64'2" (19.6 m) inside this footprint and that mismatch
    # stays flagged. Bay on the SW long side as before.
    s.walls(U0,U1,-4.0,4.0,0,3.4)
    s.roof_gable(U0,U1,-4.0,4.0,3.4,5.9,axis="u",over=0.45)
    # Clearly projecting bay, eave continuous over it (Section 7).
    s.walls(-2.3,2.3,-4.85,-4.0,0,3.15)
    s.roof_shed_v(-2.45,2.45,-5.0,-3.85,3.15,3.62,over=0.08)
    for u in (-1.65,-0.55,0.55,1.65):
        s.win(((u+0.5,-4.85),(u-0.5,-4.85)),0.5,0.78,1.0,2.7,"rect")
    for uu,seg in ((-2.3,((-2.3,-4.0),(-2.3,-4.85))),(2.3,((2.3,-4.85),(2.3,-4.0)))):
        s.win(seg,0.5,0.5,1.05,2.65,"rect")  # narrow bay side units
    # Main facade symmetrical door+window either side of bay, larger
    # freight door at the south (SE) end; doors panelled, transoms
    # fully below the eave.
    for u in (-7.7,-5.6,5.6):
        s.win(((u+0.8,-4.0),(u-0.8,-4.0)),0.5,1.22,0.95,2.75,"rect")
    for u in (-3.35,3.35):
        s.win(((u+0.75,-4.0),(u-0.75,-4.0)),0.5,1.1,0.15,2.35,"door")
        s.box(u-0.42,u+0.42,-4.10,-4.02,0.35,1.15,"trim")
    s.win(((7.35,-4.0),(5.85,-4.0)),0.5,1.5,0.15,2.45,"door")  # freight
    s.box(6.05,7.15,-4.10,-4.02,0.35,1.25,"trim")
    s.box(6.55,6.65,-4.12,-4.02,0.2,2.3,"trim")
    # East/rear facade similar without bay, regular two-pane sash.
    for u in (-6.8,-4.2,-1.4,1.4,4.2,6.8):
        s.win(((u-0.8,4.0),(u+0.8,4.0)),0.5,1.22,0.95,2.75,"rect")
    # Gable ends: sash + small gable window + 5-inch trim molding band.
    for uu,seg in ((U0,((U0,4.0),(U0,-4.0))),(U1,((U1,-4.0),(U1,4.0)))):
        s.win(seg,0.5,1.05,1.0,2.75,"rect")
        s.win(seg,0.5,0.8,3.85,4.8,"rect")
        s.box(uu-0.09,uu+0.09,-4.0,4.0,3.28,3.45,"trim")
    # Two brick chimneys (accent masonry, trim caps) through the ridge.
    s.chimney(-4.6,0,5.0,6.8,w=0.75,mat="accent")
    s.chimney(4.6,0,5.0,6.8,w=0.75,mat="accent")
    # Six readable ornamental brackets per side under the eaves.
    for i in range(6):
        u=U0+1.6+i*3.05
        s.box(u-0.13,u+0.13,-4.62,-4.18,2.82,3.42,"roof")
        s.box(u-0.13,u+0.13,4.18,4.62,2.82,3.42,"roof")
        s.box(u-0.20,u+0.20,-4.66,-4.14,3.30,3.44,"trim")
        s.box(u-0.20,u+0.20,4.14,4.66,3.30,3.44,"trim")
    # Railroad-tie foundation: band + regular tie ends; trim boards;
    # low platform grounded along the main facade.
    s.band(U0,U1,-4.0,4.0,0,0.45,mat="accent",off=0.10)
    for i in range(12):
        u=U0+0.8+i*1.48
        s.box(u-0.16,u+0.16,-4.16,-4.02,0.02,0.43,"roof")
        s.box(u-0.16,u+0.16,4.02,4.16,0.02,0.43,"roof")
    s.band(U0,U1,-4.0,4.0,3.14,3.4,mat="trim",off=0.09)
    for u in (U0+0.12,U1-0.12,-2.3,2.3):
        for v in (-4.0,4.0):
            s.box(u-0.11,u+0.11,v-0.11,v+0.11,0,3.4,"trim")
    s.box(U0+0.4,U1-0.4,-6.15,-4.85,0,0.26,"trim")
    s.box(U0+0.4,U1-0.4,-6.25,-6.05,0,0.34,"accent")
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Heights estimated from nomination photo proportions / documented features; see README.")
if __name__=="__main__":
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=3,wall_color_from_stage=3,
        extras={"held":True,"heldReason":"HELD stage3 mean 2.7 footprintProblem wrong-shape provisional identity documented 19.6x8.0 vs footprint 17.8x9.7; stage5 pending-rejudge"}))
