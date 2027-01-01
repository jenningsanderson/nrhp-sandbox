#!/usr/bin/env python3
"""Chandler Armory (91000276), Jct. of Mickey Clarkson Ave. and First St., Chandler.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-ok6-5). 1935-37 WPA Chandler Armory single-story rectangular 140x125ft native sandstone, flat-roof east section barrel-roof west section, recessed stonework projecting pilasters Art Deco, east central entrance pediment portal wide piers, narrow multiple-light hopper windows (photo).
MATCH: score 90.0 dist 0.0m; GERS 6fa99fdd-448f-4a5b-a65b-e05140072b92 v3. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0.0deg, rect u -21.12..21.12 v -18.8..18.81, front E.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="91000276"; NAME="Chandler Armory"; GERS="6fa99fdd-448f-4a5b-a65b-e05140072b92"
ANG=0.00; EAVE=6.4; TOTAL=8.6
U0=-21.12; U1=21.12; V0=-18.8; V1=18.81
WALL=[0.64, 0.54, 0.42, 1]; ROOF=[0.44, 0.42, 0.4, 1]; ACCENT=[0.26, 0.32, 0.36, 1]; TEXTURE="ashlar"
ANCHOR=(-96.87699840,35.70956208)
FOOTPRINTS=[{'gersId': '6fa99fdd-448f-4a5b-a65b-e05140072b92', 'version': 3, 'outline': [[-96.877232, 35.7097317], [-96.8772315, 35.709392], [-96.8767648, 35.7093924], [-96.8767653, 35.7097322], [-96.877232, 35.7097317]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000004dc0af91243858c09d37047dd8da414058e1968f243858c0a305685bcdda41402d921bea1c3858c0f603c35ecdda4140217134ec1c3858c085f53581d8da41404dc0af91243858c09d37047dd8da4140",-96.87699840,35.70956208)
T,_th=uv_transform(ANG)
N=((U0,V1),(U1,V1)); S=((U1,V0),(U0,V0)); W=((U0,V1),(U0,V0)); E=((U1,V0),(U1,V1))
F,Bk,Lf,Rt=E,W,N,S
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.box(U0+0.15,U1-0.15,V0+0.15,V1-0.15,EAVE-0.18,EAVE+0.12,mat='roof')
    s.band(U0,U1,V0,V1,EAVE-0.05,EAVE+0.55,mat='wall',off=0.09)
    s.win(F,0.056,1.15,1.15,3.45)
    s.win(F,0.167,1.15,1.15,3.45)
    s.win(F,0.278,1.15,1.15,3.45)
    s.win(F,0.389,1.15,1.15,3.45)
    s.win(F,0.500,1.15,1.15,3.45)
    s.win(F,0.611,1.15,1.15,3.45)
    s.win(F,0.722,1.15,1.15,3.45)
    s.win(F,0.833,1.15,1.15,3.45)
    s.win(F,0.944,1.15,1.15,3.45)
    s.win(F,0.5,1.25,0.25,2.95,'door')
    s.win(Lf,0.056,1.05,1.15,3.45)
    s.win(Lf,0.167,1.05,1.15,3.45)
    s.win(Lf,0.278,1.05,1.15,3.45)
    s.win(Lf,0.389,1.05,1.15,3.45)
    s.win(Lf,0.500,1.05,1.15,3.45)
    s.win(Lf,0.611,1.05,1.15,3.45)
    s.win(Lf,0.722,1.05,1.15,3.45)
    s.win(Lf,0.833,1.05,1.15,3.45)
    s.win(Lf,0.944,1.05,1.15,3.45)
    s.win(Rt,0.056,1.05,1.15,3.45)
    s.win(Rt,0.167,1.05,1.15,3.45)
    s.win(Rt,0.278,1.05,1.15,3.45)
    s.win(Rt,0.389,1.05,1.15,3.45)
    s.win(Rt,0.500,1.05,1.15,3.45)
    s.win(Rt,0.611,1.05,1.15,3.45)
    s.win(Rt,0.722,1.05,1.15,3.45)
    s.win(Rt,0.833,1.05,1.15,3.45)
    s.win(Rt,0.944,1.05,1.15,3.45)
    s.win(Bk,0.056,1.05,1.15,3.45)
    s.win(Bk,0.167,1.05,1.15,3.45)
    s.win(Bk,0.278,1.05,1.15,3.45)
    s.win(Bk,0.389,1.05,1.15,3.45)
    s.win(Bk,0.500,1.05,1.15,3.45)
    s.win(Bk,0.611,1.05,1.15,3.45)
    s.win(Bk,0.722,1.05,1.15,3.45)
    s.win(Bk,0.833,1.05,1.15,3.45)
    s.win(Bk,0.944,1.05,1.15,3.45)
    s.box(U0,U0+24.0,V0,V1,6.4,7.0,mat='roof')
    for i in range(7):
     v=V0+2.0+i*(V1-V0-4.0)/6; s.box(U0+1.0,U0+23.0,v-0.55,v+0.55,7.0,8.15-abs(i-3)*0.28,mat='roof')
    s.box(U1-0.4,U1+1.5,-4.2,4.2,0,7.5,mat='wall'); s.pyramid(U1+0.55,0,1.15,4.5,7.5,8.8,mat='wall')
    s.win(((U1+1.5,-4.2),(U1+1.5,4.2)),0.5,2.2,0.4,3.8,'door')
    for t in (0.16,0.84): s.win(((U1+1.5,-4.2),(U1+1.5,4.2)),t,0.85,1.2,4.6)
    for i in range(10):
     v=V0+1.8+i*(V1-V0-3.6)/9; s.box(U1-0.25,U1+0.35,v-0.45,v+0.45,0,6.9,mat='wall')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.4m/total 8.6m from nomination form, photo proportion and footprint height 5.146136283874512.",photo_credit="NRHP nomination Text/Photos PDF (cache-ok6-5)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
