#!/usr/bin/env python3
"""Perry, T. B., House (83000393). Evidence: 1877-78 Dunham & Jordan High Victorian eclectic, 2.5-story Greek-cross brick house, main block 26.5x52 ft, low stone foundation, stone water table, polychrome two-colour brick, slate (orig. wood shingle) complex roof: 5 dormers, hip/deck + gable roofs, finials/pendants, eave brackets/frieze, bargeboards, wrap-around porches facade+rear, facade gable balcony, Gothic tracery porch millwork, one chimney corbelled cap. Photos: looking SW, north+east elevations, steep cross-gables, 1-story wrap porch, tall narrow sash, entry gable east. Footprint 19859fd7-4382-47c6-826a-6ea728983457 too-big; origin=footprint ring vertex-mean."""
FOOTPRINTS=[{'gersId': '19859fd7-4382-47c6-826a-6ea728983457', 'version': 1, 'outline': [[-92.8064502, 41.0262928], [-92.8060199, 41.026293], [-92.8060202, 41.0266051], [-92.8061625, 41.0266051], [-92.8061624, 41.0265527], [-92.8062323, 41.0265527], [-92.8062324, 41.0266514], [-92.8063585, 41.0266513], [-92.8064504, 41.0265958], [-92.8064502, 41.0262928]]}]
import math, sys
from pathlib import Path
REF="83000393"; NAME="Perry, T. B., House"; GERS="19859fd7-4382-47c6-826a-6ea728983457"
ANG=0; EAVE=7.2; TOTAL=12.0
WALL=[0.48, 0.26, 0.2, 1]; ROOF=[0.3, 0.33, 0.38, 1]; ACCENT=[0.14, 0.18, 0.22, 1]; TEXTURE="brick"
ANCHOR=(-92.8062321, 41.0265333)
WKB="0103000000010000000a00000092b64ce19c3357c0650ffe8f5d834440369b7dd4953357c08f8eab915d83444096babfd5953357c01234c1cb67834440be30992a983357c01234c1cb67834440f4d02d2a983357c06d0f311466834440a65e5c4f993357c06d0f31146683444070bec74f993357c041b22550698344408196ae609b3357c0acf24e4f69834440277623e29c3357c0019bbd7d6783444092b64ce19c3357c0650ffe8f5d834440"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder
install_panelization(Builder,[True,1.2])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)
def massing(s):
    s.walls(-2,6,-14,2,0,7.2)            # main N-S block 8x16 m (26.5x52 ft)
    s.roof_gable(-2,6,-14,2,7.2,11.0,axis="v",over=0.45)
    s.walls(-6,10,-9.4,-2.6,0,7.2)      # Greek-cross E-W arm, slimmed (stage-5)
    s.roof_gable(-6,10,-9.4,-2.6,7.2,10.4,axis="u",over=0.45)
    s.box(-3,7,2,4.3,0,0.35,"trim")     # north wrap-porch deck only: open, no solid walls
    s.roof_shed_v(-3,7,2,4.5,4.0,3.3,over=0.15)
    s.box(6,8.3,-12,2,0,0.35,"trim")    # east wrap-porch deck only: open, no solid walls
    s.roof_shed_u(6,8.5,-12,2,4.0,3.3,over=0.15)
    s.box(-2.2,6.2,2,4.0,4.5,4.72,"trim")  # facade gable balcony deck, enlarged to read
    s.chimney(2,-4,8.5,12.0,w=1.0,mat="wall")

def openings(s):
    N=((-2,2),(6,2)); E=((10,-9.4),(10,-2.6)); W=((-6,-2.6),(-6,-9.4)); S=((6,-14),(-2,-14))
    NE=((6,-2.6),(6,2)); NW=((-2,2),(-2,-2.6))
    for seg,ts in ((N,(0.28,0.72)),(E,(0.3,0.7)),(W,(0.3,0.7)),(S,(0.3,0.7))):
        for t in ts:
            s.win(seg,t,0.95,1.0,3.1); s.win(seg,t,0.95,4.0,6.2)
    s.win(N,0.5,1.15,0.15,2.9,kind="door"); s.win(N,0.5,1.0,4.8,6.9,kind="gothic")
    s.win(E,0.5,1.1,0.15,2.9,kind="door")
    for seg in (NE,NW):
        s.win(seg,0.5,0.9,1.0,3.1); s.win(seg,0.5,0.9,4.0,6.2)
    for x in (-2.8,-0.8,1.2,3.2,5.2,6.8): s.column(x,4.22,0.35,3.3,r=0.14)
    for y in (-11.6,-8.6,-5.6,-2.6,0.4,1.8): s.column(8.22,y,0.35,3.3,r=0.14)
    s.box(-3,7,4.12,4.34,2.62,3.28,"trim")        # Gothic-tracery porch frieze, open below
    s.box(8.12,8.34,-12,2,2.62,3.28,"trim")
    for i in range(19): s.box(-2.75+i*0.5-0.045,-2.75+i*0.5+0.045,4.16,4.3,2.28,2.62,"trim")  # tracery drops
    for i in range(27): s.box(8.16,8.3,-11.75+i*0.5-0.045,-11.75+i*0.5+0.045,2.28,2.62,"trim")
    s.rail(((-2.2,3.95),(6.2,3.95)),4.72,5.62,n=17)   # balcony rail, front + returns
    s.rail(((-2.15,2.1),(-2.15,3.95)),4.72,5.62,n=5)
    s.rail(((6.15,2.1),(6.15,3.95)),4.72,5.62,n=5)
    for x in (-1.6,0.4,2.4,4.4,5.9): s.box(x-0.1,x+0.1,3.5,3.95,3.9,4.5,"trim")  # balcony corbels
    s.rail(((-3,4.3),(7,4.3)),0.15,0.95,n=17)      # porch Gothic-tracery rail (token)
    s.rail(((8.3,-12),(8.3,2)),0.15,0.95,n=17)
    s.steps(N,0.5,w=2.0,top=0.45,n=3)
    for y in (-12.5,-5.5): s.dormer(6.0,y,"E",7.25,w=1.3,h=1.75,depth=1.7)  # proud of slope, read from facade
    for y in (-12.5,-5.5): s.dormer(-2.0,y,"W",7.25,w=1.3,h=1.75,depth=1.7)
    s.dormer(2,-13.95,"S",7.25,w=1.3,h=1.75,depth=1.7)  # 5 dormers total

def materials(s):
    s.band(-2,6,-14,2,0,0.55,mat="trim",off=0.09)   # stone water table
    s.band(-6,10,-9.4,-2.6,0,0.55,mat="trim",off=0.09)
    s.band(-2,6,-14,2,3.55,3.85,mat="accent",off=0.07)   # polychrome two-colour brick band (token)
    s.band(-6,10,-9.4,-2.6,3.55,3.85,mat="accent",off=0.07)
    s.band(-2,6,-14,2,6.75,7.2,mat="trim",off=0.08) # bracketed frieze
    s.band(-6,10,-9.4,-2.6,6.75,7.2,mat="trim",off=0.08)
    for seg in (((-2,2),(6,2)),((10,-9.4),(10,-2.6)),((-6,-2.6),(-6,-9.4))): s.brackets(seg,6.75,n=9)
    for (x,y,h) in ((2,2,11.0),(2,-14,11.0),(10,-6,10.4),(-6,-6,10.4)):
        s.column(x,y,h,h+0.55,r=0.13); s.cone(x,y,0.24,h+0.5,h+1.05,mat="trim",seg=8)  # finials, legible
    for i in range(6):  # stepped bargeboard up both slopes of north facade gable
        s.box(-2.25+i*0.72,-1.45+i*0.72,1.88,2.14,7.15+i*0.62,7.42+i*0.62,"trim")
        s.box(5.45-i*0.72,6.25-i*0.72,1.88,2.14,7.15+i*0.62,7.42+i*0.62,"trim")

def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.2)
    massing(s); openings(s); materials(s)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"1877-78 Dunham & Jordan High Victorian eclectic, 2.5-story Greek-cross brick house, main block 26.5x52 ft, low stone foundation, stone water table, polychrome two-colour brick, sla")
if __name__=="__main__":
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=3,wall_color_from_stage=3,
        extras={"held":True,"stage":5,"status":"held","heldReason":"stage-5 fix round; held pending independent re-judge"}))
