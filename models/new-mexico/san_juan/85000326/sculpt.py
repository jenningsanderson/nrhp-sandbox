#!/usr/bin/env python3
"""Ball, D. C., House (85000326), 300 San Juan, Aztec.
Evidence read/viewed: NPS nomination Section 7 read; Photos PDF viewed. D.C. Ball House 300 San Juan, 1901-02 Hipped Cottage, shiplap over frame, small enclosed eaves frieze board, slender porch columns, oriel with decorative wood shingle sides, symmetrical massing hipped roof, off-center porch with two doors. Photo: one-story hip roof, chimney near ridge, inset corner porch, tall windows.
MATCH: Score 35.7 (>=34), 175m2 ML footprint 4.3m from point at San Juan St corner; size/hipped-cottage plan converge. Anchor unverified (ML trace).
Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u along front facade at -111deg, v outward to front (+v = front);
model envelope 14.5x11.5m centred at offset (0.0,0.0) from anchor.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="85000326"; NAME='Ball, D. C., House'; GERS="58d4bc5f-65a4-4dce-b0bc-bbac16f043d5"
ANG=-111; EAVE=3.6; TOTAL=6.7; W=14.5; D=11.5
OU=0.0; OV=0.0
WALL=[0.78, 0.74, 0.66, 1]; ROOF=[0.45, 0.42, 0.4, 1]; ACCENT=[0.15, 0.19, 0.23, 1]; TEXTURE="clapboard"
ANCHOR=(-107.9890059375,36.824218450000004)
FOOTPRINTS=[
 {'gersId': '58d4bc5f-65a4-4dce-b0bc-bbac16f043d5', 'version': 4, 'outline': [[-107.9891083, 36.8241633], [-107.9890087, 36.8241357], [-107.9889872, 36.8241856], [-107.988955, 36.8241767], [-107.988916, 36.8242668], [-107.9889986, 36.8242897], [-107.9890122, 36.8242581], [-107.9890615, 36.8242717]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000f02ce68c4dff5ac01f08da2e7e694240687d25eb4bff5ac0a87b53477d694240680af8904bff5ac0c5eaeae97e694240ce8de9094bff5ac00750429f7e6942406f9f55664aff5ac0db961293816942408cb2c8c04bff5ac0fff62b53826942401596d3f94bff5ac0477b174a81694240e50e9bc84cff5ac058422dbc81694240f02ce68c4dff5ac01f08da2e7e694240",-107.9890059375,36.824218450000004)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2; U0=OU-W2; U1=OU+W2; V0=OV-D2; V1=OV+D2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_hip(U0,U1,V0,V1,EAVE,TOTAL,3.4,over=0.45)
    s.win(F,0.30,1.05,0.2,2.7,'door'); s.win(F,0.52,1.05,0.2,2.7,'door')
    s.win(F,0.78,1.0,0.7,3.0)  # tall window
    for t in (0.3,0.65):
        s.win(Lf,t,0.95,0.7,3.0); s.win(Rt,t,0.95,0.7,3.0); s.win(Bk,t,0.95,0.7,3.0)
    s.box(U1,U1+0.8,OV-1.1,OV+1.1,1.05,3.25,mat='roof')  # shingled oriel
    s.box(U1,U1+0.55,OV-0.8,OV+0.8,0.55,1.05,mat='trim')  # oriel corbel base
    s.win(((U1+0.8,OV-1.1),(U1+0.8,OV+1.1)),0.5,1.25,1.35,3.0)
    s.win(((U1,OV+1.1),(U1+0.8,OV+1.1)),0.5,0.55,1.35,3.0)
    s.box(U0+0.5,OU+1.2,V1,V1+1.8,0,0.35,mat='trim')
    s.box(U0+0.5,OU+1.2,V1,V1+1.95,3.05,3.3,mat='roof')
    for cu in (U0+0.9,OU-1.6,OU+0.8): s.column(cu,V1+1.65,0.35,3.05,0.1)
    s.box(U0+0.5,OU+1.2,V1+1.55,V1+1.95,2.8,3.05,mat='trim')  # porch frieze beam
    s.rail(((U0+0.6,V1+1.7),(OU+1.1,V1+1.7)),0.4,1.25,n=11)  # inset corner-porch rail
    s.band(U0,U1,V0,V1,3.3,3.6,mat='trim',off=0.08)
    s.chimney(OU-0.8,OV-0.6,5.6,7.25,0.6,mat='wall')
    s.steps(F,0.41,w=2.4,top=0.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'One story + steep hip from Section 7/photo.',photo_credit='NRHP nomination Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
