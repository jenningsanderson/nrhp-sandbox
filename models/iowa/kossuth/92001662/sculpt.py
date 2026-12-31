#!/usr/bin/env python3
"""Lu Verne City Jail, 307 Third St, Lu Verne (92001662).
Evidence: nomination Section 7 + Photos PDF viewed. 1912 one-story calaboose,
14 ft N-S x 20 ft E-W, molded cement block cast to resemble rusticated stone,
poured concrete footing, gable roof (asphalt), faces north; double vertical-
board doors at east end of north facade (fire apparatus), single wood door
in west elevation, two 4-light frame casement windows (north + south walls)
with horizontal bars, no decorative features. Photo 1: CITY JAIL 1912 sign
on post in front, hose cart (not modelled). Match: named 'Lu Verne City
Jail' in Overture, 6.8x4.7 m footprint vs 6.1x4.3 m nomination dims.
u=east, v=north; origin = footprint ring vertex-mean. No arguments."""
FOOTPRINTS=[
 {'gersId': '021d8222-d719-432f-8288-b5d83fdd6448', 'version': 1, 'outline': [[-94.0837322, 42.9109694], [-94.0837323, 42.9109266], [-94.0836492, 42.9109266], [-94.0836491, 42.9109693], [-94.0837322, 42.9109694]]},
]
import math, sys
from pathlib import Path
REF="92001662"; NAME="Lu Verne City Jail"; GERS="021d8222-d719-432f-8288-b5d83fdd6448"
EAVE=2.3; TOTAL=3.3  # 7 ft contract wall height (2.13 m) + footing/trim
WALL=[0.62,0.60,0.55,1]; ROOF=[0.45,0.44,0.42,1]; ACCENT=[0.30,0.34,0.36,1]; TEXTURE="ashlar"
ANCHOR=(-94.0836907,42.91094797)
WKB="01030000000100000005000000d1274dde5b8557c0105432a59a7445409b87b8de5b8557c03b072a3e997445408a952c825a8557c03b072a3e99744540c035c1815a8557c07b945ba49a744540d1274dde5b8557c0105432a59a744540"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline/manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(0)
NE,NW,SW,SE=(3.39,2.36),(-3.38,2.37),(-3.39,-2.36),(3.38,-2.36)
EAST=(SE,NE); SOUTH=(SW,SE); NORTH=(NE,NW); WEST=(NW,SW)
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4)
    def strip(seg,t,w,h0,h1,mat="trim",off=0.16):
        s.B.poly(s.T(*seg[0]),s.T(*seg[1]),t,w,[(-.5,h0),(.5,h0),(.5,h1),(-.5,h1)],mat,off)

    def panel(seg,t,w,h0,h1,mat="trim",off=0.03):
        # quad panel (panelized wall), not a fan-triangulated poly: no X read
        L=math.hypot(seg[1][0]-seg[0][0],seg[1][1]-seg[0][1]) or 1
        cx=seg[0][0]+(seg[1][0]-seg[0][0])*t; cy=seg[0][1]+(seg[1][1]-seg[0][1])*t
        dx=(seg[1][0]-seg[0][0])/L*w/2; dy=(seg[1][1]-seg[0][1])/L*w/2
        s.seg((cx-dx,cy-dy),(cx+dx,cy+dy),h0,h1,mat,off)
    # Massing - one-story block, E-W gable roof
    s.prism([NE,NW,SW,SE],0,EAVE,mat="wall")
    s.roof_gable(-3.39,3.39,-2.37,2.37,EAVE,3.25,axis="u",over=0.35)
    # Openings/features (doors nearly to eave, as photographed)
    s.win(NORTH,0.22,2.0,0.05,2.12,"door")       # double board doors, east end north
    for d in (-0.5,0,0.5): panel(NORTH,0.22+d/6.8,0.07,0.1,2.08,mat="accent",off=0.05)
    s.win(NORTH,0.72,0.85,1.05,1.95)              # north casement
    s.win(SOUTH,0.5,0.85,1.05,1.95)               # south casement
    for seg,t in ((NORTH,0.72),(SOUTH,0.5)):     # horizontal window bars
        for h in (1.28,1.5,1.72): panel(seg,t,0.95,h,h+0.05,mat="accent",off=0.05)
    s.win(WEST,0.5,0.95,0.05,2.05,"door")         # single west door
    # CITY JAIL 1912 sign (Photo 1): small board tight to the north front,
    # post on the north front -- not detached/oversize
    s.column(0.6,3.0,0,1.9,r=0.045,mat="trim")
    s.box(0.13,1.07,2.96,3.04,1.45,1.9,"trim")
    for i in range(7): s.box(0.23+i*0.115,0.30+i*0.115,2.93,2.97,1.6,1.76,"accent")
    # Materials/refinement
    for seg in (NORTH,SOUTH,EAST,WEST):          # rusticated block course lines
        L=math.hypot(seg[1][0]-seg[0][0],seg[1][1]-seg[0][1])
        for i in range(4): panel(seg,0.5,L-0.15,0.48+i*0.44,0.54+i*0.44,mat="accent",off=0.02)
    for a,b in ((NE,NW),(NW,SW),(SW,SE),(SE,NE)):  # concrete footing, on-plan quads
        s.seg(a,b,0,0.3,"wall",0.03)
    for seg in (NORTH,SOUTH):  # eave trim on eaves only, not floating on gable ends
        L=math.hypot(seg[1][0]-seg[0][0],seg[1][1]-seg[0][1])
        panel(seg,0.5,L-0.1,EAVE-0.15,EAVE,mat="trim",off=0.03)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "One-story calaboose, eave 2.3 m (7 ft nomination wall height), ridge 3.25 m.")
if __name__=="__main__":
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=3,wall_color_from_stage=3,
      extras={"held":True,"stage":5,"status":"held-pending-re-judge",
        "heldReason":"held pending re-judge after stage-5 fix; named match verified, footprint 6.8x4.7 m vs nomination 6.1x4.3 m; anchor unverified"}))
