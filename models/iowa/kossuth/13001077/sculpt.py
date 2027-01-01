#!/usr/bin/env python3
"""G.A.R. Memorial Hall, 122 S. Dodge St, Algona (13001077).
Evidence: nomination Section 7 + figures/photos in Text PDF viewed (Photos
PDF not digitized, 1-page placeholder). Two-story wood-frame Italianate
schoolhouse (1867, moved 1887), gable roof ridge E-W, narrow wood lap siding,
paired eave brackets, running-board fascia, corner boards, stone/concrete
foundation; east facade (now front, on Dodge) centered single door with
sidelights under pent-roof awning, two widely spaced upper 2-over-2 windows,
round window above entry covered by awning; south elevation most openings
covered (two small fixed windows near east end below, one of four upper
windows retained, ghosts of covered ones); north two upper + one lower
window retained, two later entrances with exterior staircase; west two small
closed lower windows, chimney at west end of ridge.
MATCH CORRECTION: index top candidate 5c67b59f (20x40 m, 798 m2) sits ~200 m
north of the building - the NRHP point is wrong. True site NW corner of
S. Dodge/E. Nebraska (Section 7), coords ~43.0680,-94.23694; footprint
8472d96a (15.3x11.1 m, E-W long axis) there fits form/orientation. Modelled
on 8472d96a; index correction needed (footprintProblem in README).
u=east, v=north; origin = footprint ring vertex-mean. No arguments."""
FOOTPRINTS=[
 {'gersId': '8472d96a-fb13-4430-9d86-2a93adfa07b9', 'version': 2, 'outline': [[-94.2368522, 43.0680668], [-94.23704, 43.0680609], [-94.2370342, 43.0679615], [-94.2368464, 43.0679673], [-94.2368522, 43.0680668]]},
]
import math, sys
from pathlib import Path
REF="13001077"; NAME="G.A.R. Memorial Hall"; GERS="8472d96a-fb13-4430-9d86-2a93adfa07b9"
EAVE=7.0; TOTAL=9.7
WALL=[0.92,0.91,0.87,1]; ROOF=[0.32,0.30,0.29,1]; ACCENT=[0.25,0.32,0.38,1]; TEXTURE="clapboard"
ANCHOR=(-94.2369432,43.06801412)
WKB="01030000000100000005000000153f2196288f57c0c0f8b369b688454001f6d1a92b8f57c073d13538b688454025427e912b8f57c08df161f6b2884540398bcd7d288f57c045590927b3884540153f2196288f57c0c0f8b369b6884540"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline/manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(0)
# footprint quad (local m): NE, NW, SW, SE
NE,NW,SW,SE=(7.4,5.82),(-7.87,5.17),(-7.4,-5.82),(7.87,-5.18)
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
    def ghost(seg,t,w,h0,h1):
        # covered opening: siding runs flush across it (the wall itself),
        # marked only by thin trim header/sill -- no panel, no X/bowtie read
        panel(seg,t,w+0.12,h1,h1+0.12,mat="trim",off=0.03)
        panel(seg,t,w+0.12,h0-0.12,h0,mat="trim",off=0.03)
    # Massing - two-story frame block on footprint quad, E-W gable
    s.prism([NE,NW,SW,SE],0,EAVE,mat="wall")
    s.roof_gable(-7.65,7.65,-5.5,5.5,EAVE,9.55,axis="u",over=0.45)
    s.chimney(-6.6,0,8.6,10.0,w=0.75,mat="accent")  # brick, west end of ridge
    # Openings/features
    # east facade: centered door + sidelights, pent awning, two upper windows
    s.win(EAST,0.5,1.1,0.15,2.7,"door")
    for d in (-0.85,0.85): strip(EAST,0.5+d/11.0,0.45,0.3,2.7,mat="accent")
    s.box(7.55,8.75,-1.7,1.7,2.95,3.12,"roof")            # pent-roof awning
    # round window above entry is covered/concealed by the awning: not modelled
    for t in (0.24,0.76): s.win(EAST,t,1.0,4.35,6.35)     # upper 2-over-2
    s.steps(EAST,0.5,w=2.2,top=0.3,n=2)
    # south: two small fixed windows east end below; one retained upper window
    for t in (0.80,0.92): s.win(SOUTH,t,0.7,1.5,2.3)
    s.win(SOUTH,0.86,1.0,4.35,6.35)
    for t in (0.18,0.40,0.63): ghost(SOUTH,t,1.05,4.3,6.4)  # covered openings
    # north: two upper + one lower retained; later doors + exterior stair
    for t in (0.30,0.62): s.win(NORTH,t,1.0,4.35,6.35)
    s.win(NORTH,0.45,1.0,1.1,3.0)
    s.win(NORTH,0.88,1.0,0.15,2.6,"door"); s.win(NORTH,0.88,1.0,3.6,6.1,"door")
    for i in range(7):                                    # exterior staircase
        s.box(5.6-i*0.42,6.05-i*0.42,5.55,6.45,0,0.5+i*0.5,"trim")
    # west: two small closed lower windows (siding ghosts, not glazing)
    for t in (0.35,0.65): ghost(WEST,t,0.7,1.4,2.2)
    # Materials/refinement
    for seg in (SOUTH,NORTH):                             # paired eave brackets
        for i in range(9):
            t=0.06+i*0.11
            strip(seg,t-0.012,0.16,EAVE-0.55,EAVE-0.05,mat="trim",off=0.30)
            strip(seg,t+0.012,0.16,EAVE-0.55,EAVE-0.05,mat="trim",off=0.30)
    for a,b in ((NE,NW),(NW,SW),(SW,SE),(SE,NE)):  # fascia + light concrete foundation, on-plan quads
        s.seg(a,b,EAVE-0.28,EAVE-0.02,"trim",0.04); s.seg(a,b,0,0.42,"trim",0.03)
    for u,v in ((-7.65,-5.5),(7.65,-5.5),(-7.65,5.5),(7.65,5.5)):
        s.box(u-0.14,u+0.14,v-0.14,v+0.14,0.4,EAVE-0.25,"trim")        # corner boards
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Two-story frame hall, eave 7.0 m, ridge 9.55 m (photo proportion; Overture height 4.29 m is a roof-average artefact, not used).")
if __name__=="__main__":
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=3,wall_color_from_stage=3,
      extras={"held":True,"stage":5,"status":"held-pending-re-judge",
        "heldReason":"held pending re-judge after stage-5 fix; MATCH CORRECTED from index top 5c67b59f to 8472d96a (NRHP point ~200 m north of true Dodge/Nebraska site) - index correction needed; anchor unverified"}))
