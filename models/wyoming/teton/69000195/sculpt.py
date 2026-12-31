#!/usr/bin/env python3
"""Miller Cabin, Jackson (69000195), 2 contributing buildings. Nomination description + photo viewed 2026-12-31: two log cabins a few feet apart on one homesite; original Robert Miller cabin and larger later two-storied house (National Elk Refuge HQ). Photo: larger log house, hip roof, 2 south dormers, 3 wide + 2 south windows, east porch, west brick chimney, stone foundation; small gabled log cabin behind. Modelled both: larger house footprint 957e28a4 (207.7 m2, S) + original-cabin candidate 76fb44b7 (42.9 m2, NE); second small north cabin 39656c10 (29.6 m2, likely Forest Service cabin of the later Miller Ranch listing) unmodelled. footprintProblem one-of-several. Stage-5 fix (judge mean 2.20): dormers enlarged to photo scale breaking eave with white trim, floating NW windows/bands removed (L-shaped bands on real walls), porch/cabin log coursing/stone+brick contrast strengthened. Cabin footprint spacing still differs from 1969 'few feet apart' (footprints preserved, identity provisional). Pending re-judge."""
FOOTPRINTS=[
 {'gersId': '957e28a4-bf4c-4ea8-a4b6-e39cfcba0fe2', 'version': 2, 'outline': [[-110.7377445, 43.4888966], [-110.7377433, 43.4889268], [-110.7378773, 43.4889296], [-110.7378826, 43.4887955], [-110.7377004, 43.4887916], [-110.7376962, 43.4888956], [-110.7377445, 43.4888966]]},
 {'gersId': '76fb44b7-7354-4dca-a348-c4497d3b97b1', 'version': 1, 'outline': [[-110.7374535, 43.4890715], [-110.7375172, 43.4890981], [-110.7375617, 43.489042], [-110.737498, 43.4890154], [-110.7374535, 43.4890715]]},
]
import math, sys
from pathlib import Path
REF="69000195"; NAME="Miller Cabin"
GERS="957e28a4-bf4c-4ea8-a4b6-e39cfcba0fe2"
ANG=0; EAVE=3.8; TOTAL=6.4
WALL=[0.54, 0.4, 0.27, 1]; ROOF=[0.38, 0.34, 0.3, 1]; ACCENT=[0.2, 0.24, 0.28, 1]; TEXTURE="clapboard"
ANCHOR=(-110.73777405, 43.48887261666667)
WKB="010300000001000000070000007313b53437af5bc01310ee2994be4540f695ac2f37af5bc0a811442795be45407dfdb56139af5bc0ef05c13e95be454066d2f07739af5bc04b77d7d990be4540c00fbd7b36af5bc09e4720b990be45408b581f6a36af5bc043948a2194be45407313b53437af5bc01310ee2994be4540"
WKB2="0103000000010000000500000087342a7032af5bc0edf318e599be4540338f577b33af5bc093043cc49abe45400f12fd3534af5bc06a2fa2ed98be454063b7cf2a33af5bc0c41e7f0e98be454087342a7032af5bc0edf318e599be4540"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder, P
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
PTS2=footprint_from_wkb(WKB2,*ANCHOR)
T,_th=uv_transform(ANG)

# Local m about larger-house anchor: house x -8.77..6.29, y -8.96..6.3;
# footprint is L with NE notch empty (north block is NW, x -8.77..2.48,
# y 2.65..6.3 -- stage-5 correction; stage-3 NE gable floated over notch).
# Original cabin footprint
# PTS2 centred ~(21.4,20.4), rotated square ~6.5x6.6 m, NE of house.
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4); s.B.c=s.T(0,0)
    s.prism(PTS,0,3.8,mat="wall")
    s.roof_hip(-8.77,6.29,-8.96,2.65,3.8,6.4,inset=4.2,over=0.55)   # house hip roof, S block
    s.roof_gable(-8.77,2.48,2.65,6.3,3.8,5.9,axis="u",over=0.4)      # NW north-block gable (in footprint)
    s.prism(PTS2,0,2.6,mat="wall")                                   # original cabin
    # cabin gable roof: ridge between short-edge midpoints, raised
    p=PTS2; m1=((p[0][0]+p[1][0])/2,(p[0][1]+p[1][1])/2); m2=((p[2][0]+p[3][0])/2,(p[2][1]+p[3][1])/2)
    for a,b,m in ((p[0],p[1],m1),(p[1],p[2],None),(p[2],p[3],m2),(p[3],p[0],None)):
        pass
    s.B.g.quad("roof",P(s.T(*p[0]),2.6),P(s.T(*p[1]),2.6),P(s.T(*m2),4.25),P(s.T(*m1),4.25),u=3,v=2)
    s.B.g.quad("roof",P(s.T(*p[2]),2.6),P(s.T(*p[3]),2.6),P(s.T(*m1),4.25),P(s.T(*m2),4.25),u=3,v=2)
    s.B.g.triangle("wall",P(s.T(*p[1]),2.6),P(s.T(*p[2]),2.6),P(s.T(*m2),4.25))
    s.B.g.triangle("wall",P(s.T(*p[3]),2.6),P(s.T(*p[0]),2.6),P(s.T(*m1),4.25))
    s.box(6.29,8.3,-6.7,-2.3,2.75,2.98,"roof")                       # east porch roof (photo)
    s.box(6.29,8.25,-6.6,-2.4,0,0.3,"trim")                          # porch deck
    S=((-8.77,-8.96),(6.29,-8.96)); E=((6.29,-8.96),(6.29,2.65))
    N=((-8.77,6.3),(2.48,6.3)); W=((-8.77,6.3),(-8.77,-8.96))
    NW=((-8.34,6.3),(2.48,5.99))
    for t in (0.13,0.3,0.47): s.win(S,t,2.2,1.0,2.55,"rect")         # 3 wide S windows (photo), enlarged
    for t in (0.68,0.86): s.win(S,t,1.35,0.95,2.6,"rect")            # 2 S windows right
    # 2 large white-trimmed gabled dormers breaking the south eave (photo scale)
    for u in (-4.6,2.2):
        s.dormer(u,-8.85,"S",3.15,w=2.0,h=1.95,depth=2.6)
        s.box(u-1.12,u-0.92,-9.02,-8.8,3.15,5.1,"trim")              # dormer white cheeks/trim
        s.box(u+0.92,u+1.12,-9.02,-8.8,3.15,5.1,"trim")
        s.box(u-1.12,u+1.12,-9.02,-8.8,4.95,5.15,"trim")
    s.win(E,0.38,1.3,0.1,2.6,"door")                               # porch door, E
    s.win(E,0.72,1.1,1.1,2.4,"rect")
    for t in (0.3,0.7): s.win(N,t,1.2,1.0,2.5,"rect")
    for t in (0.25,0.6): s.win(W,t,1.25,1.0,2.5,"rect")
    # Stage-5: former NW windows floated over the empty L quadrant; put
    # windows on the real north wall of the south block + NE block east.
    s.win(((6.29,2.65),(2.39,2.65)),0.5,1.25,1.0,2.5,"rect")         # notch south wall
    s.win(((2.39,2.65),(2.48,6.3)),0.5,1.1,1.0,2.45,"rect")          # notch east wall
    s.win((p[1],p[2]),0.5,1.15,0.9,2.2,"rect")                       # cabin gable-end window
    s.win((p[0],p[1]),0.5,1.2,0.08,2.35,"door")
    s.win((p[3],p[0]),0.5,1.15,0.9,2.15,"rect")
    # Log coursing + stone foundation on the real L walls only (stage-5:
    # rectangular bands floated across the empty NW quadrant).
    LW=[((-8.77,-8.96),(6.29,-8.96)),((6.29,-8.96),(6.29,2.65)),((6.29,2.65),(2.39,2.65)),
        ((2.39,2.65),(2.48,6.3)),((2.48,6.3),(-8.77,6.3)),((-8.77,6.3),(-8.77,-8.96))]
    for a,b in LW:
        for h in (0.75,1.35,1.95,2.55,3.15): s.seg(a,b,h,h+0.15,"trim",off=0.06)
        s.seg(a,b,0,0.5,"trim",off=0.09)                              # stone foundation
    for u in range(-8,7,2): s.box(u-0.04,u+0.04,-9.12,-8.96,0.03,0.47,"roof")  # stone joints S
    for i in range(4):                                                # cabin log coursing/foundation
        a,b=p[i],p[(i+1)%4]
        for h in (0.65,1.2,1.75,2.3): s.seg(a,b,h,h+0.13,"trim",off=0.06)
        s.seg(a,b,0,0.42,"trim",off=0.09)
    for (u,v) in ((8.05,-6.35),(8.05,-2.65)): s.column(u,v,0.3,2.75,r=0.17,mat="wall")
    s.rail(((6.4,-6.5),(8.1,-6.5)),0.3,1.25,n=5)
    s.rail(((8.1,-6.5),(8.1,-2.5)),0.3,1.25,n=9)
    s.chimney(-7.2,-3.2,4.9,7.3,w=0.95,mat="wall")                   # brick chimney, W (photo)
    for h in (5.6,6.2,6.8): s.box(-7.72,-6.68,-3.72,-2.68,h,h+0.09,"trim")  # brick courses
    s.chimney(21.4,20.4,3.8,5.1,w=0.7,mat="wall")
    s.steps(((8.25,-6.6),(8.25,-2.4)),0.5,w=1.9,top=0.3,n=2)
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,"clapboard",3.8,6.4,
 "House eave 3.8/ridge 6.4 photo-estimated (Overture height 4.28 m is eave-like); cabin 2.6/4.25; stage-5 pending re-judge (judge mean 2.20).")
if __name__=="__main__":
    import shutil
    (HERE/"rounds").mkdir(exist_ok=True)
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=5,
        extras={"held":True,"stage":5,"status":"pending-rejudge","footprintProblem":"one-of-several",
                "heldReason":"pending-rejudge after stage-5 fix (judge mean 2.20); original cabin chosen among two small north cabins, second unmodelled; present footprint spacing differs from 1969 few-feet-apart homesite; anchor unverified"}))
    shutil.copyfile(HERE/"candidate.gltf",HERE/"rounds"/"stage-5.gltf")
