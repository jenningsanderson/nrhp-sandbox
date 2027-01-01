#!/usr/bin/env python3
"""Prague City Hall and Jail (98000732), 1116 Jim Thorpe Blvd., Prauge.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-ok6-5). One-story brick Mission/Spanish Colonial Revival Prague City Hall+Jail, flat roof stone coping, west facade symmetrical Mission parapet pinnacle finial name plate, vestibule Mission parapet cartouche exposed rafters shingle roof, metal casement windows brick headers/sills (photo side).
MATCH: score 90.0 dist 0.0m; GERS 5688e76e-b3a7-40ae-b080-d335f15d4a32 v4. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0.0deg, rect u -17.24..10.81 v -9.58..8.81, front W.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="98000732"; NAME="Prague City Hall and Jail"; GERS="5688e76e-b3a7-40ae-b080-d335f15d4a32"
ANG=0.00; EAVE=4.3; TOTAL=5.6
U0=-17.24; U1=10.81; V0=-9.58; V1=8.81
WALL=[0.6, 0.36, 0.28, 1]; ROOF=[0.42, 0.4, 0.38, 1]; ACCENT=[0.86, 0.8, 0.68, 1]; TEXTURE="brick"
ANCHOR=(-96.68540195,35.48813742)
FOOTPRINTS=[{'gersId': '5688e76e-b3a7-40ae-b080-d335f15d4a32', 'version': 4, 'outline': [[-96.6852838, 35.4882171], [-96.6853696, 35.4882167], [-96.6853695, 35.4882036], [-96.6855921, 35.4882027], [-96.6855913, 35.4880782], [-96.6853634, 35.4880792], [-96.6853632, 35.4880508], [-96.6852827, 35.4880511], [-96.6852838, 35.4882171]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000a15e95b0db2b58c08aecdee57dbe41400c6b7418dd2b58c037ee83e27dbe4140410b0918dd2b58c00de59f747dbe414057f9afbde02b58c0d228136d7dbe414004fb54bae02b58c0fd71b15879be4140063873fedc2b58c0ceed146179be414071789cfddc2b58c0b164d87278be4140ef40f8abdb2b58c06fa35c7578be4140a15e95b0db2b58c08aecdee57dbe4140",-96.68540195,35.48813742)
T,_th=uv_transform(ANG)
N=((U0,V1),(U1,V1)); S=((U1,V0),(U0,V0)); W=((U0,V1),(U0,V0)); E=((U1,V0),(U1,V1))
F,Bk,Lf,Rt=W,E,S,N
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.box(U0+0.15,U1-0.15,V0+0.15,V1-0.15,EAVE-0.18,EAVE+0.12,mat='roof')
    s.band(U0,U1,V0,V1,EAVE-0.05,EAVE+0.55,mat='wall',off=0.09)
    s.win(F,0.167,1.15,1.15,3.45)
    s.win(F,0.500,1.15,1.15,3.45)
    s.win(F,0.833,1.15,1.15,3.45)
    s.win(F,0.5,1.25,0.25,2.95,'door')
    s.win(Lf,0.071,1.05,1.15,3.45)
    s.win(Lf,0.214,1.05,1.15,3.45)
    s.win(Lf,0.357,1.05,1.15,3.45)
    s.win(Lf,0.500,1.05,1.15,3.45)
    s.win(Lf,0.643,1.05,1.15,3.45)
    s.win(Lf,0.786,1.05,1.15,3.45)
    s.win(Lf,0.929,1.05,1.15,3.45)
    s.win(Rt,0.071,1.05,1.15,3.45)
    s.win(Rt,0.214,1.05,1.15,3.45)
    s.win(Rt,0.357,1.05,1.15,3.45)
    s.win(Rt,0.500,1.05,1.15,3.45)
    s.win(Rt,0.643,1.05,1.15,3.45)
    s.win(Rt,0.786,1.05,1.15,3.45)
    s.win(Rt,0.929,1.05,1.15,3.45)
    s.win(Bk,0.071,1.05,1.15,3.45)
    s.win(Bk,0.214,1.05,1.15,3.45)
    s.win(Bk,0.357,1.05,1.15,3.45)
    s.win(Bk,0.500,1.05,1.15,3.45)
    s.win(Bk,0.643,1.05,1.15,3.45)
    s.win(Bk,0.786,1.05,1.15,3.45)
    s.win(Bk,0.929,1.05,1.15,3.45)
    s.box(U0-0.35,U0+0.35,V0,V1,4.25,5.35,mat='wall')
    s.win(((U0-0.35,V0),(U0-0.35,V1)),0.5,4.2,5.15,6.25,'arch')
    s.column(U0,0,6.2,7.15,0.14,mat='trim'); s.cone(U0,0,0.34,7.15,7.75,mat='trim')
    s.walls(U0-2.0,U0+1.2,-2.6,2.6,0,3.9); s.roof_hip(U0-2.0,U0+1.2,-2.6,2.6,3.9,5.15,1.15,over=0.3)
    s.win(((U0-2.0,-2.6),(U0-2.0,2.6)),0.5,1.45,0.25,3.25,'door')
    for i in range(7):
     t=(i+0.5)/7; s.win(S,t,1.05,1.35,3.35); s.win(N,t,1.05,1.35,3.35)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.3m/total 5.6m from nomination form, photo proportion and footprint height 4.395824432373047.",photo_credit="NRHP nomination Text/Photos PDF (cache-ok6-5)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
