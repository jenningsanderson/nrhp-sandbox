#!/usr/bin/env python3
"""Burke--Berryman House (04000984), 418 Cheney St., Reno.
Evidence read/viewed: 1-story wood frame rectangular rock foundation, hipped roof, porch under front gable 2/3 facade simplified entablature steps west, composition shingles, horizontal siding corner boards, shallow bay 3 multi-over-one diamond-lattice windows, door single light, porch gable diamond window, east/west bays, enclosed rear porch. Photo1 white 1-story hip roof porch right.
MATCH: Top 6a1a901c score27.0 dist13.0m area90m2 assumptive <=25m; 259m2 OSM candidate likely includes neighbours, rejected.
Frame: u at 0deg from east, u -4.9..4.9m, v -4.6..4.6m, front +v unless body notes otherwise.
Anchor = footprint ring vertex-mean (-119.802521025, 39.518498925), never the NRHP point.
No arguments; writes candidate.gltf beside itself. No generator, no photo textures.
Stage-5 fix round applied against independent judge HELD verdict (stage-3 mean 3.10); pending independent re-judge. Fix agent ce97b4f7-250e-442e-b7aa-ee16cf143927.
"""
import math, sys
from pathlib import Path
REF="04000984"; NAME='Burke--Berryman House'; GERS="6a1a901c-52e9-411c-9d87-ff98b573dd72"
ANG=0; EAVE=3.7; TOTAL=6.1
U0,U1,V0,V1=-4.9,4.9,-4.6,4.6
WALL=[0.9, 0.87, 0.8, 1]; ROOF=[0.36, 0.33, 0.3, 1]; ACCENT=[0.6, 0.52, 0.42, 1]; TEXTURE="clapboard"
ANCHOR=(-119.802521025,39.518498925)
FOOTPRINTS=[
 {'gersId': '6a1a901c-52e9-411c-9d87-ff98b573dd72', 'version': 3, 'outline': [[-119.8024656, 39.518456], [-119.8024632, 39.5185396], [-119.8025775, 39.5185417], [-119.8025778, 39.5184584], [-119.8024656, 39.518456]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000900aad985bf35dc01e3526c45cc24340960f9c8e5bf35dc028d76f815fc2434059c0046e5df35dc05e8e0d935fc24340b8df466f5df35dc0122b48d85cc24340900aad985bf35dc01e3526c45cc24340",*ANCHOR)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_hip(U0,U1,V0,V1,EAVE,TOTAL,3.4,over=.5)
    s.roof_gable(-4.6,1.8,V1-.4,V1+2.0,3.3,5.0,axis='v',over=.35,gable='trim')  # open porch
    s.box(-4.6,1.8,V1,V1+2.0,0,.55,mat='trim')
    for u in (-4.4,-2.9,-1.4,.1,1.6): s.box(u-.11,u+.11,V1+1.74,V1+1.96,.55,3.08,mat='trim')
    s.box(-4.62,1.82,V1+1.68,V1+2.02,3.02,3.32,mat='trim')
    s.box(-4.62,-4.38,V1,V1+2.02,3.02,3.32,mat='trim'); s.box(1.58,1.82,V1,V1+2.02,3.02,3.32,mat='trim')
    s.rail(((-4.5,V1+1.9),(-4.5,V1+.2)),.55,1.35,n=5); s.rail(((1.7,V1+.2),(1.7,V1+1.9)),.55,1.35,n=5)
    s.steps(((-4.6,V1+.2),(-4.6,V1+1.8)),.5,w=1.5,top=.55,n=3)
    s.walls(2.2,4.6,V1-.6,V1+.7,0,3.2,sides='NESW')  # shallow front bay
    for t in (.2,.5,.8):
        s.win(((2.2,V1+.7),(4.6,V1+.7)),t,.75,1.15,2.95)
        s.B.poly(s.T(2.2,V1+.7),s.T(4.6,V1+.7),t,.62,
                 [(0,2.88),(.5,2.42),(0,1.96),(-.5,2.42)],"trim",0.11)  # diamond lattice
    s.win(F,.28,1.05,.55,2.95,'door')
    s.B.poly(s.T(-4.6,V1+2.0),s.T(1.8,V1+2.0),.5,.85,
             [(0,4.72),(.5,4.22),(0,3.72),(-.5,4.22)],"accent",0.10)  # diamond gable window
    s.B.poly(s.T(-4.6,V1+2.0),s.T(1.8,V1+2.0),.5,.5,
             [(0,4.52),(.5,4.22),(0,3.92),(-.5,4.22)],"trim",0.12)
    for u in (U0,U1):
        s.box(u-.09,u+.09,V1-.02,V1+.14,0,EAVE,mat='trim'); s.box(u-.09,u+.09,V0-.14,V0+.02,0,EAVE,mat='trim')
    s.band(U0,U1,V0,V1,0,.55,mat='accent',off=.06)
    for t in (.2,.5,.8): s.win(Bk,t,.95,1.15,2.9)
    for seg in (Lf,Rt):
        s.win(seg,.35,.95,1.15,2.9); s.win(seg,.7,.8,1.35,2.75)
    s.chimney(1.5,-1,5.2,6.9,.55,mat='accent')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Eave 3.7m/total 6.1m from nomination form, photo proportion and Overture height 6.234111785888672.",
 photo_credit="NRHP nomination Photos PDF / substitute source in README")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",
          extras={"held":True,"heldReason":"stage-5 fix applied; pending independent re-judge (stage-3 HELD mean 3.10)"}))
if __name__=="__main__":
    main()
