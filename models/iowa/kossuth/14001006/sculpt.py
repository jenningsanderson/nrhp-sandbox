#!/usr/bin/env python3
"""Algona Junior/Senior High School + Annex, 213/301 S. Harlan (14001006).
Evidence: nomination Section 7 + Photos 1-5,18,19 + site plan/annex
elevations viewed (Photos PDF not digitized). Two contributing buildings:
1931 two-story Classical Revival school (47x63 m footprint fe0e71e4 east of
Harlan, NOT the matched footprint) and 1951 one-story+basement Modern
annex at SW corner Harlan/Nebraska, west of Harlan: brick, glass-block
walls with hopper windows on N/W/S upper level, 2'-6" insulated metal panel
strip above glass block, metal coping parapet, flat roof, small sliding
basement windows, main entrance at NE corner with stone pilasters, curved
metal awning, aluminium SCHOOL ANNEX lettering, secondary W/N entrances,
large overhead door + ramp and brick chimney on north elevation.
Matched footprint ccb32636 (13.5x33.9 m) is only the eastern strip of the
annex - adjoining footprints bbf2ab8b/b18f56c3/ad928e0f/201bc9cb tile the
rest of the annex west/south (fragmented ML segmentation), and the main
school is a separate footprint: COMPLEX-PARTIAL, footprintProblem flagged.
Modelled: annex form on the matched footprint only (stage-5: west cut face
left plain, glass-block grid on true N/S faces, east articulated);
1931 main school remains unmodelled and flagged.
u=east, v=north; origin = footprint ring vertex-mean. No arguments."""
FOOTPRINTS=[
 {'gersId': 'ccb32636-80c0-41df-861c-6b6df9841966', 'version': 4, 'outline': [[-94.2344399, 43.0677077], [-94.2346054, 43.0677062], [-94.2346001, 43.0674011], [-94.2344346, 43.0674026], [-94.2344399, 43.0677077]]},
]
import math, sys
from pathlib import Path
REF="14001006"; NAME="Algona Junior and Senior High School Building and High School Building Annex"
GERS="ccb32636-80c0-41df-861c-6b6df9841966"
EAVE=5.6; TOTAL=6.1
WALL=[0.55,0.32,0.24,1]; ROOF=[0.35,0.34,0.33,1]; ACCENT=[0.72,0.78,0.76,1]; TEXTURE="brick"
ANCHOR=(-94.23452,43.0675544)
WKB="0103000000010000000500000029d83510018f57c0fc975aa5aa884540c31d5ec6038f57c0445ec598aa884540da4823b0038f57c0721b6899a08845404103fbf9008f57c02b55fda5a088454029d83510018f57c0fc975aa5aa884540"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline/manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(0)
NE,NW,SW,SE=(6.51,16.95),(-6.95,16.78),(-6.51,-16.95),(6.95,-16.78)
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
    def glass(seg,t,w,h0,h1):
        # glass-block bay as a regular grid of small blocks (no single
        # bowtie/X panel); trim frame, hopper row along the bottom
        L=math.hypot(seg[1][0]-seg[0][0],seg[1][1]-seg[0][1])
        panel(seg,t,w+0.14,h0-0.07,h0,off=0.03); panel(seg,t,w+0.14,h1,h1+0.07,off=0.03)
        cols=max(3,round(w/0.55)); rows=4
        for i in range(cols):
            ct=t+((i+0.5)/cols-0.5)*w/L
            for j in range(rows):
                a=h0+(h1-h0)*j/rows; b=h0+(h1-h0)*(j+1)/rows
                panel(seg,ct,w/cols-0.07,a+0.035,b-0.035,mat="accent",off=0.035)
        panel(seg,t,w*0.82,h0+0.1,h0+0.52,mat="trim",off=0.05)  # hopper window
    # Massing - one-story+basement annex block, flat roof/parapet
    s.prism([NE,NW,SW,SE],0,EAVE,mat="wall",cap="roof")
    s.chimney(-5.9,15.9,5.2,8.6,w=1.1,mat="wall")   # north-elevation chimney (Photo 19)
    # Openings/features
    # West face is an Overture segmentation CUT through the annex (the true
    # glass-block west elevation lies west of the matched footprint, across
    # adjoining footprints): left plain brick, no invented elevation, pending
    # full-complex rescope. Glass-block kept on true north/south elevations.
    for i in range(4):                               # north glass-block bays
        glass(NORTH,0.14+i*0.17,1.9,2.75,4.85)
    for i in range(4):                               # south glass-block bays
        glass(SOUTH,0.16+i*0.22,2.2,2.75,4.85)
    panel(NORTH,0.86,3.4,0.1,2.9,mat="accent",off=0.03)  # overhead door, north
    for i in range(4): panel(NORTH,0.86,3.4,0.55+i*0.65,0.62+i*0.65,mat="trim",off=0.05)
    s.win(EAST,0.945,1.7,0.1,2.75,"door")            # main entrance, NE corner
    s.box(6.55,7.65,13.6,16.9,2.95,3.12,"accent")    # curved metal awning (flat approx)
    for d in (-1.15,1.15):                           # stone pilasters
        s.box(6.6,6.95,15.15+d-0.22,15.15+d+0.22,0,3.3,"trim")
    for seg,n in ((EAST,9),(NORTH,4),(SOUTH,4)):     # basement sliding windows (true faces)
        for i in range(n): s.win(seg,(i+0.5)/n,0.95,0.75,1.35)
    # east elevation articulated by basement windows + continuous panel
    # strip/coping/plinth (below), entrance at NE corner
    # Materials/refinement
    for seg in (EAST,WEST,NORTH,SOUTH):              # insulated metal panel strip, continuous
        s.seg(seg[0],seg[1],4.9,5.55,"accent",0.03)
    for a,b in ((NE,NW),(NW,SW),(SW,SE),(SE,NE)):    # metal coping, on-plan quads
        s.seg(a,b,5.55,5.85,"trim",0.04)
    for i in range(12):                              # SCHOOL ANNEX letter ticks
        v=12.2+i*0.36; s.box(6.78,6.92,v,v+0.2,3.55,4.15,"trim")
    for a,b in ((NE,NW),(NW,SW),(SW,SE),(SE,NE)): s.seg(a,b,0,0.5,"accent",0.025)  # plinth
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "1951 annex one story+basement, parapet 5.85 m (Overture height 5.34 m, photo proportion); chimney to 8.6 m. Main 1931 school not modelled (complex-partial).")
if __name__=="__main__":
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=3,wall_color_from_stage=3,
      extras={"held":True,"stage":5,"status":"held-pending-re-judge",
        "heldReason":"held pending re-judge after stage-5 annex fix; COMPLEX-PARTIAL: matched ccb32636 is eastern strip of 1951 annex only, annex fragmented across adjoining footprints, 1931 main school fe0e71e4 unmodelled; anchor unverified"}))
