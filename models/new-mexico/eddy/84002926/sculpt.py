#!/usr/bin/env python3
"""Hodges-Sipple House (84002926), 804 W. Missouri Ave., Artesia.
Evidence read/viewed: NPS nomination Section 7 read; Photos PDF viewed (looking north). Hodges-Sipple one-story artificial stone hipped-box cottage, porch turned colonnettes across facade separate roof, facade originally two centre doors flanked wide windows (one door filled), smooth lintels, corner quoins rock-face blocks painted white, asbestos hip roof pitch changes near eaves.
MATCH: Score 35.3 (>=34), 150m2 ML footprint SW of point at 804 W. Missouri even address north side front south (photo looking north, road evidence); NE candidate a6e9adaf rejected as across-street neighbour. Anchor unverified.
Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u along front facade at 180deg, v outward to front (+v = front);
model envelope 12.5x11.0m centred at offset (0.0,0.0) from anchor.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="84002926"; NAME='Hodges-Sipple House'; GERS="ecab5335-ebef-408c-b502-f79006fc311b"
ANG=180; EAVE=3.7; TOTAL=6.0; W=12.5; D=11.0
OU=0.0; OV=0.0
WALL=[0.86, 0.84, 0.78, 1]; ROOF=[0.52, 0.5, 0.48, 1]; ACCENT=[0.15, 0.19, 0.23, 1]; TEXTURE="ashlar"
ANCHOR=(-104.4067525,32.838107775)
FOOTPRINTS=[
 {'gersId': 'ecab5335-ebef-408c-b502-f79006fc311b', 'version': 4, 'outline': [[-104.4068139, 32.8380478], [-104.4066919, 32.8380473], [-104.4066911, 32.8381677], [-104.4068131, 32.8381683]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000ba032b3d091a5ac00cbe7a26456b40401483763d071a5ac024004922456b4040c1841b3a071a5ac022084614496b40406605d039091a5ac09f854e19496b4040ba032b3d091a5ac00cbe7a26456b4040",-104.4067525,32.838107775)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2; U0=OU-W2; U1=OU+W2; V0=OV-D2; V1=OV+D2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(U0,U1,V0,V1-1.9,0,EAVE)
    s.roof_hip(U0,U1,V0,V1-1.9,EAVE,TOTAL,2.8,over=0.55)
    CF=((U0,V1-1.9),(U1,V1-1.9))  # core facade behind porch
    s.win(CF,0.415,1.15,0.2,2.8,'door')  # surviving centre door
    s.box(OU+0.5,OU+1.7,V1-1.98,V1-1.82,0.2,2.8,mat='wall')  # filled second centre door, stone panel
    s.box(OU+0.38,OU+1.82,V1-1.96,V1-1.84,2.8,3.0,mat='trim')  # its smooth lintel
    for t in (0.16,0.84): s.win(CF,t,1.45,0.9,2.8)  # wide flanking windows
    for t in (0.32,0.68):
        s.win(Lf,t,1.0,0.95,2.8); s.win(Rt,t,1.0,0.95,2.8); s.win(Bk,t,1.0,0.95,2.8)
    s.box(U0,U1,V1-1.9,V1,0,0.35,mat='trim')
    s.box(U0-0.15,U1+0.15,V1-2.05,V1+0.15,2.95,3.3,mat='roof')
    for i in range(5): s.column(U0+0.7+i*(W-1.4)/4,V1-0.35,0.35,2.95,0.09)  # turned colonnettes
    s.rail(((U0+0.4,V1-0.32),(U1-0.4,V1-0.32)),0.4,1.2,n=11)
    for cu,cv in ((U0,V0),(U0,V1-1.9),(U1,V0),(U1,V1-1.9)):
        s.box(cu-0.16,cu+0.16,cv-0.16,cv+0.16,0,EAVE,mat='trim')  # painted quoins, subtle
    s.band(U0,U1,V0,V1-1.9,3.32,3.7,mat='roof',off=0.3)  # hip pitch change / flared eaves
    s.steps(F,0.44,w=2.0,top=0.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'One story + hip from Section 7/photo.',photo_credit='NRHP nomination Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
