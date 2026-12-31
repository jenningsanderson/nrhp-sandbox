#!/usr/bin/env python3
"""Urton Orchards (85003641), Rt. 3, Roswell.
Evidence read/viewed: NPS nomination Section 7 read; Photos PDF viewed (south/west elevations). Urton Orchards Queen Anne two-story red brick, turret SW corner, screened porch across main facade wrapping two sides, classical columns on pedestals spindled balustrade, gables four sides (east hipped) white plain shingles, polygonal tower from porch roof scalloped shingles, two tall brick chimneys east/west slopes, false third-floor window extended gable overhang columns/balustrade, 1/1 windows rough stone sills/lintels. Stone milk house east separate (not modelled).
MATCH: Score 39.2 (>=34), 303m2 ML footprint 0.8m from point; N-S long trace includes porch/rear. Anchor unverified.
Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u along front facade at 180deg, v outward to front (+v = front);
model envelope 13.5x17.0m centred at offset (0.0,0.0) from anchor.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="85003641"; NAME='Urton Orchards'; GERS="a1ab3ed2-35bf-4882-a7bf-869d84877e5b"
ANG=180; EAVE=6.6; TOTAL=9.6; W=13.5; D=17.0
OU=0.0; OV=0.0
WALL=[0.58, 0.32, 0.26, 1]; ROOF=[0.72, 0.7, 0.66, 1]; ACCENT=[0.15, 0.19, 0.23, 1]; TEXTURE="brick"
ANCHOR=(-104.48661166666666,33.43467316666666)
FOOTPRINTS=[
 {'gersId': 'a1ab3ed2-35bf-4882-a7bf-869d84877e5b', 'version': 4, 'outline': [[-104.486618, 33.434751], [-104.486619, 33.434729], [-104.48668, 33.434729], [-104.486684, 33.434541], [-104.486536, 33.434539], [-104.486533, 33.43475]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000700000047e9d2bf241f5ac09f73b7eba5b740402fa704c4241f5ac0b7cf2a33a5b7404082e7dec3251f5ac0b7cf2a33a5b7404022dfa5d4251f5ac0b5e21b0a9fb74040e814e467231f5ac014eb54f99eb740402fdb4e5b231f5ac0cff753e3a5b7404047e9d2bf241f5ac09f73b7eba5b74040",-104.48661166666666,33.43467316666666)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2; U0=OU-W2; U1=OU+W2; V0=OV-D2; V1=OV+D2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(U0+1.8,U1-1.8,V0+2.5,V1-2.2,0,EAVE)
    s.roof_gable(U0+1.8,U1-1.8,V0+2.5,V1-2.2,EAVE,TOTAL-0.8,axis='v',over=0.45)
    s.roof_gable(U0+1.8,U1-1.8,OV-2.5,OV+2.5,EAVE-0.4,TOTAL-1.1,axis='u',over=0.4)
    s.cyl(U1-1.9,V1-2.3,1.65,0,7.6,mat='wall',seg=8)
    s.cone(U1-1.9,V1-2.3,2.05,7.6,9.9,mat='roof',seg=8)
    CF=((U0+1.8,V1-2.2),(U1-1.8,V1-2.2))
    s.win(CF,0.5,1.25,0.2,2.9,'door')
    for t in (0.2,0.8):
        s.win(CF,t,0.95,1.05,2.9); s.win(CF,t,0.95,4.3,6.1)
    s.win(CF,0.5,0.95,4.3,6.1); s.win(CF,0.5,0.9,7.1,8.5)
    Lf=((U0+1.8,V0+2.5),(U0+1.8,V1-2.2)); Rt=((U1-1.8,V1-2.2),(U1-1.8,V0+2.5)); Bk=((U1-1.8,V0+2.5),(U0+1.8,V0+2.5))
    for t in (0.3,0.55,0.8):
        s.win(Lf,t,0.95,1.05,2.9); s.win(Lf,t,0.95,4.3,6.1)
        s.win(Rt,t,0.95,1.05,2.9); s.win(Rt,t,0.95,4.3,6.1); s.win(Bk,t,0.95,4.3,6.1)
    s.win(((U1-3.55,V1-0.65),(U1-0.25,V1-0.65)),0.5,0.85,1.1,2.9)  # turret sash
    s.win(((U1-3.55,V1-0.65),(U1-0.25,V1-0.65)),0.5,0.85,4.3,6.1)
    s.win(((U1-3.55,V1-0.65),(U1-0.25,V1-0.65)),0.5,0.75,6.35,7.35)
    s.box(U0,U1,V1-2.2,V1,0,0.4,mat='trim')
    s.box(U0-0.15,U1+0.15,V1-2.35,V1+0.15,3.25,3.55,mat='roof')
    for i in range(6):
        cu=U0+0.8+i*(W-1.6)/5
        s.box(cu-0.24,cu+0.24,V1-0.64,V1-0.16,0.4,0.95,mat='trim')  # column pedestals
        s.column(cu,V1-0.4,0.95,3.25,0.12)  # classical columns
    s.rail(((U0+0.4,V1-0.35),(U1-0.4,V1-0.35)),0.45,1.25,n=13)  # spindled balustrade
    s.box(U0,U0+1.8,V0+2.5,V1-2.2,0,0.4,mat='trim'); s.box(U1-1.8,U1,V0+2.5,V1-2.2,0,0.4,mat='trim')  # wrap-porch side decks
    s.box(U0-0.15,U0+1.95,V0+2.35,V1-2.05,3.25,3.55,mat='roof'); s.box(U1-1.95,U1+0.15,V0+2.35,V1-2.05,3.25,3.55,mat='roof')
    for cv in (V0+3.4,OV,V1-3.4):
        s.column(U0+0.4,cv,0.4,3.25,0.12); s.column(U1-0.4,cv,0.4,3.25,0.12)
    s.rail(((U0+0.35,V0+2.8),(U0+0.35,V1-2.5)),0.45,1.25,n=11)
    s.rail(((U1-0.35,V1-2.5),(U1-0.35,V0+2.8)),0.45,1.25,n=11)
    s.chimney(U0+2.6,OV,6.9,9.4,0.7,mat='wall')
    s.chimney(U1-2.6,OV,6.9,9.4,0.7,mat='wall')
    s.steps(F,0.5,w=2.4,top=0.4,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Two stories + cross gables/turret from Section 7/photo.',photo_credit='NRHP nomination Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
