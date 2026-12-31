#!/usr/bin/env python3
"""Poe, Bessie, Hall (81000464), Murray State College campus, Tishomingo.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-ok2-1). 1917-19 Bessie Poe Hall dormitory, Murray State College: 4-story simplified Queen Anne, sand pebble stucco, red brick first story + window trim, half-timber in stucco on 4th floor, six gables with finials, eyebrow windows, skylight, two red brick chimneys, composition roof, front porch with red brick step banisters. Photo: symmetrical long facade, paired windows, two prominent cross-gables, half-timber band between, central porch/entry, chimneys at one end.
MATCH: score 90 point-in-footprint area 335.9m2; footprint 27.2m N-S x 12.4m, long facade east. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at -89.5deg from east; model rect u[-13.6,13.6] v[-6.2,6.2] m about anchor.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="81000464"; NAME='Poe, Bessie, Hall'; GERS="1ba2c7ea-2dd9-442a-a9a0-10dd3cf7d951"
ANG=-89.5; EAVE=11.0; TOTAL=14.6
U0,U1,V0,V1=-13.6,13.6,-6.2,6.2
WALL=[0.78, 0.7, 0.58, 1]; ROOF=[0.38, 0.34, 0.32, 1]; ACCENT=[0.45, 0.25, 0.2, 1]; TEXTURE="stucco"
ANCHOR=(-96.67825475,34.22472915)
FOOTPRINTS=[
 {'gersId': '1ba2c7ea-2dd9-442a-a9a0-10dd3cf7d951', 'version': 4, 'outline': [[-96.678323, 34.2248518], [-96.6783206, 34.2246056], [-96.6781865, 34.2246065], [-96.6781889, 34.2248527], [-96.678323, 34.2248518]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000fa47dfa4692b58c02fb99bf1c71c4140004dce9a692b58c0cd3f55e0bf1c4140ad855968672b58c009fce1e7bf1c4140a7806a72672b58c06a7528f9c71c4140fa47dfa4692b58c02fb99bf1c71c4140",-96.67825475,34.22472915)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing / Stage 2: openings / Stage 3: materials+features
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_hip(U0,U1,V0,V1,EAVE,TOTAL,5.0,over=0.45)
    [s.win(F,t,1.5,h,h+1.9) for t in (0.12,0.27,0.42,0.58,0.73,0.88) for h in (1.0,4.2,7.4)]  # east front (+v) paired bays, 3 floors
    [s.win(Bk,t,1.3,h,h+1.9) for t in (0.15,0.35,0.5,0.65,0.85) for h in (1.0,4.2,7.4)]  # west rear
    [s.win(Rt,t,1.2,h,h+1.9) for t in (0.3,0.7) for h in (1.0,4.2,7.4)]  # north end
    [s.win(Lf,t,1.2,h,h+1.9) for t in (0.3,0.7) for h in (1.0,4.2,7.4)]  # south end
    s.win(F,0.5,1.7,0.3,2.9,'door')
    s.band(U0,U1,V0,V1,0,3.1,mat='accent',off=0.05)  # red brick first story
    s.band(U0,U1,V0,V1,9.6,11.0,mat='trim',off=0.06)  # half-timber 4th-floor band (timber pattern simplified)
    s.dormer(-8.5,V1,'N',9.7,w=3.4,h=2.0,depth=2.4); s.dormer(8.5,V1,'N',9.7,w=3.4,h=2.0,depth=2.4)  # cross-gables
    [s.win(F,t,1.1,9.9,11.3) for t in (0.38,0.5,0.62)]  # half-timber floor windows
    s.roof_shed_v(-4.5,4.5,V1,V1+2.0,3.45,3.15)  # front porch roof
    [s.column(u,V1+1.8,0,3.15,0.13,mat='accent') for u in (-4.2,-1.4,1.4,4.2)]
    s.chimney(10.5,-2,12.0,15.6,0.9,mat='accent'); s.chimney(12.0,2.5,12.0,15.6,0.9,mat='accent')
    # stage5: six gables total (2 front + 2 rear + 2 end), finials, eyebrow windows, half-timber uprights
    s.dormer(-8.5,V0,'S',9.7,w=3.4,h=2.0,depth=2.4); s.dormer(8.5,V0,'S',9.7,w=3.4,h=2.0,depth=2.4)
    s.dormer(U0,0,'W',9.7,w=3.0,h=1.9,depth=2.2); s.dormer(U1,0,'E',9.7,w=3.0,h=1.9,depth=2.2)
    for uu in (-8.5,8.5):
     s.column(uu,V1+0.1,13.4,14.3,0.06,mat='accent'); s.column(uu,V0-0.1,13.4,14.3,0.06,mat='accent')
    for t in (0.32,0.5,0.68): s.win(F,t,1.6,11.55,12.15,'arch')  # eyebrow windows, front roof
    for i in range(13): s.box(-12+i*2.0-0.09,-12+i*2.0+0.09,V1-0.02,V1+0.1,9.6,11.0,mat='accent')
    s.box(-3,3,-1.2,1.2,14.15,14.45,mat='accent')  # skylight
    s.steps(F,0.5,w=3.0,top=0.6,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 11.0m/total 14.6m from nomination dimensions/storeys + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
