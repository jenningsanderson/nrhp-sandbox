#!/usr/bin/env python3
"""Milne--Bush Ranch (85003639), Rt. 1, Roswell.
Evidence read/viewed: NPS nomination Section 7 read; Photos PDF viewed (south/west elevations). Milne-Bush Ranch house+barn 200ft apart; house adobe one story irregular plan, oldest one-room pre-1884, U-shaped adobe additions c.1884, 1920s rooms, flat dirt roofs covered before 1922 by hipped roof, corner fireplaces, 6/6 window, east arched cistern wall glassed. Barn separate (not modelled). Photo: white stucco hip roof, few small windows, arched opening right.
MATCH: Score 34.6 (>=34), 118m2 OSM footprint 5.4m from point; fragment of irregular house (barn/additions outside trace). Anchor unverified.
Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u along front facade at 180deg, v outward to front (+v = front);
model envelope 14.5x11.5m centred at offset (0.0,0.0) from anchor.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="85003639"; NAME='Milne--Bush Ranch'; GERS="5346ccae-d76d-46bb-b73a-fa6c3b92e8a2"
ANG=180; EAVE=3.6; TOTAL=6.1; W=14.5; D=11.5
OU=0.0; OV=0.0
WALL=[0.82, 0.78, 0.7, 1]; ROOF=[0.5, 0.47, 0.44, 1]; ACCENT=[0.15, 0.19, 0.23, 1]; TEXTURE="stucco"
ANCHOR=(-104.49923481666667,33.43852246666666)
FOOTPRINTS=[
 {'gersId': '5346ccae-d76d-46bb-b73a-fa6c3b92e8a2', 'version': 1, 'outline': [[-104.4992419, 33.4385615], [-104.4992932, 33.4385659], [-104.4993049, 33.4384708], [-104.499167, 33.438459], [-104.4991577, 33.4385351], [-104.4992442, 33.4385425]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000bf524c94f31f5ac071e481c822b840405f47776bf41f5ac006d26aed22b84040e20e8a9cf41f5ac01f20a9cf1fb84040840f255af21f5ac085d1ac6c1fb84040fb422333f21f5ac0f5520ceb21b84040efedf19df31f5ac0fab31f2922b84040bf524c94f31f5ac071e481c822b84040",-104.49923481666667,33.43852246666666)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2; U0=OU-W2; U1=OU+W2; V0=OV-D2; V1=OV+D2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(U0,U1-2.5,V0,V1,0,EAVE)
    s.roof_hip(U0,U1-2.5,V0,V1,EAVE,TOTAL,3.0,over=0.45)
    s.walls(U1-2.5,U1,V0+1.5,V1-1.5,0,2.95,mat='trim')  # cistern wing demoted below main block
    s.walls(U0,U0+3.6,V0-2.7,V0,0,2.85,mat='roof')  # rear U-plan adobe arm, demoted addition
    s.box(U0-0.12,U0+3.72,V0-2.82,V0+0.12,2.85,3.12,mat='roof')  # flat dirt-roof cap on rear arm
    s.win(((U0,V0-2.7),(U0+3.6,V0-2.7)),0.5,0.85,1.05,2.4)  # small 6/6 sash, rear arm
    s.win(((U0+3.6,V0-2.7),(U0+3.6,V0)),0.5,0.85,1.05,2.4)  # courtyard-facing sash
    s.box(U1-2.6,U1+0.1,V0+1.4,V1-1.4,2.95,3.22,mat='roof')
    s.win(F,0.42,1.1,0.2,2.6,'door')
    for t in (0.18,0.68,0.8): s.win(F,t,1.0,1.0,2.65)  # on main-block front, not the cistern wing
    for t in (0.3,0.65):
        s.win(Lf,t,0.9,1.1,2.55); s.win(Bk,t,0.9,1.1,2.55)
    s.win(Rt,0.35,1.25,0.55,2.85,'arch'); s.win(Rt,0.65,1.25,0.55,2.85,'arch')  # glassed arched cistern wall
    s.box(U0,U0+3.2,V1-3.4,V1,0,3.05,mat='wall')  # projecting corner room: irregular evolved plan
    s.roof_hip(U0,U0+3.2,V1-3.4,V1,3.05,4.15,1.1,over=0.3)
    s.win(F,0.11,0.95,1.0,2.55)
    s.chimney(U0+1.2,V1-1.2,4.5,5.75,0.5,mat='wall')  # corner fireplaces, smaller
    s.chimney(U1-3.7,V0+1.2,4.5,5.75,0.5,mat='wall')
    s.band(U0,U1-2.5,V0,V1,0,0.5,mat='trim',off=0.12)  # thick adobe wall base
    s.band(U0,U1-2.5,V0,V1,3.3,3.6,mat='trim',off=0.08)
    s.steps(F,0.42,w=1.9,top=0.3,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'One story + hipped roof over adobe from Section 7/photo.',photo_credit='NRHP nomination Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=6,wall_color_from_stage=6))  # explicit baseColorFactor on every material
if __name__=="__main__":
    main()
