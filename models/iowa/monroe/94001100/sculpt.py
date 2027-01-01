#!/usr/bin/env python3
"""White, Arvine and Elizabeth W., House (94001100). Evidence: c.1855-61, two-story brick block 32 ft 6 in facade x 30 ft sides, facade east four symmetrically arranged bays with front door at south end, low-pitched hipped roof with deck asphalt, stone water table/foundation irregular ashlar, common-bond brick (painted white in photos), stone sills/lintels, brick cornice approx eight protruding courses painted white no brackets, south 1-story bay window with S-curve bracket cornice + small round stairwell window (c.1950 install), later exterior wall chimney north, rear 1.5-story wing 20x32 ft in three sections (central brick on stone foundation, flanking frame clapboard on stone footings) under one moderate gable-end roof, wooden cornices/cornice returns. Photos: east/south and east/north, peeling white paint, rear wing west. Footprint 8c866a89-4737-4947-a942-f130524f8b93 none; origin=footprint ring vertex-mean."""
FOOTPRINTS=[{'gersId': '8c866a89-4737-4947-a942-f130524f8b93', 'version': 4, 'outline': [[-92.807734, 41.03054], [-92.807498, 41.03054], [-92.807498, 41.030641], [-92.807734, 41.030641], [-92.807734, 41.03054]]}]
import math, sys
from pathlib import Path
REF="94001100"; NAME="White, Arvine and Elizabeth W., House"; GERS="8c866a89-4737-4947-a942-f130524f8b93"
ANG=0; EAVE=6.8; TOTAL=8.8
WALL=[0.82, 0.79, 0.72, 1]; ROOF=[0.38, 0.37, 0.36, 1]; ACCENT=[0.18, 0.2, 0.23, 1]; TEXTURE="brick"
ANCHOR=(-92.807616, 41.0305905)
WKB="010300000001000000050000008177f2e9b13357c0249c16bce88344407765170cae3357c0249c16bce88344407765170cae3357c05875560bec8344408177f2e9b13357c05875560bec8344408177f2e9b13357c0249c16bce8834440"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder
install_panelization(Builder,[True,1.2])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)
def massing(s):
    s.walls(0.5,9.9,-5,5,0,6.8)          # main brick block, facade east
    s.roof_hip(0.5,9.9,-5,5,6.8,8.4,inset=3.4,over=0.4)
    s.box(2.8,7.6,-2.2,2.2,8.3,8.55,"roof")   # roof deck
    s.walls(-9.9,0.5,-3.2,3.2,0,4.6)     # rear wing (brick centre, frame flanks)
    s.roof_gable(-9.9,0.5,-3.2,3.2,4.6,6.5,axis="u",over=0.4,gable="trim")
    s.prism([(4.0,-5),(4.7,-6.1),(6.6,-6.1),(7.3,-5)],0,3.2,mat="wall")  # south bay
    s.roof_hip(4.0,7.3,-6.2,-4.9,3.2,4.0,inset=1.1,over=0.2)
    s.box(4.7,5.5,5,5.75,0,8.8,"wall")   # later north exterior chimney
    s.box(4.58,5.62,4.9,5.86,8.62,8.84,"trim")  # chimney cap
    s.box(4.62,5.58,4.94,5.82,4.35,4.6,"trim")  # chimney shoulder

def openings(s):
    E=((9.9,-5),(9.9,5))
    s.win(E,0.125,1.15,0.15,2.9,kind="door")       # door at south end of facade
    for t in (0.375,0.625,0.875):
        s.win(E,t,0.95,1.0,3.1); s.win(E,t,0.95,4.2,6.2)
    s.win(E,0.125,0.95,4.2,6.2)
    S=((0.5,-5),(9.9,-5)); N=((9.9,5),(0.5,5))
    for seg,ts in ((S,(0.16,0.86)),(N,(0.18,0.82))):
        for t in ts:
            s.win(seg,t,0.95,1.0,3.1); s.win(seg,t,0.95,4.2,6.2)
    s.win(S,0.24,0.85,4.35,5.2,kind="disc")        # small round stairwell window
    s.win(((4.7,-6.1),(6.6,-6.1)),0.5,1.1,0.9,2.9)
    for seg in (((-9.9,-3.2),(0.5,-3.2)),((0.5,3.2),(-9.9,3.2))):
        for t in (0.18,0.5,0.82): s.win(seg,t,0.9,1.0,2.9)
    s.win(((-9.9,3.2),(-9.9,-3.2)),0.5,1.0,0.15,2.7,kind="door")
    s.win(((-9.9,3.2),(-9.9,-3.2)),0.5,0.8,3.6,5.2)
    s.steps(E,0.125,w=1.8,top=0.4,n=3)

def materials(s):
    s.band(0.5,9.9,-5,5,0,0.55,mat="trim",off=0.09)    # stone water table
    for i in range(4):  # eight-course brick cornice: stepped protruding courses (stage-5)
        s.band(0.5,9.9,-5,5,6.3+i*0.125,6.43+i*0.125,mat="trim",off=0.05+i*0.04)
    s.band(-9.9,0.5,-3.2,3.2,4.3,4.6,mat="trim",off=0.08)  # wooden cornice, rear wing
    for x in (-9.9,-6.4,-2.4,0.5): s.box(x-0.14,x+0.14,-3.38,3.38,0,4.6,"trim")  # wing section joints
    for (a,b) in ((-9.9,-6.4),(-2.4,0.5)):  # flanking frame sections: clapboard siding strips (stage-5)
        for i in range(9):
            h=0.65+i*0.42
            s.box(a,b,-3.3,-3.18,h,h+0.08,"trim"); s.box(a,b,3.18,3.3,h,h+0.08,"trim")
        s.box(a,b,-3.34,-3.14,0,0.5,"accent"); s.box(a,b,3.14,3.34,0,0.5,"accent")  # stone footings, frame sections
    s.box(-6.4,-2.4,-3.32,-3.12,0,0.55,"trim"); s.box(-6.4,-2.4,3.12,3.32,0,0.55,"trim")  # central brick: stone foundation
    for i in range(3):  # bay S-curve bracket cornice, stepped tiers (stage-5)
        s.box(4.6-i*0.14,6.7+i*0.14,-6.22-i*0.1,-6.02,3.18+i*0.17,3.36+i*0.17,"trim")
    for x in (4.95,5.65,6.35): s.box(x-0.11,x+0.11,-6.24,-6.02,2.82,3.2,"trim")  # bay brackets
    for y in (-1.25,1.25,3.75):  # stone lintels + sills, east facade (door bay excluded below)
        s.box(9.84,10.12,y-0.64,y+0.64,3.14,3.34,"trim"); s.box(9.84,10.12,y-0.64,y+0.64,0.8,0.98,"trim")
    for y in (-3.75,-1.25,1.25,3.75):
        s.box(9.84,10.12,y-0.64,y+0.64,6.24,6.44,"trim"); s.box(9.84,10.12,y-0.64,y+0.64,4.0,4.18,"trim")
    for sx in (-1,1): s.box(-10.05,-9.75,sx*3.2-0.5,sx*3.2+0.5,4.28,4.62,"trim")  # wing cornice returns, west gable

def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.2)
    massing(s); openings(s); materials(s)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"c.1855-61, two-story brick block 32 ft 6 in facade x 30 ft sides, facade east four symmetrically arranged bays with front door at south end, low-pitched hipped roof with deck aspha")
if __name__=="__main__":
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=3,wall_color_from_stage=3,
        extras={"held":True,"stage":5,"status":"held","heldReason":"stage-5 fix round; held pending independent re-judge"}))
