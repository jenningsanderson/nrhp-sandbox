#!/usr/bin/env python3
"""Jenkins, Dr. George A., House (87000027). Evidence: 1926 Tudor Revival (largest/best preserved in Albia), symmetrical 2.5-story, faces due east, main block approx 42x32 ft gable roof composition shingle, slightly projected gabled entrance centred on eave side with rounded pediment, Roman Doric columns, sidelighted door, half-timbering, gable dormers, exposed rafter ends, hand-set cobblestone-in-concrete cladding over balloon frame, cast-concrete watertable/foundation scored as stone; rear cross-gabled wing, south 2-story flat-roof solarium (casements paired E/W, band of seven south, cast-concrete panels), north 2-story stepped wing den/breakfast + bath/balcony, 12/1 double-hung often banded in threes, two chimneys (back-to-back fireplaces + furnace NW). Matching garage NW separate, not modelled. Photos looking west/NW: east facade, 2 dormers, centre half-timbered gablet, solarium south, garage north. Footprint 65742165-2f93-4f9b-8454-4cbc69b5a3df too-small; origin=footprint ring vertex-mean."""
FOOTPRINTS=[{'gersId': '65742165-2f93-4f9b-8454-4cbc69b5a3df', 'version': 4, 'outline': [[-92.812409, 41.024352], [-92.8125, 41.024352], [-92.8125, 41.024208], [-92.812409, 41.024208], [-92.812409, 41.024352]]}]
import math, sys
from pathlib import Path
REF="87000027"; NAME="Jenkins, Dr. George A., House"; GERS="65742165-2f93-4f9b-8454-4cbc69b5a3df"
ANG=0; EAVE=6.8; TOTAL=11.2
WALL=[0.6, 0.54, 0.46, 1]; ROOF=[0.3, 0.27, 0.25, 1]; ACCENT=[0.16, 0.19, 0.23, 1]; TEXTURE="stone"
ANCHOR=(-92.8124545, 41.02428)
WKB="01030000000100000005000000787e5182fe3357c0cdcb61f71d83444000000000003457c0cdcb61f71d83444000000000003457c09a266c3f19834440787e5182fe3357c09a266c3f19834440787e5182fe3357c0cdcb61f71d834440"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder
install_panelization(Builder,[True,1.2])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)
def massing(s):
    s.walls(-3.8,3.8,-6.4,6.4,0,6.8)     # main block, facade east
    s.roof_gable(-3.8,3.8,-6.4,6.4,6.8,10.8,axis="v",over=0.5)
    s.walls(3.8,4.7,-1.7,1.7,0,5.0)      # projected entrance
    s.roof_gable(3.8,4.7,-1.7,1.7,5.0,6.6,axis="u",over=0.3)
    s.walls(-3.4,3.4,-10.0,-6.4,0,6.3)   # south solarium, flat roof
    s.box(-3.7,3.7,-10.3,-6.1,6.3,6.55,"roof")
    s.walls(-3.2,3.2,6.4,9.7,0,6.0)      # north stepped wing
    s.roof_gable(-3.2,3.2,6.4,9.7,6.0,8.0,axis="v",over=0.4)
    s.walls(-6.2,-3.8,-2.5,2.5,0,6.2)    # rear cross-gabled wing
    s.roof_gable(-6.2,-3.8,-2.5,2.5,6.2,8.8,axis="u",over=0.4)
    s.chimney(-1.5,-4.5,8.6,11.2,w=0.95,mat="wall")
    s.chimney(-3.0,5.6,8.2,10.6,w=0.85,mat="wall")

def openings(s):
    E=((3.8,-6.4),(3.8,6.4)); W=((-3.8,6.4),(-3.8,-6.4))
    for cy in (-4.3,4.3):                 # 12/1 sash banded in threes, both floors
        for dy in (-1.05,0,1.05):
            t=(cy+dy+6.4)/12.8
            s.win(E,t,0.85,1.0,3.1); s.win(E,t,0.85,4.1,6.1)
    s.win(((4.7,-1.7),(4.7,1.7)),0.5,1.35,0.15,3.0,kind="door")
    for t in (0.18,0.82): s.win(((4.7,-1.7),(4.7,1.7)),t,0.45,0.8,2.8)  # sidelights
    for x in (4.95,): 
        for y in (-1.35,1.35): s.column(x,y,0,3.6,r=0.17)  # Roman Doric columns
    s.box(4.72,5.16,-1.78,1.78,3.42,3.64,"trim")           # entrance entablature
    s.win(((5.02,-1.7),(5.02,1.7)),0.5,3.0,3.64,5.14,kind="arch",mat="trim")  # rounded pediment (stage-5)
    for y in (-3.9,3.9): s.dormer(2.9,y,"E",7.5,w=1.25,h=1.5,depth=1.6)  # east dormers only; west pair unevidenced, removed
    SS=((-3.4,-10.0),(3.4,-10.0))
    for i in range(7):                    # solarium band of seven, south
        t=(i+0.5)/7; s.win(SS,t,0.72,0.9,3.0); s.win(SS,t,0.72,3.9,5.9)
    for seg in (((3.4,-10.0),(3.4,-6.4)),((-3.4,-6.4),(-3.4,-10.0))):
        for t in (0.32,0.68):
            s.win(seg,t,0.9,0.9,3.0); s.win(seg,t,0.9,3.9,5.9)
    for seg,ts in ((W,(0.16,0.84)),((( -3.2,9.7),(3.2,9.7)),(0.3,0.7))):
        for t in ts:
            s.win(seg,t,0.95,1.0,3.0); s.win(seg,t,0.95,4.0,5.8)
    s.rail(((3.2,6.6),(3.2,9.5)),3.4,4.15,n=7)  # north-wing balcony token

def materials(s):
    s.band(-3.8,3.8,-6.4,6.4,0,0.55,mat="trim",off=0.09)  # cast-concrete watertable
    s.band(-3.4,3.4,-10.0,-6.4,3.35,3.7,mat="trim",off=0.08) # solarium panel band
    for y in (-1.5,-0.75,0,0.75,1.5):  # half-timbering, centre gablet (stage-5)
        s.box(4.66,4.84,y-0.1,y+0.1,5.0,6.55 if y==0 else 6.25,"accent")
    for h in (5.02,5.82): s.box(4.66,4.84,-1.62,1.62,h,h+0.18,"accent")  # half-timber rails
    for i in range(4):  # stepped diagonal braces
        s.box(4.66,4.84,-1.55+i*0.34,-1.28+i*0.34,5.2+i*0.17,5.38+i*0.17,"accent")
        s.box(4.66,4.84,1.28-i*0.34,1.55-i*0.34,5.2+i*0.17,5.38+i*0.17,"accent")
    for i in range(5):  # gable barge trim up both slopes
        s.box(4.62,4.86,-1.78+i*0.34,-1.42+i*0.34,5.05+i*0.3,5.28+i*0.3,"trim")
        s.box(4.62,4.86,1.42-i*0.34,1.78-i*0.34,5.05+i*0.3,5.28+i*0.3,"trim")
    for y in (-3.9,3.9):  # half-timber uprights on east dormer fronts
        for dy in (-0.5,0.5): s.box(2.82,2.98,y+dy-0.07,y+dy+0.07,7.5,8.95,"accent")
    for x in (-2.4,-1.2,0,1.2,2.4): s.box(x-0.09,x+0.09,9.62,9.8,6.0,7.35 if x==0 else 7.05,"accent")  # north-wing gable half-timber
    s.box(-3.0,3.0,9.62,9.8,6.55,6.72,"accent")
    for cx,cy in ((-3.8,-6.4),(3.8,-6.4),(3.8,6.4),(-3.8,6.4)):  # cobblestone corner quoins (stage-5)
        for i in range(10):
            s.box(cx-0.3,cx+0.3,cy-0.3,cy+0.3,0.58+i*0.62,1.12+i*0.62,"accent" if i%2 else "trim")
    for i in range(8):  # solarium cast-concrete panel joints, south face
        x=-3.4+i*0.97; s.box(x-0.06,x+0.06,-10.1,-9.98,0.55,6.3,"trim")
    s.box(-3.45,3.45,-10.1,-9.98,6.05,6.3,"trim")
    for seg in (((3.8,-6.4),(3.8,6.4)),((-3.8,6.4),(-3.8,-6.4))): s.brackets(seg,6.55,n=13)  # exposed rafter ends

def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.2)
    massing(s); openings(s); materials(s)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"1926 Tudor Revival (largest/best preserved in Albia), symmetrical 2.5-story, faces due east, main block approx 42x32 ft gable roof composition shingle, slightly projected gabled en")
if __name__=="__main__":
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=3,wall_color_from_stage=3,
        extras={"held":True,"stage":5,"status":"held","heldReason":"stage-5 fix round; held pending independent re-judge"}))
