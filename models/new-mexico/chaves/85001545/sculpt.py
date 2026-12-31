#!/usr/bin/env python3
"""Saunders-Crosby House (85001545), 200 E. Deming, Roswell.
Evidence read/viewed: NPS nomination Section 7 read; Photos PDF viewed (looking east). Saunders-Crosby House 1905 Queen Anne, wood frame weatherboard, centre two-story hexagonal cupola/tower + matching hexagonal porch cupola with weathervane, gingerbread eaves, gable fans, large pilastered porch west wrapping north+east, front triple windows continuous sill, leaded/stained glass, precast stone porch pillars, lattice trellis, four brick chimneys one through cupola. Photo: white house, central hexagonal tower conical roof, wrap porch, gables.
MATCH: REASSIGNED by exact name: nearest e3346d0d (105m2, 9.5m, score 30.5) rejected as too small/unnamed neighbour; chosen 565958aa named 'Saunders-Crosby House' (321m2, 69.9m, name-sim 1.00, score 25.0) south of Deming St as nomination bounds property north by Deming — NRHP point offset north to street. Anchor unverified.
Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u along front facade at 90deg, v outward to front (+v = front);
model envelope 17.0x14.5m centred at offset (0.0,0.0) from anchor.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="85001545"; NAME='Saunders-Crosby House'; GERS="565958aa-9585-4623-abd5-659a277e62a1"
ANG=90; EAVE=6.4; TOTAL=14.6; W=17.0; D=14.5
OU=0.0; OV=0.0
WALL=[0.86, 0.84, 0.78, 1]; ROOF=[0.4, 0.38, 0.36, 1]; ACCENT=[0.15, 0.19, 0.23, 1]; TEXTURE="clapboard"
ANCHOR=(-104.52063687142856,33.385368500000006)
FOOTPRINTS=[
 {'gersId': '565958aa-9585-4623-abd5-659a277e62a1', 'version': 2, 'outline': [[-104.5206013, 33.3853373], [-104.5205475, 33.3853724], [-104.5205465, 33.3854832], [-104.5207294, 33.3854843], [-104.5207309, 33.3853216], [-104.5207007, 33.3852907], [-104.5206018, 33.38529]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000800000053701d8851215ac0e8b68ebb52b14040ef2076a650215ac0f963ffe153b14040066344a250215ac02794748357b1404034c467a153215ac08ccfae8c57b140401161b2a753215ac0a038db3752b140404760072953215ac0faf9a53451b14040474f368a51215ac0e8bcc62e51b1404053701d8851215ac0e8b68ebb52b14040",-104.52063687142856,33.385368500000006)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2; U0=OU-W2; U1=OU+W2; V0=OV-D2; V1=OV+D2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(U0+2,U1-2,V0+2,V1-2.5,0,EAVE)
    s.roof_hip(U0+2,U1-2,V0+2,V1-2.5,EAVE,9.2,4.2,over=0.5)
    s.cyl(OU,OV+0.5,1.95,0,11.6,mat='wall',seg=6)  # tall hexagonal cupola tower, photo proportion
    s.cyl(OU,OV+0.5,2.25,11.35,11.65,mat='trim',seg=6)  # tower cornice ring
    s.cone(OU,OV+0.5,2.5,11.6,TOTAL,mat='roof',seg=6)  # tall conical tower cap
    s.column(OU,OV+0.5,TOTAL-0.15,TOTAL+0.95,0.035)  # tower weathervane
    s.box(U0,U1,V1-2.5,V1,0,0.4,mat='trim')  # open wrap-porch floor (was solid slab)
    s.box(U0,U0+2,V0+2,V1-2.5,0,0.4,mat='trim'); s.box(U1-2,U1,V0+2,V1-2.5,0,0.4,mat='trim')  # side wrap decks
    s.box(U0-0.15,U0+2.15,V0+1.85,V1-2.35,3.3,3.6,mat='roof'); s.box(U1-2.15,U1+0.15,V0+1.85,V1-2.35,3.3,3.6,mat='roof')
    CF=((U0+2,V1-2.5),(U1-2,V1-2.5))
    for t in (0.4,0.5,0.6): s.win(CF,t,0.88,1.0,2.95)  # front triple windows
    s.box(OU-2.1,OU+2.1,V1-2.62,V1-2.38,0.82,1.0,mat='trim')  # continuous sill
    s.win(CF,0.5,1.25,0.2,2.9,'door')
    for t in (0.14,0.86):
        s.win(CF,t,1.05,1.0,2.95); s.win(CF,t,1.05,4.2,6.05)
    Lf=((U0+2,V0+2),(U0+2,V1-2.5)); Rt=((U1-2,V1-2.5),(U1-2,V0+2)); Bk=((U1-2,V0+2),(U0+2,V0+2))
    for t in (0.3,0.65):
        s.win(Lf,t,1.05,1.0,2.95); s.win(Lf,t,1.05,4.2,6.05)
        s.win(Rt,t,1.05,1.0,2.95); s.win(Rt,t,1.05,4.2,6.05)
        s.win(Bk,t,1.05,4.2,6.05)
    s.win(((OU-1.0,OV+2.42),(OU+1.0,OV+2.42)),0.5,0.95,8.6,11.0)  # tall cupola sash, upper tier
    s.win(((OU-1.0,OV+2.42),(OU+1.0,OV+2.42)),0.5,0.9,6.7,8.3)  # tower sash, lower tier
    s.win(CF,0.5,0.8,5.15,5.95,'disc')  # gable fan / leaded glass accent
    for i in range(7):
        cu=U0+0.7+i*(W-1.4)/6
        s.box(cu-0.18,cu+0.18,V1-0.53,V1-0.17,0.4,3.3,mat='trim')  # precast porch pillars
    for cv in (V0+3.2,OV,V1-3.6):
        s.column(U0+0.35,cv,0.4,3.3,0.13); s.column(U1-0.35,cv,0.4,3.3,0.13)
    s.rail(((U0+0.35,V0+2.4),(U0+0.35,V1-2.8)),0.45,1.3,n=9)  # lattice trellis/rail, side wrap
    s.rail(((U1-0.35,V1-2.8),(U1-0.35,V0+2.4)),0.45,1.3,n=9)
    s.brackets(CF,6.0,n=13)  # gingerbread eave brackets
    s.box(U0-0.15,U1+0.15,V1-2.65,V1+0.15,3.3,3.65,mat='roof')
    s.cyl(U1-2.2,V1-1.25,1.5,3.65,5.5,mat='wall',seg=6)  # hexagonal porch cupola, taller
    s.cone(U1-2.2,V1-1.25,1.95,5.5,7.3,mat='roof',seg=6)
    s.column(U1-2.2,V1-1.25,7.3,8.6,0.035)  # weathervane
    s.band(U0+2,U1-2,V0+2,V1-2.5,6.0,6.4,mat='trim',off=0.1)
    for cu,cv in ((OU-5.5,OV-2),(OU+5.5,OV-2),(OU-5.5,OV+2.5),(OU+1.3,OV+0.5)):
        s.chimney(cu,cv,6.7,8.9,0.65,mat='wall')  # four chimneys, one at cupola
    s.steps(F,0.5,w=2.6,top=0.4,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Two stories + hexagonal cupola from Section 7/photo.',photo_credit='NRHP nomination Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=6,wall_color_from_stage=6))  # explicit baseColorFactor on every material
if __name__=="__main__":
    main()
