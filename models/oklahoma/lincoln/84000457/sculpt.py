#!/usr/bin/env python3
"""Hadley House (84000457), 622 N. 4th Ave., Stroud.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-ok6-5). 1915 Bungalow/Western Stick, two-story clapboard/redwood, cross hipped-on-hipped roof 4 dormers, wide overhangs exposed rafters, inset east porch 3 carved columns 7 steps, diamond-light door, south 3-division bay, handmade block foundation raised 3ft (photos).
MATCH: score 38.3 dist 1.7m; GERS af4b4ef5-c38f-4565-b531-54fe0eaec0f8 v4. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0.0deg, rect u -9.6..9.6 v -6.55..6.56, front E.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="84000457"; NAME="Hadley House"; GERS="af4b4ef5-c38f-4565-b531-54fe0eaec0f8"
ANG=0.00; EAVE=5.6; TOTAL=8.4
U0=-9.6; U1=9.6; V0=-6.55; V1=6.56
WALL=[0.72, 0.62, 0.48, 1]; ROOF=[0.38, 0.34, 0.3, 1]; ACCENT=[0.3, 0.36, 0.34, 1]; TEXTURE="clapboard"
ANCHOR=(-96.65797345,35.75283758)
FOOTPRINTS=[{'gersId': 'af4b4ef5-c38f-4565-b531-54fe0eaec0f8', 'version': 4, 'outline': [[-96.6580763, 35.7527783], [-96.6578672, 35.7527823], [-96.6578706, 35.7528969], [-96.6580797, 35.7528928], [-96.6580763, 35.7527783]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000074b10eec1d2a58c0bad1110a5be041401c47077f1a2a58c0fbc09f2b5be04140feff498d1a2a58c04161f5ec5ee04140566a51fa1d2a58c06ab290ca5ee0414074b10eec1d2a58c0bad1110a5be04140",-96.65797345,35.75283758)
T,_th=uv_transform(ANG)
N=((U0,V1),(U1,V1)); S=((U1,V0),(U0,V0)); W=((U0,V1),(U0,V0)); E=((U1,V0),(U1,V1))
F,Bk,Lf,Rt=E,W,N,S
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_hip(U0,U1,V0,V1,EAVE,TOTAL,min(U1-U0,V1-V0)*0.34,over=0.45)
    s.win(Lf,0.167,1.0,1.05,2.95); s.win(Lf,0.167,1.0,4.15,5.05)
    s.win(Lf,0.500,1.0,1.05,2.95); s.win(Lf,0.500,1.0,4.15,5.05)
    s.win(Lf,0.833,1.0,1.05,2.95); s.win(Lf,0.833,1.0,4.15,5.05)
    s.win(Rt,0.167,1.0,1.05,2.95); s.win(Rt,0.167,1.0,4.15,5.05)
    s.win(Rt,0.500,1.0,1.05,2.95); s.win(Rt,0.500,1.0,4.15,5.05)
    s.win(Rt,0.833,1.0,1.05,2.95); s.win(Rt,0.833,1.0,4.15,5.05)
    s.win(Bk,0.167,1.0,1.05,2.95); s.win(Bk,0.167,1.0,4.15,5.05)
    s.win(Bk,0.500,1.0,1.05,2.95); s.win(Bk,0.500,1.0,4.15,5.05)
    s.win(Bk,0.833,1.0,1.05,2.95); s.win(Bk,0.833,1.0,4.15,5.05)
    s.box(U1-2.6,U1+0.6,V0+1.0,V1-1.0,0,0.9,mat='trim')
    s.box(U1-2.6,U1+0.9,V0+0.7,V1-0.7,3.25,3.5,mat='roof')
    for v in (V0+1.4,(V0+V1)/2,V1-1.4): s.column(U1+0.55,v,0.9,3.25,0.17,mat='trim')
    s.win(F,0.5,1.2,0.95,3.2,'door'); s.steps(((U1+0.6,V0+1.0),(U1+0.6,V1-1.0)),0.5,w=2.2,top=0.9,n=5)
    s.dormer(U1-2.2,0,'E',5.9,w=2.0,h=1.35,depth=1.7); s.dormer(U0+2.2,0,'W',5.9,w=2.0,h=1.35,depth=1.7)
    s.dormer(0,V1-2.0,'N',5.9,w=2.0,h=1.35,depth=1.7); s.dormer(0,V0+2.0,'S',5.9,w=2.0,h=1.35,depth=1.7)
    s.chimney(3.5,2.5,6.5,9.2,0.75,mat='wall')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.6m/total 8.4m from nomination form, photo proportion and footprint height 3.8562729358673096.",photo_credit="NRHP nomination Text/Photos PDF (cache-ok6-5)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
