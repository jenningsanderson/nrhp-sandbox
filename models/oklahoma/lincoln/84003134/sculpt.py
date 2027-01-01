#!/usr/bin/env python3
"""Stroud, James W., House (84003134), 110 E. 2nd St., Stroud.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-ok6-5). 1898 two-story clapboard J.W. Stroud House 24x36ft orig, steep hip roof with deck, intersecting gables N/W/E, two-story three-sided projecting bay facade pedimented entry, diagonal brackets, stained glass square in cross gable, cornice-head windows (photo).
MATCH: score 38.5 dist 1.5m; GERS 8aaea848-fde9-40b8-8330-93f8def052f3 v4. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0.0deg, rect u -9.76..7.56 v -12.59..11.25, front E.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="84003134"; NAME="Stroud, James W., House"; GERS="8aaea848-fde9-40b8-8330-93f8def052f3"
ANG=0.00; EAVE=6.6; TOTAL=10.0
U0=-9.76; U1=7.56; V0=-12.59; V1=11.25
WALL=[0.84, 0.78, 0.66, 1]; ROOF=[0.38, 0.35, 0.32, 1]; ACCENT=[0.34, 0.4, 0.44, 1]; TEXTURE="clapboard"
ANCHOR=(-96.65338979,35.74770282)
FOOTPRINTS=[{'gersId': '8aaea848-fde9-40b8-8330-93f8def052f3', 'version': 4, 'outline': [[-96.6534905, 35.7478046], [-96.6534978, 35.7477027], [-96.6534122, 35.7476987], [-96.6534197, 35.7475924], [-96.6533449, 35.7475889], [-96.6533356, 35.7477202], [-96.6533115, 35.7477191], [-96.6533061, 35.747796], [-96.6534905, 35.7478046]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000ca6fd1c9d22958c03166a60fb8df414082c06fe8d22958c0c1d0d9b8b4df4140ad736781d12958c080e14b97b4df4140fa83dca0d12958c07c5e961bb1df414089a02067d02958c0222d3afeb0df414001d41e40d02958c080c7a64bb5df414072a609dbcf2958c01a8c6c42b5df4140bf7163c4cf2958c0310a82c7b7df4140ca6fd1c9d22958c03166a60fb8df4140",-96.65338979,35.74770282)
T,_th=uv_transform(ANG)
N=((U0,V1),(U1,V1)); S=((U1,V0),(U0,V0)); W=((U0,V1),(U0,V0)); E=((U1,V0),(U1,V1))
F,Bk,Lf,Rt=E,W,N,S
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_hip(U0,U1,V0,V1,EAVE,TOTAL,min(U1-U0,V1-V0)*0.34,over=0.45)
    s.win(Lf,0.167,1.0,1.05,2.95); s.win(Lf,0.167,1.0,4.15,6.05)
    s.win(Lf,0.500,1.0,1.05,2.95); s.win(Lf,0.500,1.0,4.15,6.05)
    s.win(Lf,0.833,1.0,1.05,2.95); s.win(Lf,0.833,1.0,4.15,6.05)
    s.win(Rt,0.167,1.0,1.05,2.95); s.win(Rt,0.167,1.0,4.15,6.05)
    s.win(Rt,0.500,1.0,1.05,2.95); s.win(Rt,0.500,1.0,4.15,6.05)
    s.win(Rt,0.833,1.0,1.05,2.95); s.win(Rt,0.833,1.0,4.15,6.05)
    s.win(Bk,0.167,1.0,1.05,2.95); s.win(Bk,0.167,1.0,4.15,6.05)
    s.win(Bk,0.500,1.0,1.05,2.95); s.win(Bk,0.500,1.0,4.15,6.05)
    s.win(Bk,0.833,1.0,1.05,2.95); s.win(Bk,0.833,1.0,4.15,6.05)
    s.box(U1-0.2,U1+1.8,-2.4,2.4,0,6.5,mat='wall'); s.roof_gable(U1-0.2,U1+1.8,-2.4,2.4,6.5,8.6,axis='u',over=0.3)
    s.win(((U1+1.8,-2.4),(U1+1.8,2.4)),0.5,1.05,1.15,3.1); s.win(((U1+1.8,-2.4),(U1+1.8,2.4)),0.5,1.05,4.0,6.1)
    s.win(((U1+1.8,-2.4),(U1+1.8,2.4)),0.5,0.85,7.15,8.0)
    s.win(F,0.18,1.2,0.25,3.0,'door')
    s.box(U1,U1+1.9,V0+0.6,V0+4.2,3.15,3.38,mat='roof')
    for v in (V0+0.9,V0+3.9): s.column(U1+1.65,v,0,3.15,0.14,mat='trim')
    s.chimney(-3.5,2.0,7.4,10.4,0.7,mat='wall')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.6m/total 10.0m from nomination form, photo proportion and footprint height 5.18450927734375.",photo_credit="NRHP nomination Text/Photos PDF (cache-ok6-5)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
