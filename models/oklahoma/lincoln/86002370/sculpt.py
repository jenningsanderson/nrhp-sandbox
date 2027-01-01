#!/usr/bin/env python3
"""Hughes, George, House (86002370), 308 W. Fifth St., Stroud.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-ok6-5). Two-story George Hughes Home approx 28x28ft hipped roof clapboard, Craftsman porch four square brick columns tapered wood posts, one-story hipped bay+exterior brick chimney west, 3/1 windows, stained glass square (photo).
MATCH: score 90.0 dist 0.0m; GERS 5ec63b3b-946f-414d-a618-64cc6a3bfae3 v1. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0.0deg, rect u -5.4..5.4 v -6.92..6.93, front N.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="86002370"; NAME="Hughes, George, House"; GERS="5ec63b3b-946f-414d-a618-64cc6a3bfae3"
ANG=0.00; EAVE=6.2; TOTAL=9.0
U0=-5.4; U1=5.4; V0=-6.92; V1=6.93
WALL=[0.86, 0.82, 0.74, 1]; ROOF=[0.42, 0.38, 0.34, 1]; ACCENT=[0.52, 0.3, 0.24, 1]; TEXTURE="clapboard"
ANCHOR=(-96.65684988,35.75089363)
FOOTPRINTS=[{'gersId': '5ec63b3b-946f-414d-a618-64cc6a3bfae3', 'version': 1, 'outline': [[-96.6569097, 35.7508336], [-96.6567944, 35.750831], [-96.6567901, 35.7509536], [-96.6569053, 35.7509563], [-96.6569097, 35.7508336]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000367bfbce0a2a58c0755ebe501be041408a0c61eb082a58c057e9ee3a1be041408af557d9082a58c02068603f1fe041406c0487bc0a2a58c0d29c06561fe04140367bfbce0a2a58c0755ebe501be04140",-96.65684988,35.75089363)
T,_th=uv_transform(ANG)
N=((U0,V1),(U1,V1)); S=((U1,V0),(U0,V0)); W=((U0,V1),(U0,V0)); E=((U1,V0),(U1,V1))
F,Bk,Lf,Rt=N,S,W,E
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_hip(U0,U1,V0,V1,EAVE,TOTAL,min(U1-U0,V1-V0)*0.34,over=0.45)
    s.win(Lf,0.167,1.0,1.05,2.95); s.win(Lf,0.167,1.0,4.15,5.65)
    s.win(Lf,0.500,1.0,1.05,2.95); s.win(Lf,0.500,1.0,4.15,5.65)
    s.win(Lf,0.833,1.0,1.05,2.95); s.win(Lf,0.833,1.0,4.15,5.65)
    s.win(Rt,0.167,1.0,1.05,2.95); s.win(Rt,0.167,1.0,4.15,5.65)
    s.win(Rt,0.500,1.0,1.05,2.95); s.win(Rt,0.500,1.0,4.15,5.65)
    s.win(Rt,0.833,1.0,1.05,2.95); s.win(Rt,0.833,1.0,4.15,5.65)
    s.win(Bk,0.167,1.0,1.05,2.95); s.win(Bk,0.167,1.0,4.15,5.65)
    s.win(Bk,0.500,1.0,1.05,2.95); s.win(Bk,0.500,1.0,4.15,5.65)
    s.win(Bk,0.833,1.0,1.05,2.95); s.win(Bk,0.833,1.0,4.15,5.65)
    s.box(U0-0.5,U1+0.5,V1,V1+2.7,3.15,3.45,mat='roof')
    for i in range(4):
     u=U0+0.8+i*(U1-U0-1.6)/3; s.box(u-0.38,u+0.38,V1+2.05,V1+2.65,0,1.15,mat='accent'); s.column(u,V1+2.35,1.15,3.15,0.17,mat='trim')
    s.box(U0-0.5,U1+0.5,V1+2.35,V1+2.7,0,0.95,mat='accent')
    s.win(F,0.42,1.25,0.35,3.0,'door'); s.steps(F,0.42,w=2.3,top=0.65,n=4)
    s.box(U0-1.8,U0+0.2,-2.4,2.4,0,3.3,mat='wall'); s.roof_hip(U0-1.8,U0+0.2,-2.4,2.4,3.3,4.5,1.0,over=0.2)
    s.chimney(U0-0.5,3.6,0,8.6,0.95,mat='accent')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.2m/total 9.0m from nomination form, photo proportion and footprint height None.",photo_credit="NRHP nomination Text/Photos PDF (cache-ok6-5)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
