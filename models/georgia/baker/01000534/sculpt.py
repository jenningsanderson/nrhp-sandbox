#!/usr/bin/env python3
"""Notchaway Baptist Church and Cemetery (01000534), Jct. of GA 91 and GA 253, Newton.
Evidence read/viewed: NPS nomination Section 7 + Photos 2 and 4. 1896 one-story
front-gable wood church, steep gable-front roof, overhanging eaves, wide cornice,
brackets/modillions, weatherboard, 2/2 windows with original shutters, two front
doors with transoms, diamond gable vent, concrete-block foundation; 1960 rear-ell
(east in footprint) and smaller 1977 rear (north) addition, both lower.
MATCH: only candidate, score 28.0, dist 12.0m, area 279.4m2, Microsoft ML; footprint
shape (nave + east ell + north addition) converges with nomination, identity_held
flagged (score <34, no road-name evidence in match data). Anchor=vertex-mean.
Frame: u east-southeast at -1.4deg, v north-northeast; front gable at -v (south).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="01000534"; NAME="Notchaway Baptist Church and Cemetery"; GERS="f55c323f-2ec8-49e6-9aaa-8d276ff9db0c"
ANG=-1.4; EAVE=4.8; TOTAL=8.2; W=18.76; D=24.44
WALL=[0.93, 0.92, 0.88, 1]; ROOF=[0.32, 0.32, 0.34, 1]; ACCENT=[0.16, 0.18, 0.16, 1]; TEXTURE="clapboard"
ANCHOR=(-84.51737988,31.19150318)
FOOTPRINTS=[
 {'gersId': 'f55c323f-2ec8-49e6-9aaa-8d276ff9db0c', 'version': 4, 'outline': [[-84.5174778, 31.1913698], [-84.5173774, 31.1913677], [-84.5173736, 31.1915015], [-84.5172771, 31.1914995], [-84.5172756, 31.1915523], [-84.5173935, 31.1915547], [-84.5173926, 31.1915891], [-84.5174714, 31.1915908], [-84.5174778, 31.1913698]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000fcd9345b1e2155c02b71789cfd303f40212c19b61c2155c0c0023d79fd303f4015f428a61c2155c08ca2073e06313f4010de68111b2155c04ab3791c06313f4034411e0b1b2155c03df94f9209313f406e6aa0f91c2155c025e593ba09313f40500cdaf51c2155c024c5b6fb0b313f4062e75c401e2155c0e8363c180c313f40fcd9345b1e2155c02b71789cfd303f40",-84.51737988,31.19150318)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-8.96,0.6,-14.97,5.66,0,4.8)  # 1896 nave
    s.roof_gable(-8.96,0.6,-14.97,5.66,4.8,8.2,axis='v',over=0.45)
    s.walls(0.6,9.79,-0.17,5.67,0,3.4)  # 1960 rear ell (east)
    s.roof_hip(0.6,9.79,-0.17,5.67,3.4,4.7,2.2,over=0.35)
    s.walls(-8.95,-1.44,5.66,9.47,0,3.1)  # 1977 rear addition
    s.roof_shed_v(-8.95,-1.44,5.66,9.47,3.6,3.1,over=0.3)
    # Stage 2: openings/features
    F=((0.6,-14.97),(-8.96,-14.97)); W=((-8.96,5.66),(-8.96,-14.97))
    E=((0.6,-14.97),(0.6,-0.17)); EE=((9.79,-0.17),(9.79,5.67)); ES=((9.79,-0.17),(0.6,-0.17))
    for t in (0.28,0.72):
        s.win(F,t,1.1,0.2,2.7,'door'); s.win(F,t,1.1,2.78,3.18)  # door + transom
    def shutter(seg,t,w=0.95,h0=1.2,h1=3.4):  # dark original shutters, Photos 4-6
        L=math.hypot(seg[1][0]-seg[0][0],seg[1][1]-seg[0][1])
        for sg in (-1,1):
            tt=t+sg*(w/2+0.30)/L
            s.B.poly(s.T(*seg[0]),s.T(*seg[1]),tt,0.52,[(-.5,h0),(.5,h0),(.5,h1),(-.5,h1)],"accent",0.06)
    for t in (0.16, 0.38, 0.60, 0.82): s.win(W,t,0.95,1.2,3.4); shutter(W,t)
    for t in (0.25, 0.55, 0.85): s.win(E,t,0.95,1.2,3.4); shutter(E,t)
    for t in (0.3, 0.7): s.win(EE,t,0.9,1.1,2.8); shutter(EE,t,0.9,1.1,2.8)
    for t in (0.3, 0.65): s.win(ES,t,0.9,1.1,2.8); shutter(ES,t,0.9,1.1,2.8)
    s.win(((-1.44,9.47),(-8.95,9.47)),0.5,0.9,1.1,2.6)
    # Stage 3: materials/refinement
    # Stage 5 fix (judge largest): true diamond vent, painted lettering, shutters above
    s.B.poly(s.T(*F[0]),s.T(*F[1]),0.5,1.15,[(0,5.35),(.5,6.25),(0,7.15),(-.5,6.25)],"trim",0.06)
    s.B.poly(s.T(*F[0]),s.T(*F[1]),0.5,0.92,[(0,5.52),(.5,6.25),(0,6.98),(-.5,6.25)],"accent",0.09)
    for row,(yy,nn,ww) in enumerate(((4.08,9,0.30),(3.72,7,0.22),(3.42,8,0.18))):  # painted-on-white lettering dashes, Photo 3 (no sign board)
        for i in range(nn):
            s.B.poly(s.T(*F[0]),s.T(*F[1]),0.5+(i-(nn-1)/2)*0.045,ww,[(-.5,yy),(.5,yy),(.5,yy+0.20),(-.5,yy+0.20)],"accent",0.06)
    s.band(-8.96,0.6,-14.97,5.66,4.52,4.82,mat='trim',off=0.09)  # wide cornice
    s.brackets(F,4.52,n=8); s.brackets(W,4.52,n=10)  # modillions under eaves
    s.band(-8.96,0.6,-14.97,5.66,0,0.45,mat='accent',off=0.05)  # concrete-block foundation
    for u in (-8.96,0.6): s.box(u-0.09,u+0.09,-15.05,-14.9,0,4.8,mat='trim')  # corner boards
    s.steps(F,0.28,w=1.6,top=0.25,n=2); s.steps(F,0.72,w=1.6,top=0.25,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.8m/total 8.2m from nomination form + photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
