#!/usr/bin/env python3
"""Elbert-Bates House (85001379). Evidence: 1873-75 Italianate brick, faces north, main block 36x27 ft narrow facade, 3-rank asymmetrical facade, west 2-story projection 7x19 ft, south 2-story wing 18x30 ft, east 1-story bisected-octagonal bay (3 windows, concave metal roof, cresting), SE 2-story solarium 12x30 ft (1917-18, brick columns, ribbon windows 5/1), stone ashlar foundation/water table, running-bond brick, stone sills + heavy cast hoodmolds false keystones, 2/2 sash, inset double-door entry transom, 3 interior brick chimneys, low hipped roofs with decks standing-seam metal, full-width north deck (orig. porch non-extant), enclosed west porch spindle columns/brackets/dentils, brackets+dentils eaves, white-painted mill/stonework. Carriage house separate, not modelled. Photos to SW/NW/SE. Footprint 4b400914-daae-4397-bb9b-a4e85a06da77 none; origin=footprint ring vertex-mean."""
FOOTPRINTS=[{'gersId': '4b400914-daae-4397-bb9b-a4e85a06da77', 'version': 4, 'outline': [[-92.80997, 41.024843], [-92.809828, 41.024844], [-92.80983, 41.025045], [-92.809972, 41.025045], [-92.80997, 41.024843]]}]
import math, sys
from pathlib import Path
REF="85001379"; NAME="Elbert-Bates House"; GERS="4b400914-daae-4397-bb9b-a4e85a06da77"
ANG=0; EAVE=7.0; TOTAL=9.2
WALL=[0.52, 0.28, 0.22, 1]; ROOF=[0.36, 0.4, 0.38, 1]; ACCENT=[0.15, 0.19, 0.24, 1]; TEXTURE="brick"
ANCHOR=(-92.8099, 41.0249442)
WKB="010300000001000000050000006f2f698cd63357c06b44300e2e834440a5d8d138d43357c03cc093162e83444076543541d43357c0d3f6afac348344403fabcc94d63357c0d3f6afac348344406f2f698cd63357c06b44300e2e834440"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder
install_panelization(Builder,[True,1.2])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)
def massing(s):
    s.walls(-4,4.2,-1,9,0,7.0)           # main block, facade north
    s.roof_hip(-4,4.2,-1,9,7.0,8.6,inset=3.2,over=0.45)
    s.box(-2.4,2.6,2.2,6.2,8.45,8.7,"roof")   # roof deck
    s.walls(-6,-4,1.5,7.5,0,6.7)         # west 2-story projection / enclosed porch
    s.roof_hip(-6,-4,1.5,7.5,6.7,7.9,inset=1.6,over=0.35)
    s.walls(-4,1.5,-7,-1,0,6.8)          # south wing
    s.roof_hip(-4,1.5,-7,-1,6.8,8.2,inset=2.6,over=0.4)
    s.walls(2,5.7,-11,-1.8,0,6.6)        # SE 2-story solarium
    s.roof_hip(2,5.7,-11,-1.8,6.6,7.9,inset=2.4,over=0.4)
    s.prism([(4.2,2.6),(5.6,3.2),(6.0,4.5),(5.6,5.8),(4.2,6.4)],0,3.4,mat="wall")
    s.cone(4.9,4.5,1.55,3.4,4.35,mat="roof",seg=8)  # east bay concave roof approx
    s.box(-4.2,4.4,9,11.1,0,0.5,"trim")   # full-width north deck
    for (x,y) in ((-2.5,7.5),(2.8,5.5),(-1,0.5)): s.chimney(x,y,7.6,9.2,w=0.85,mat="wall")

def openings(s):
    N=((-4,9),(4.2,9)); E=((4.2,-1),(4.2,9)); W=((-6,7.5),(-6,1.5))
    for t in (0.22,0.78):
        s.win(N,t,1.0,1.1,3.3,kind="arch"); s.win(N,t,1.0,4.3,6.4,kind="arch")
    s.win(N,0.5,1.5,0.5,3.2,kind="door"); s.win(N,0.5,1.0,4.3,6.4,kind="arch")
    for t in (0.18,0.42,0.66,0.88):
        s.win(E,t,0.95,4.3,6.4,kind="arch")
    for t in (0.14,0.82): s.win(E,t,0.95,1.1,3.3,kind="arch")
    for t in (0.3,0.7):
        s.win(W,t,0.95,1.1,3.2,kind="arch"); s.win(W,t,0.95,4.2,6.2,kind="arch")
    SE=((5.7,-11),(5.7,-1.8)); SS=((2,-11),(5.7,-11))
    for i in range(6):    # solarium ribbon: six 5/1 sash between brick piers (stage-5)
        t=(i+0.5)/6
        s.win(SE,t,1.08,0.9,3.1); s.win(SE,t,1.08,4.0,6.1)
    for i in range(7):
        y=-11+i*9.2/6; s.box(5.52,5.88,y-0.19,y+0.19,0,6.6,"wall")  # brick piers
    for i in range(3):
        t=(i+0.5)/3
        s.win(SS,t,0.92,0.9,3.1); s.win(SS,t,0.92,4.0,6.1)
    for i in range(4):
        x=2+i*3.7/3; s.box(x-0.19,x+0.19,-11.18,-10.82,0,6.6,"wall")
    s.win(((4.2,2.6),(5.6,3.2)),0.5,0.85,1.0,3.0,kind="arch")  # east bay: 3 windows
    s.win(((5.6,3.2),(6.0,4.5)),0.5,0.85,1.0,3.0,kind="arch")
    s.win(((6.0,4.5),(5.6,5.8)),0.5,0.85,1.0,3.0,kind="arch")
    for x in (-2.2,0.1,2.4):  # false keystones + stone sills, north facade (stage-5)
        s.box(x-0.15,x+0.15,8.92,9.24,6.18,6.78,"trim"); s.box(x-0.62,x+0.62,8.9,9.2,4.08,4.28,"trim")
        if x!=0.1:
            s.box(x-0.15,x+0.15,8.92,9.24,3.08,3.68,"trim"); s.box(x-0.62,x+0.62,8.9,9.2,0.88,1.08,"trim")
    for y in (0.8,3.2,5.6,7.8):  # false keystones, east elevation upper
        s.box(4.12,4.44,y-0.15,y+0.15,6.18,6.78,"trim"); s.box(4.1,4.4,y-0.62,y+0.62,4.08,4.28,"trim")
    for y in (0.4,7.2):
        s.box(4.12,4.44,y-0.15,y+0.15,3.08,3.68,"trim"); s.box(4.1,4.4,y-0.62,y+0.62,0.88,1.08,"trim")
    for x in (-0.85,1.05): s.box(x-0.14,x+0.14,8.9,9.22,0.4,3.35,"trim")  # entry surround pilasters
    s.box(-1.0,1.2,8.9,9.22,3.35,3.6,"trim")
    s.rail(((-4.2,11.0),(4.4,11.0)),0.5,1.3,n=15)
    s.steps(((-4.2,11.1),(4.4,11.1)),0.5,w=2.0,top=0.5,n=3)

def materials(s):
    s.band(-4,4.2,-1,9,0,0.6,mat="trim",off=0.09)   # stone water table
    s.band(-4,4.2,-1,9,6.55,7.0,mat="trim",off=0.09) # bracketed/dentil eaves
    s.band(-4,1.5,-7,-1,6.4,6.8,mat="trim",off=0.09)
    s.band(2,5.7,-11,-1.8,3.3,3.65,mat="trim",off=0.08)
    s.band(2,5.7,-11,-1.8,0.68,0.88,mat="trim",off=0.08)   # solarium ribbon sills
    s.band(2,5.7,-11,-1.8,3.78,3.98,mat="trim",off=0.08)
    for seg in (((-4,9),(4.2,9)),((4.2,-1),(4.2,9)),((-4,-7),(1.5,-7))): s.brackets(seg,6.55,n=10)
    for i in range(16): s.box(-3.9+i*0.52,-3.68+i*0.52,9.02,9.2,6.28,6.55,"trim")  # dentil row, north
    for i in range(19): s.box(4.22,4.4,-0.8+i*0.52,-0.58+i*0.52,6.28,6.55,"trim")  # dentil row, east
    for i in range(13): s.box(-6.2,-6.02,1.8+i*0.46,1.94+i*0.46,6.02,6.52,"trim")  # west-porch spindle frieze
    s.box(-6.2,-6.02,1.6,7.4,6.52,6.68,"trim")
    for a,b in (((4.2,2.6),(5.6,3.2)),((5.6,3.2),(6.0,4.5)),((6.0,4.5),(5.6,5.8)),((5.6,5.8),(4.2,6.4))):
        s.rail((a,b),3.42,3.88,n=4)                  # bay cresting rail (stage-5)
    s.cone(4.9,4.5,0.16,4.35,4.75,mat="trim",seg=8)  # bay finial

def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.2)
    massing(s); openings(s); materials(s)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"1873-75 Italianate brick, faces north, main block 36x27 ft narrow facade, 3-rank asymmetrical facade, west 2-story projection 7x19 ft, south 2-story wing 18x30 ft, east 1-story bis")
if __name__=="__main__":
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=3,wall_color_from_stage=3,
        extras={"held":True,"stage":5,"status":"held","heldReason":"stage-5 fix round; held pending independent re-judge"}))
