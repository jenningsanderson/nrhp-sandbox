#!/usr/bin/env python3
"""First Presbyterian Church of Chandler (84003118), 8th and Blaine Sts., Chandler.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-ok6-5). 1894 one-story Carpenter Gothic First Presbyterian, clapboard, central N/S gable intersecting E/W gable, bell tower SE corner of axes with pyramidal roof, south double door pointed-arch transom, paired tall pointed-arch stained glass, stooped porch steps (photo).
MATCH: score 90.0 dist 0.0m; GERS 8b6bde13-98b5-4844-9003-4c892b9bd3de v4. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0.0deg, rect u -6.5..6.5 v -8.5..8.5, front S.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="84003118"; NAME="First Presbyterian Church of Chandler"; GERS="8b6bde13-98b5-4844-9003-4c892b9bd3de"
ANG=0.00; EAVE=4.6; TOTAL=8.2
U0=-6.5; U1=6.5; V0=-8.5; V1=8.5
WALL=[0.9, 0.87, 0.8, 1]; ROOF=[0.36, 0.34, 0.32, 1]; ACCENT=[0.35, 0.42, 0.55, 1]; TEXTURE="clapboard"
ANCHOR=(-96.88311798,35.70281665)
FOOTPRINTS=[{'gersId': '8b6bde13-98b5-4844-9003-4c892b9bd3de', 'version': 4, 'outline': [[-96.8831901, 35.7027414], [-96.883049, 35.7027395], [-96.8830459, 35.7028919], [-96.8831869, 35.7028938], [-96.8831901, 35.7027414]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000a9e9c42f863858c0cb45216ef3d94140fef0f3df833858c0bf0d315ef3d941407b57f3d2833858c0c88f9d5cf8d941405cf05822863858c0d4c78d6cf8d94140a9e9c42f863858c0cb45216ef3d94140",-96.88311798,35.70281665)
T,_th=uv_transform(ANG)
N=((U0,V1),(U1,V1)); S=((U1,V0),(U0,V0)); W=((U0,V1),(U0,V0)); E=((U1,V0),(U1,V1))
F,Bk,Lf,Rt=S,N,E,W
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis='v',over=0.42)
    s.win(Lf,0.167,1.05,1.15,3.45)
    s.win(Lf,0.500,1.05,1.15,3.45)
    s.win(Lf,0.833,1.05,1.15,3.45)
    s.win(Rt,0.167,1.05,1.15,3.45)
    s.win(Rt,0.500,1.05,1.15,3.45)
    s.win(Rt,0.833,1.05,1.15,3.45)
    s.win(Bk,0.167,1.05,1.15,3.45)
    s.win(Bk,0.500,1.05,1.15,3.45)
    s.win(Bk,0.833,1.05,1.15,3.45)
    s.roof_gable(U0,U1,-3.2,3.2,4.6,7.4,axis='u',over=0.35)
    s.walls(2.2,6.5,V0,-3.0,0,7.6); s.pyramid(4.35,-5.75,2.45,3.05,7.6,10.3,mat='roof')
    s.box(3.35,5.35,-6.75,-4.75,10.3,11.0,mat='wall'); s.pyramid(4.35,-5.75,1.25,1.25,11.0,11.9,mat='roof')
    s.win(F,0.78,1.5,0.7,3.4,'door'); s.win(F,0.78,1.3,3.55,4.7,'gothic')
    for t in (0.22,0.45): s.win(F,t,1.05,1.2,4.3,'gothic')
    for t in (0.3,0.5,0.7): s.win(E,t,0.95,1.2,4.1,'gothic'); s.win(W,t,0.95,1.2,4.1,'gothic')
    s.steps(F,0.78,w=2.2,top=0.7,n=4)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.6m/total 8.2m from nomination form, photo proportion and footprint height 5.316648483276367.",photo_credit="NRHP nomination Text/Photos PDF (cache-ok6-5)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
