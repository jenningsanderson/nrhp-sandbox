#!/usr/bin/env python3
"""William C. and Hertha Dau House, 315 S. Dodge St, Algona (93000654).
Evidence: nomination Section 7 read; Photos PDF viewed (mostly interior);
main/second-floor plans (Text PDF pp.13-14) place the NE garage, west
cylindrical dining room and south entry under lower roofs against the
two-storey main block, with no balustrade over the dining roof. 1937
two-story Art Moderne/International house, wood frame veneered tan brick
with horizontal brown brick lines, flat roof with metal fascia, irregular
plan, curved exterior wall (cylindrical dining room), bands of glass-block
windows, round windows, window bands turning corners, orange exterior
door, brown trim (drawn pipe balustrade was never installed). Footprint 45adab23 point-in,
irregular outline modelled as-is; Overture height 6.89 m.
u=east, v=north; origin = footprint ring vertex-mean. No arguments."""
FOOTPRINTS=[
 {'gersId': '45adab23-aff2-468f-b54d-6ed92cdd5b05', 'version': 4, 'outline': [[-94.2363984, 43.0661245], [-94.236402, 43.0661665], [-94.2364929, 43.0661624], [-94.2364906, 43.066136], [-94.2365521, 43.0661332], [-94.2365446, 43.0660453], [-94.2364297, 43.0660506], [-94.2364359, 43.0661228], [-94.2363984, 43.0661245]]},
]
import math, sys
from pathlib import Path
REF="93000654"; NAME="Dau, William C. and Hertha, House"; GERS="45adab23-aff2-468f-b54d-6ed92cdd5b05"
EAVE=6.35; TOTAL=6.65; LOWER=3.25  # one-storey garage/dining/entry roof
WALL=[0.78,0.66,0.50,1]; ROOF=[0.40,0.36,0.32,1]; ACCENT=[0.85,0.42,0.16,1]; TEXTURE="brick"
ANCHOR=(-94.23646827,43.06611766)
WKB="01030000000100000009000000e934c126218f57c0707b82c47688454060adda35218f57c09fcbd424788845401ecf1db3228f57c0c91c700278884540ee3378a9228f57c04c8bfa247788454035536bab238f57c005977d0d77884540e842f68b238f57c0fac6212c74884540665309aa218f57c0ca709758748845406c860ac4218f57c08ec23fb676884540e934c126218f57c0707b82c476884540"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline/manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(0)
POLY=[(5.68,0.76),(5.39,5.4),(-2.0,4.95),(-1.82,2.03),(-6.82,1.72),(-6.21,-8.0),(3.14,-7.41),(2.63,0.57)]
WEST=((-6.82,1.72),(-6.21,-8.0)); SOUTH=((-6.21,-8.0),(3.14,-7.41))
NORTH=((5.39,5.4),(-2.0,4.95)); EAST=((3.14,-7.41),(2.63,0.57))
GARAGE_E=((5.68,0.76),(5.39,5.4)); GARAGE_W=((-2.0,4.95),(-1.82,2.03))
# Two-storey main block (plans, Text PDF pp.13-14): set back from the west
# cylindrical dining room/kitchen strip, the south entry strip and the NE
# garage, which all sit under the lower roof. Upper west/south faces:
UPPER=[(3.0,-6.9),(3.0,1.55),(-2.0,1.65),(-3.6,1.6),(-3.7,-3.5),(-3.4,-6.9)]
UP_WEST=((-3.7,-3.5),(-3.6,1.6)); UP_SOUTH=((-3.4,-6.9),(3.0,-6.9))
UP_EAST=((3.0,-6.9),(3.0,1.55)); UP_NORTH=((3.0,1.55),(-2.0,1.65))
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
    def edge_strips(pts,h0,h1,mat,off=0.03):
        # continuous band following the (irregular) plan edge by edge, tight
        # to the wall -- no rectangular fascia floating past corners/notches
        for i in range(len(pts)):
            a,b=pts[i],pts[(i+1)%len(pts)]; s.seg(a,b,h0,h1,mat,off)
    def glassband(seg,t,w,h0,h1):
        # regular grid of small glass/glass-block panels, brown mullion gaps
        L=math.hypot(seg[1][0]-seg[0][0],seg[1][1]-seg[0][1])
        panel(seg,t,w+0.12,h0-0.06,h0,mat="roof",off=0.03)
        panel(seg,t,w+0.12,h1,h1+0.06,mat="roof",off=0.03)
        cols=max(2,round(w/0.55)); rows=max(2,round((h1-h0)/0.55))
        for i in range(cols):
            ct=t+((i+0.5)/cols-0.5)*w/L
            for j in range(rows):
                a=h0+(h1-h0)*j/rows; b=h0+(h1-h0)*(j+1)/rows
                panel(seg,ct,w/cols-0.08,a+0.04,b-0.04,mat="trim",off=0.035)
    # Massing: lower one-storey volume over the whole irregular footprint
    # (NE garage, west dining/kitchen, south entry), main two-storey block
    # rising inside it; cylindrical dining room integrated on the west outline
    s.prism(POLY,0,LOWER,mat="wall",cap="roof")
    s.prism(UPPER,LOWER,EAVE,mat="wall",cap="roof")
    s.cyl(-4.7,-3.4,2.05,0,LOWER,mat="wall",seg=18)   # dining-room curve, flush W
    s.cone(-4.7,-3.4,2.12,LOWER,LOWER+0.16,seg=18)    # its low flat-roof cap
    edge_strips(POLY,LOWER-0.07,LOWER+0.24,"roof",off=0.035)   # lower metal fascia
    edge_strips(UPPER,EAVE-0.07,EAVE+0.26,"roof",off=0.035)    # upper metal fascia
    # Openings/features (plans + Section 7; no balustrade -- the railing over
    # the dining roof was never installed, so none is modelled)
    s.win(SOUTH,0.13,1.05,0.1,2.35,"door")            # orange/glass entry door, S
    s.steps(SOUTH,0.13,w=1.8,top=0.3,n=2)
    glassband(SOUTH,0.34,2.2,1.05,2.55)              # entry/living band, S
    glassband(SOUTH,0.60,2.2,1.05,2.55)
    glassband(SOUTH,0.88,1.5,1.05,2.55)              # SE corner band, turns to:
    glassband(EAST,0.10,1.3,1.05,2.55)
    glassband(WEST,0.14,2.2,1.05,2.55)               # kitchen band, NW
    for k in range(5):                                # curved dining glass, W/SW/S
        a0=math.radians(158+k*26); a1=math.radians(158+(k+1)*26-4)
        seg=((-4.7+2.09*math.cos(a0),-3.4+2.09*math.sin(a0)),
             (-4.7+2.09*math.cos(a1),-3.4+2.09*math.sin(a1)))
        panel(seg,0.5,0.82,1.0,2.6,mat="trim",off=0.03)
        panel(seg,0.5,0.86,1.76,1.84,mat="roof",off=0.05)
    glassband(UP_SOUTH,0.28,2.2,4.0,5.65)            # bedroom bands, upper S
    glassband(UP_SOUTH,0.72,2.2,4.0,5.65)
    glassband(UP_WEST,0.78,1.9,3.9,5.6)              # glass-block stair band, upper W
    s.win(UP_WEST,0.34,0.8,4.35,5.15,"disc",mat="trim")  # round window, upper W
    for t in (0.42,0.72):                              # east windows, both floors
        glassband(EAST,t,1.5,1.05,2.55); glassband(UP_EAST,t,1.5,4.0,5.65)
    glassband(UP_NORTH,0.5,1.8,4.0,5.65)             # upper north bedroom
    panel(GARAGE_W,0.32,2.4,0.1,2.5,mat="roof",off=0.03)   # garage overhead door, W
    for i in range(4): panel(GARAGE_W,0.32,2.4,0.62+i*0.55,0.68+i*0.55,mat="trim",off=0.05)
    glassband(GARAGE_E,0.5,1.6,1.3,2.5)              # garage east window
    glassband(NORTH,0.5,2.0,1.3,2.5)                 # garage north window band
    # Materials/refinement: brown horizontal brick lines + foundation,
    # following both plans edge by edge
    for h in (0.85,2.9): edge_strips(POLY,h,h+0.14,"roof",off=0.02)
    for h in (3.55,5.95): edge_strips(UPPER,h,h+0.14,"roof",off=0.02)
    edge_strips(POLY,0,0.4,"trim",off=0.025)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Main two-storey block eave 6.35 m/fascia 6.61 m over lower 3.25 m garage/dining/entry roofs (Overture height 6.89 m).")
if __name__=="__main__":
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=3,wall_color_from_stage=3,
      extras={"held":True,"stage":5,"status":"held-pending-re-judge",
        "heldReason":"held pending re-judge after stage-5 fix; point-in-footprint match verified; exterior photo coverage thin (Photos PDF mostly interior), openings partly inferred from Section 7; anchor unverified"}))
