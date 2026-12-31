#!/usr/bin/env python3
"""Gymnasium (86001142), First St., Kingman.
Evidence: 1936 WPA Moderne gymnasium 200x90ft 1 story concrete brick stucco, lamella roof (only lamella roof in Kingman) flush parapet, multi-lite awning windows, double metal doors, Art Deco geometric design at entry, unique buttresses, rear addition, part of high-school complex. Form+photo read/viewed.
MATCH: Point-in-footprint score90 dist0 area978.4m2; margin 65. Lamella barrel approximated by shallow hip. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 43.8m at -6.4deg, v depth 22.8m, front facade at +v unless noted in stage-3 comments.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="86001142"; NAME="Gymnasium"; GERS="bb0bee0e-1593-4ca2-a0c6-f7ca23b269ee"
ANG=-6.4; EAVE=6.8; TOTAL=9.45; W=43.8; D=22.8
WALL=[0.8, 0.76, 0.68, 1]; ROOF=[0.52, 0.5, 0.47, 1]; ACCENT=[0.36, 0.31, 0.26, 1]; TEXTURE="stucco"
ANCHOR=(-114.05845925,35.19157155)
FOOTPRINTS=[
 {'gersId': 'bb0bee0e-1593-4ca2-a0c6-f7ca23b269ee', 'version': 2, 'outline': [[-114.0581307, 35.1916609], [-114.0586033, 35.1917047], [-114.0586273, 35.1915533], [-114.0586152, 35.1915523], [-114.0586228, 35.1914992], [-114.0581562, 35.1914589], [-114.0581307, 35.1916609]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000700000031d9d369b8835cc002b6285888984140033c0e28c0835cc0a87e94c789984140c709b88cc0835cc06f788bd1849841401bc3f759c0835cc09efc27c9849841403233d879c0835cc0e79ab80b83984140d143c8d4b8835cc09a03a9b98198414031d9d369b8835cc002b6285888984140",-114.05845925,35.19157155)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    # lamella barrel vault built in stage 5 (arc strips)
    # Stage 2: openings/features (on modelled walls)
    s.win(F,0.14,1.5,3.4,5.8,'rect')
    s.win(F,0.3,1.5,3.4,5.8,'rect')
    s.win(F,0.7,1.5,3.4,5.8,'rect')
    s.win(F,0.86,1.5,3.4,5.8,'rect')
    s.win(F,0.5,1.15,0.25,2.45,'door')
    s.win(Lf,0.14,1.5,3.4,5.8,'rect')
    s.win(Lf,0.29,1.5,3.4,5.8,'rect')
    s.win(Lf,0.43,1.5,3.4,5.8,'rect')
    s.win(Lf,0.57,1.5,3.4,5.8,'rect')
    s.win(Lf,0.71,1.5,3.4,5.8,'rect')
    s.win(Lf,0.86,1.5,3.4,5.8,'rect')
    s.win(Rt,0.14,1.5,3.4,5.8,'rect')
    s.win(Rt,0.29,1.5,3.4,5.8,'rect')
    s.win(Rt,0.43,1.5,3.4,5.8,'rect')
    s.win(Rt,0.57,1.5,3.4,5.8,'rect')
    s.win(Rt,0.71,1.5,3.4,5.8,'rect')
    s.win(Rt,0.86,1.5,3.4,5.8,'rect')
    s.win(Bk,0.2,1.5,3.4,5.8,'rect')
    s.win(Bk,0.4,1.5,3.4,5.8,'rect')
    s.win(Bk,0.6,1.5,3.4,5.8,'rect')
    s.win(Bk,0.8,1.5,3.4,5.8,'rect')
    # Stage 3: materials/refinement + documented features
    for i in range(7):  # buttresses along long sides
        u=-W2+2.5+i*(W-5)/6
        s.box(u-0.45,u+0.45,D2,D2+0.85,0,5.6,mat='wall'); s.box(u-0.45,u+0.45,-D2-0.85,-D2,0,5.6,mat='wall')
    s.box(-3.4,3.4,D2,D2+0.7,0,6.9,mat='wall')  # Deco entry block
    s.win(F,0.5,2.2,0.3,3.4,'door'); s.win(F,0.5,2.6,3.9,6.2)
    for u in (-2.4,2.4): s.box(u-0.3,u+0.3,D2+0.7,D2+0.95,0.3,6.6,mat='trim')  # Deco piers
    s.band(-W2,W2,-D2,D2,6.45,6.8,mat='trim',off=0.09)
    # Stage 5 fix: lamella barrel vault (segmented arc strips) + arched ends
    import math as _m
    for i in range(14):
        v0=-D2+i*D/14; v1=-D2+(i+1)*D/14
        h0=EAVE+2.55*_m.cos(_m.pi/2*(v0/D2))**1.15; h1=EAVE+2.55*_m.cos(_m.pi/2*(v1/D2))**1.15
        s.B.roof_quad('roof',(s.T(-W2-0.3,v0),h0),(s.T(W2+0.3,v0),h0),(s.T(W2+0.3,v1),h1),(s.T(-W2-0.3,v1),h1))  # lamella arc strip
    for sx in (-1,1):  # stepped arched gable ends
        for i in range(7):
            v=-D2+1.6+i*(D-3.2)/6; hh=EAVE+2.45*_m.cos(_m.pi/2*(v/D2))**1.15
            s.box(sx*W2-0.3,sx*W2+0.3,v-1.55,v+1.55,EAVE-0.2,hh,mat='wall')
    s.band(-W2,W2,-D2,D2,6.35,6.85,mat='trim',off=0.18)  # flush parapet
    for u in (-2.4,0,2.4): s.box(u-0.32,u+0.32,D2+0.65,D2+1.0,0.3,6.7,mat='accent')  # Deco piers enlarged
    s.box(-3.6,3.6,D2+0.6,D2+0.95,5.9,6.7,mat='accent')  # Deco geometric entry panel
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.8m/total 9.4m from nomination form stories + photo proportion; Overture height 4.740848541259766 not relied on.",photo_credit="NRHP nomination Photos PDF / inventory form")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
