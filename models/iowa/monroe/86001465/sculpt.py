#!/usr/bin/env python3
"""Clark Round Barn (86001465). Evidence: True-round Wisconsin/King-type dairy barn, 48 ft diameter, central silo 14 ft diameter 30 ft high, doors on north/south/east/west, cone roof with 4-sided cupola with cone roof, asphalt shingles (replaced cedar early 1960s), original pine vertical-sawed-wood siding. Photo to east (1979): tall cone roof, cupola/silo cap above, dark vertical siding, low wall. Footprint e4b159c5-579e-456f-b6cc-c59e6f1ee407 wrong-shape; origin=footprint ring vertex-mean."""
FOOTPRINTS=[{'gersId': 'e4b159c5-579e-456f-b6cc-c59e6f1ee407', 'version': 4, 'outline': [[-92.88058, 40.979345], [-92.880604, 40.979436], [-92.8808, 40.979407], [-92.880776, 40.979316], [-92.88058, 40.979345]]}]
import math, sys
from pathlib import Path
REF="86001465"; NAME="Clark Round Barn"; GERS="e4b159c5-579e-456f-b6cc-c59e6f1ee407"
ANG=0; EAVE=4.6; TOTAL=12.0
WALL=[0.45, 0.36, 0.28, 1]; ROOF=[0.34, 0.32, 0.3, 1]; ACCENT=[0.16, 0.14, 0.12, 1]; TEXTURE="vertical"  # vertical pine siding: plain base + batten geometry (stage-5)
ANCHOR=(-92.88069, 40.979376)
WKB="01030000000100000005000000bf60376c5b3857c025404d2d5b7d4440842ee1d05b3857c03543aa285e7d44404694f6065f3857c09b3c65355d7d444082c64ca25e3857c08a39083a5a7d4440bf60376c5b3857c025404d2d5b7d4440"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder
install_panelization(Builder,[True,1.2])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)
def massing(s):
    s.cyl(0,0,7.3,0,4.6,mat="wall",seg=28)       # 48 ft diameter true-round wall
    s.cone(0,0,7.75,4.6,9.8,mat="roof",seg=28)   # cone roof
    s.box(-1.6,1.6,-1.6,1.6,9.3,10.7,"wall")     # 4-sided cupola (silo cap)
    s.box(-1.78,1.78,-1.78,1.78,10.52,10.74,"trim")  # cupola eave band
    s.cone(0,0,2.15,10.7,12.0,mat="roof",seg=20) # cupola cone roof, as stated (stage-5)

def openings(s):
    for seg in (((-1.6,-7.3),(1.6,-7.3)),((1.6,7.3),(-1.6,7.3)),
                ((7.3,-1.6),(7.3,1.6)),((-7.3,1.6),(-7.3,-1.6))):
        s.win(seg,0.5,2.6,0.05,3.4,kind="door")  # doors N/S/E/W
    for a in (45,135,225,315):
        import math as _m
        x,y=7.3*_m.cos(_m.radians(a)),7.3*_m.sin(_m.radians(a))
        tx,ty=-_m.sin(_m.radians(a)),_m.cos(_m.radians(a))
        s.win(((x-tx*0.6,y-ty*0.6),(x+tx*0.6,y+ty*0.6)),0.5,0.85,2.2,3.3)
    for seg in (((-1.6,-1.6),(1.6,-1.6)),((1.6,-1.6),(1.6,1.6)),
                ((1.6,1.6),(-1.6,1.6)),((-1.6,1.6),(-1.6,-1.6))):
        s.win(seg,0.5,0.9,9.65,10.45)            # cupola openings

def materials(s):
    s.cyl(0,0,7.38,4.35,4.65,mat="trim",seg=28)  # eave band
    s.cyl(0,0,7.36,0,0.45,mat="trim",seg=28)     # base band
    for k in range(72):  # vertical board-and-batten siding (stage-5); skip door/window angles
        a=k*5.0
        if min(abs((a-m+180)%360-180) for m in (0,45,90,135,180,225,270,315))<9: continue
        x,y=7.34*math.cos(math.radians(a)),7.34*math.sin(math.radians(a))
        s.box(x-0.07,x+0.07,y-0.07,y+0.07,0.45,4.35,"accent")
    for sx,sy in ((0,1),(0,-1),(1,0),(-1,0)):  # door ledges + header trim, cardinal doors
        for h in (1.05,2.35):
            if sx==0: s.box(-1.28,1.28,sy*7.3-0.07,sy*7.3+0.07,h,h+0.17,"trim")
            else: s.box(sx*7.3-0.07,sx*7.3+0.07,-1.28,1.28,h,h+0.17,"trim")
        if sx==0: s.box(-1.45,1.45,sy*7.3-0.08,sy*7.3+0.08,3.4,3.62,"trim")
        else: s.box(sx*7.3-0.08,sx*7.3+0.08,-1.45,1.45,3.4,3.62,"trim")
    for cx,cy in ((-1.6,-1.6),(1.6,-1.6),(1.6,1.6),(-1.6,1.6)):  # cupola corner boards
        s.box(cx-0.1,cx+0.1,cy-0.1,cy+0.1,9.3,10.55,"trim")

def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.2)
    massing(s); openings(s); materials(s)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"True-round Wisconsin/King-type dairy barn, 48 ft diameter, central silo 14 ft diameter 30 ft high, doors on north/south/east/west, cone roof with 4-sided cupola with cone roof, asp")
if __name__=="__main__":
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=3,wall_color_from_stage=3,
        extras={"held":True,"stage":5,"status":"held","heldReason":"stage-5 fix round; held pending independent re-judge"}))
