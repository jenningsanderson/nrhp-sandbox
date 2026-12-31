#!/usr/bin/env python3
"""Massey, Louise, House (85001544), 209 W. Alameda St., Roswell.
Evidence read/viewed: NPS nomination Section 7 read; Photos PDF viewed (looking north). Louise Massey House c.1925 Gable-with-Box, wood frame stucco, front gable partially obscured by porch roof, original chimney/fireplace, fence/porch cover/brick flower bed added 1950s. Photo: wide one-story house, side-gable main roof + front gable, full porch, chimney left, garage right rear.
MATCH: Assumptive nearest <=25m: 429m2 L-shaped footprint 12.4m north of point; nomination bounds property south by W. Alameda St (house north side, front south, photo looking north) — road evidence rejects 90m2 candidate south of street. Footprint oversize/merged with rear structures; model house in southern part, offset south in frame. Anchor unverified.
Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u along front facade at 180deg, v outward to front (+v = front);
model envelope 16.5x10.5m centred at offset (0,-6.0) from anchor.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="85001544"; NAME='Massey, Louise, House'; GERS="c8b44b1b-cc9e-40e3-8c50-a166b6a40ad2"
ANG=180; EAVE=3.7; TOTAL=7.1; W=16.5; D=10.5
OU=0; OV=-6.0
WALL=[0.84, 0.8, 0.72, 1]; ROOF=[0.52, 0.5, 0.48, 1]; ACCENT=[0.15, 0.19, 0.23, 1]; TEXTURE="stucco"
ANCHOR=(-104.52548309999999,33.39909316666667)
FOOTPRINTS=[
 {'gersId': 'c8b44b1b-cc9e-40e3-8c50-a166b6a40ad2', 'version': 4, 'outline': [[-104.5253938, 33.3992531], [-104.5254997, 33.3992516], [-104.5254963, 33.3990846], [-104.525562, 33.3990837], [-104.5255592, 33.3989418], [-104.5253876, 33.3989442]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000070000005b21510da0215ac0cfa9bfb91ab34040b3637ec9a1215ac016702aad1ab34040d1aa3bbba1215ac02bab443415b340404d81cccea2215ac0efeeb72c15b340402a070ec3a2215ac0f200608610b3404055ee4ff39f215ac0e6f6819a10b340405b21510da0215ac0cfa9bfb91ab34040",-104.52548309999999,33.39909316666667)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2; U0=OU-W2; U1=OU+W2; V0=OV-D2; V1=OV+D2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(U0,U1,V0+2.9,V1,0,EAVE)  # stucco core reads first
    s.roof_gable(U0,U1,V0+2.9,V1,EAVE,TOTAL-1.0,axis='u',over=0.45)  # side-gable main roof
    s.walls(U0+1.0,U1-1.0,V0,V0+2.9,0,2.85,mat='roof')  # merged rear structures demoted as addition
    s.roof_shed_v(U0+1.0,U1-1.0,V0,V0+2.9,2.85,3.35)
    s.box(OU-3.7,OU+3.7,V1-2.6,V1,0,5.05,mat='wall')  # proud front-gable wall plane over porch roof
    s.roof_gable(OU-3.7,OU+3.7,V0+2.9,V1,5.05,TOTAL,axis='v',over=0.4)  # front gable at full scale
    s.win(F,0.5,1.15,0.2,2.7,'door')
    for t in (0.18,0.34,0.66,0.82): s.win(F,t,1.2,0.85,2.75)
    Lf=((U0,V0+2.9),(U0,V1)); Rt=((U1,V1),(U1,V0+2.9))  # core side walls
    for t in (0.35,0.65):
        s.win(Lf,t,1.05,0.95,2.7); s.win(Rt,t,1.05,0.95,2.7)
        s.win(((U1-1.0,V0),(U0+1.0,V0)),t,0.8,1.05,2.35)  # small sash on demoted rear addition
    s.box(U0+0.5,U1-0.5,V1,V1+1.9,0,0.3,mat='trim')
    s.box(U0+0.5,U1-0.5,V1,V1+2.05,2.9,3.2,mat='roof')
    for i in range(5): s.column(U0+1.2+i*(W-2.4)/4,V1+1.75,0.3,2.9,0.11)
    s.box(U0+0.5,U1-0.5,V1+1.6,V1+2.05,2.62,2.9,mat='trim')  # porch beam
    s.win(F,0.5,1.05,4.15,5.55)  # front-gable window, enlarged
    s.box(OU-3.85,OU+3.85,V1-0.12,V1+0.12,3.55,3.82,mat='trim')  # gable base trim over porch roof
    s.chimney(U0+2.2,OV+1.2,5.2,7.3,0.65,mat='wall')
    s.steps(F,0.5,w=2.2,top=0.3,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'One story + gables from Section 7/photo.',photo_credit='NRHP nomination Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=6,wall_color_from_stage=6))  # explicit baseColorFactor on every material
if __name__=="__main__":
    main()
