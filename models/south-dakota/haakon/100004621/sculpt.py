#!/usr/bin/env python3
"""Midland Depot (100004621) — NPS Text PDF Section 7 + embedded exterior photos (Photos PDF not digitized). 1906 C&NW Standard Combination Station, moved 1975, oriented N-S fronting Main St north; two-story station + one-story freight, gable corrugated-metal roofs, brick chimney back third of station ridge, 4/4 windows, west three-sided bay, freight sliding diagonal-board doors E/S/W, west shed dormer, MIDLAND signs N/S. Match: point-in-footprint, score 90.0, westernmost museum building; outline 9.3x23.6 m is oversize vs documented 24x72 ft (7.3x21.9 m), so stage-5 model is built at documented size centred in the envelope, restoring roof pitch at the documented 20 ft (6.1 m) ridge. Held pending re-judge."""
FOOTPRINTS=[
 {'gersId': '235b76cd-58c2-4596-8515-0eea31474590', 'version': 4, 'outline': [[-101.1565935, 44.0703925], [-101.1565975, 44.0701805], [-101.1564849, 44.0701794], [-101.1564808, 44.0703914], [-101.1565935, 44.0703925]]},
]
import sys
from pathlib import Path
REF="100004621"; NAME="Midland Depot"
GERS="235b76cd-58c2-4596-8515-0eea31474590"
ANG=0; EAVE=4.5; TOTAL=6.1
WALL=[0.55, 0.13, 0.09, 1]; ROOF=[0.62, 0.64, 0.65, 1]; ACCENT=[0.12, 0.16, 0.20, 1]; TEXTURE="clapboard"
ANCHOR=(-101.156539175, 44.07028595)
WKB="010300000001000000050000000951bea0054a59c01cb1169f02094640aa4885b1054a59c09128b4acfb08464057f43dd9034a59c02ced79a3fb084640ec9c0bc8034a59c0b775dc95020946400951bea0054a59c01cb1169f02094640"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)
# Local metres: u=east, v=north about footprint ring vertex-mean anchor.
# Documented 7.3x21.9 m centred in oversize envelope: u -3.65..3.65, v -10.95..10.95.
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4); s.B.c=s.T(0,0)
    s.prism([(-3.65,0.75),(3.65,0.75),(3.65,10.95),(-3.65,10.95)],0,EAVE,mat="wall")
    s.roof_gable(-3.65,3.65,0.75,10.95,EAVE,TOTAL,axis="v",over=0.45)
    s.prism([(-3.65,-10.95),(3.65,-10.95),(3.65,0.75),(-3.65,0.75)],0,3.0,mat="wall")
    s.roof_gable(-3.65,3.65,-10.95,0.75,3.0,4.55,axis="v",over=0.4)
    # west three-sided bay: angled side faces, narrow side windows
    s.prism([(-3.65,2.4),(-4.35,3.1),(-4.35,5.5),(-3.65,6.2)],0,2.85,mat="wall")
    s.roof_shed_u(-4.35,-3.65,2.4,6.2,2.85,3.3,over=0.12)
    s.win(((-4.35,5.5),(-4.35,3.1)),0.5,1.0,1.0,2.5)
    s.win(((-3.65,6.2),(-4.35,5.5)),0.5,0.45,1.0,2.5)
    s.win(((-4.35,3.1),(-3.65,2.4)),0.5,0.45,1.0,2.5)
    N=((3.65,10.95),(-3.65,10.95)); E=((3.65,-10.95),(3.65,10.95))
    W=((-3.65,10.95),(-3.65,-10.95)); S=((-3.65,-10.95),(3.65,-10.95))
    for t in (0.3,0.7):
        s.win(N,t,0.95,0.95,2.45); s.win(N,t,0.95,3.05,4.2)
    for v in (3.6,6.4,9.2):
        t=(v+10.95)/21.9; s.win(E,t,0.95,0.95,2.45); s.win(E,t,0.95,3.05,4.2)
    for v in (6.4,9.2,3.6):
        s.win(W,(10.95-v)/21.9,0.95,3.05,4.2)
    s.win(W,(10.95-8.8)/21.9,1.05,0.15,2.5,"door"); s.win(W,(10.95-6.6)/21.9,0.95,0.95,2.45)
    for v in (-8.0,-4.2): s.win(E,(v+10.95)/21.9,0.9,1.1,2.35)
    # red diagonal-board sliding freight doors (wall red, white trim frame + diagonal brace)
    def freight_door(seg):
        a,b=seg
        s.B.poly(s.T(*a),s.T(*b),0.5,2.7,[(-.5,0.2),(.5,0.2),(.5,2.85),(-.5,2.85)],"trim",0.06)
        s.B.poly(s.T(*a),s.T(*b),0.5,2.5,[(-.5,0.3),(.5,0.3),(.5,2.75),(-.5,2.75)],"wall",0.09)
        s.B.poly(s.T(*a),s.T(*b),0.5,2.5,[(-.5,0.35),(-.38,0.35),(.5,2.65),(.38,2.65)],"trim",0.12)
        s.B.poly(s.T(*a),s.T(*b),0.5,2.5,[(-.5,1.45),(.5,1.45),(.5,1.62),(-.5,1.62)],"trim",0.12)
    freight_door(((3.65,-7.0),(3.65,-4.3)))
    freight_door(((-3.65,-4.3),(-3.65,-7.0)))
    freight_door(((-1.35,-10.95),(1.35,-10.95)))
    for x in (-2.6,2.6): s.win(S,(x+3.65)/7.3,0.8,1.2,2.3)
    s.win(W,(10.95+1.6)/21.9,1.0,0.15,2.45,"door")
    # west shed dormer (not gabled)
    s.box(-3.1,-1.7,7.6,8.8,3.7,4.75,"wall")
    s.roof_shed_u(-3.25,-1.6,7.6,8.8,4.55,4.95,over=0.1)
    s.win(((-3.1,8.8),(-3.1,7.6)),0.5,0.7,3.85,4.6)
    s.chimney(0,7.9,4.9,6.55,w=0.85,mat="wall")
    # east ladder fire escape
    for v in (9.9,10.35): s.box(3.68,3.78,v-0.04,v+0.04,0.2,4.5,"accent")
    for z in [0.6+i*0.45 for i in range(9)]: s.box(3.68,3.78,9.9,10.35,z,z+0.05,"accent")
    s.band(-3.65,3.65,-10.95,10.95,0,0.45,mat="trim",off=0.05)
    for x in (-3.65,3.65): s.box(x-0.13,x+0.13,10.82,11.08,0,EAVE,"trim")
    # light MIDLAND sign boards with dark lettering band (not black slabs)
    s.box(-2.0,2.0,10.95,11.1,2.65,3.1,"trim"); s.box(-1.7,1.7,11.1,11.16,2.8,2.95,"accent")
    s.box(-1.5,1.5,-11.1,-10.95,3.05,3.45,"trim"); s.box(-1.25,1.25,-11.16,-11.1,3.18,3.32,"accent")
    s.box(-1.6,1.6,-11.7,-10.95,0,0.35,"trim")
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Heights: Red two-story north station at documented 7.3x21.9 m centred in oversize envelope (eave 4.5, ridge 6.1 m = documented 20 ft, photo roof pitch) + lower south freight volume, three-sided west bay, red diagonal freight doors, light MIDLAND signs. Held pending re-judge.")
if __name__=="__main__":
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=5,
        extras={"held":True,"stage":5,"footprintProblem":"oversize","heldReason":"held pending independent re-judge after stage-5 fix; footprint oversize vs documented dimensions, model centred at documented size; station/freight split inferred from photos; sign lettering band only."}))
