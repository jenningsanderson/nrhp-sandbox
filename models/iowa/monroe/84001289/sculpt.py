#!/usr/bin/env python3
"""Noble-Kendall House (84001289). Evidence: 1907, 2.5-story vernacular/Neoclassical, main block 50x25 ft 7 in, grey concrete block (rusticated ashlar walls, smooth water table/sills/lintels, belt course between floors, beaded joints), slate compound hipped roof imbricated with terra-cotta ridge tile, two hipped dormers shingle siding, one central chimney, two-story facade portico free-standing rusticated-block columns with concrete capitals, stucco pediment, Palladian window, cornice returns, reinforced-concrete deck, rusticated balustrade. Facade south on north side of Benton Ave. Photos looking NW/SW: portico, deep east elevation. Footprint 6c3ebbe8-2d1e-4297-9472-5ccd96e80573 wrong-shape; origin=footprint ring vertex-mean."""
FOOTPRINTS=[{'gersId': '6c3ebbe8-2d1e-4297-9472-5ccd96e80573', 'version': 4, 'outline': [[-92.805008, 41.027484], [-92.805172, 41.027486], [-92.805175, 41.027292], [-92.805012, 41.02729], [-92.805008, 41.027484]]}]
import math, sys
from pathlib import Path
REF="84001289"; NAME="Noble-Kendall House"; GERS="6c3ebbe8-2d1e-4297-9472-5ccd96e80573"
ANG=0; EAVE=7.6; TOTAL=11.0
WALL=[0.62, 0.6, 0.56, 1]; ROOF=[0.28, 0.3, 0.34, 1]; ACCENT=[0.15, 0.19, 0.24, 1]; TEXTURE="ashlar"
ANCHOR=(-92.8050918, 41.027388)
WKB="010300000001000000050000002d414640853357c0e694809884834440eae923f0873357c0878c47a984834440a323b9fc873357c0a2b8e34d7e834440ce380d51853357c001c11c3d7e8344402d414640853357c0e694809884834440"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder
install_panelization(Builder,[True,1.2])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)
def massing(s):
    s.walls(-7,7,-7,1,0,7.6)             # main block, facade south
    s.roof_hip(-7,7,-7,1,7.6,10.2,inset=3.6,over=0.4)
    s.walls(-5.5,5.5,1,6.5,0,7.2)        # rear apartment block, stepped (stage-5)
    s.roof_hip(-5.5,5.5,1,6.5,7.2,9.4,inset=2.6,over=0.4)
    s.walls(-4.6,4.6,6.5,10.6,0,6.6)     # rear block upper step, lower + narrower
    s.roof_hip(-4.6,4.6,6.5,10.6,6.6,8.6,inset=2.2,over=0.4)
    s.box(-3.4,3.4,-10.8,-7,0,0.45,"trim")   # portico deck/foundation
    s.box(-3.4,3.4,-10.8,-7,3.85,4.15,"trim")# 2nd-floor concrete deck
    s.roof_gable(-3.4,3.4,-10.8,-7,7.6,9.0,axis="v",over=0.3,gable="trim")  # stucco pediment
    s.chimney(0,-2,8.8,11.0,w=0.95,mat="wall")

def openings(s):
    S=((-7,-7),(7,-7)); N=((4.6,10.6),(-4.6,10.6))
    for t in (0.16,0.84):
        s.win(S,t,1.15,1.0,3.2); s.win(S,t,1.15,4.7,6.9)
    s.win(S,0.5,1.5,0.15,3.1,kind="door")
    s.win(S,0.5,1.35,4.7,7.25,kind="arch")          # Palladian centre
    for t in (0.40,0.60): s.win(S,t,0.7,4.9,6.7)   # Palladian sides
    for seg,ts in ((((7,-7),(7,1)),(0.28,0.72)),(((-7,1),(-7,-7)),(0.28,0.72)),
                   (((5.5,1),(5.5,6.5)),(0.3,0.7)),(((-5.5,6.5),(-5.5,1)),(0.3,0.7))):
        for t in ts:
            s.win(seg,t,1.05,1.0,3.1); s.win(seg,t,1.05,4.7,6.8)
    for seg in (((4.6,6.5),(4.6,10.6)),((-4.6,10.6),(-4.6,6.5))):
        for t in (0.32,0.68):
            s.win(seg,t,0.95,1.0,2.9); s.win(seg,t,0.95,4.3,6.1)
    for t in (0.28,0.5,0.72):
        s.win(N,t,1.0,1.0,2.9); s.win(N,t,1.0,4.3,6.1)
    for x in (-3.0,-1.0,1.0,3.0):  # square rusticated-block piers + concrete capitals (stage-5)
        s.box(x-0.34,x+0.34,-10.79,-10.11,0.45,3.85,"wall")
        s.box(x-0.44,x+0.44,-10.89,-10.01,0.45,0.85,"trim")   # plinth
        s.box(x-0.44,x+0.44,-10.89,-10.01,3.48,3.85,"trim")   # capital
        s.box(x-0.28,x+0.28,-10.73,-10.17,4.15,7.6,"wall")
        s.box(x-0.38,x+0.38,-10.83,-10.07,7.22,7.6,"trim")    # upper capital
        for h in (1.25,1.95,2.65): s.box(x-0.36,x+0.36,-10.85,-10.75,h,h+0.09,"trim")  # rusticated joints
        for h in (4.95,5.7,6.45): s.box(x-0.3,x+0.3,-10.79,-10.69,h,h+0.08,"trim")
    for (a,b) in ((-3.4,-1.15),(1.15,3.4)):  # solid rusticated balustrade panels, centre entry open
        s.box(a,b,-10.78,-10.58,0.45,1.12,"wall"); s.box(a,b,-10.84,-10.52,1.12,1.26,"trim")
        s.box(a,b,-10.78,-10.58,4.15,4.82,"wall"); s.box(a,b,-10.84,-10.52,4.82,4.96,"trim")
    s.steps(((-3.4,-10.8),(3.4,-10.8)),0.5,w=2.2,top=0.45,n=3)
    for x in (-4.4,4.4):  # hipped dormers, shingle siding (stage-5, was gable approx)
        s.box(x-0.68,x+0.68,-7.05,-5.45,7.55,9.0,"wall")
        s.roof_hip(x-0.68,x+0.68,-7.05,-5.4,9.0,9.6,inset=0.55,over=0.16)
        s.win(((x-0.68,-7.08),(x+0.68,-7.08)),0.5,0.78,7.85,8.85)
        for h in (7.7,8.95): s.box(x-0.7,x+0.7,-7.14,-7.04,h,h+0.07,"trim")

def materials(s):
    s.band(-7,7,-7,1,0,0.6,mat="trim",off=0.09)     # smooth-block water table
    s.band(-7,7,-7,1,3.85,4.25,mat="trim",off=0.09) # belt course between floors
    s.band(-5.5,5.5,1,6.5,0,0.6,mat="trim",off=0.09)
    s.band(-5.5,5.5,1,6.5,3.85,4.25,mat="trim",off=0.09)
    s.band(-4.6,4.6,6.5,10.6,3.85,4.25,mat="trim",off=0.09)
    s.band(-5.5,5.5,1,6.5,6.8,7.2,mat="trim",off=0.10)
    s.band(-4.6,4.6,6.5,10.6,6.25,6.6,mat="trim",off=0.10)
    s.band(-7,7,-7,1,7.15,7.6,mat="trim",off=0.10)  # cornice
    for sx in (-1,1):  # cornice returns at facade corners
        s.box(sx*7-0.55,sx*7+0.55 if sx>0 else sx*7+0.55,-7.28,-6.8,7.1,7.62,"trim")
        s.box(sx*7-0.14,sx*7+0.14,-7.0,-5.6,7.1,7.62,"trim")
    s.box(-3.7,3.7,-3.38,-2.62,10.12,10.42,"accent")  # terra-cotta ridge tile, enlarged to read

def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.2)
    massing(s); openings(s); materials(s)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"1907, 2.5-story vernacular/Neoclassical, main block 50x25 ft 7 in, grey concrete block (rusticated ashlar walls, smooth water table/sills/lintels, belt course between floors, beade")
if __name__=="__main__":
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=3,wall_color_from_stage=3,
        extras={"held":True,"stage":5,"status":"held","heldReason":"stage-5 fix round; held pending independent re-judge"}))
