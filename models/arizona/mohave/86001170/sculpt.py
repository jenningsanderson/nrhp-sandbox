#!/usr/bin/env python3
"""Saint John's Methodist Episcopal Church (86001170), Spring and Fifth Sts., Kingman.
Evidence: 1917 Saint John's Methodist Episcopal Church, Neo-Classical Revival (Roman), tufa stone, stone foundation, gable composition-shingle roof boxed eaves, leaded double-hung grouped windows with transoms, central entry with pediment frame, 2-leaf doors, sidelights/transom, portico with 6 Tuscan columns on raised podium with pediment, metal cornice, beaded mortar joints, Greek/Roman temple form with side wings (inventory pp.1-2, photo E). Text not digitized.
MATCH: score39.9 d0.1m area420.6 named Mohave County Health Building (repurposed/merged), margin1.2 over Public Defender footprint; identity_held merged/repurposed. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 15.3m at -95.6deg, v depth 24.0m, front facade at +v; openings only on modelled walls.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="86001170"; NAME="Saint John's Methodist Episcopal Church"; GERS="9984da7b-4642-448e-bcd4-29ac90ec2b6c"
ANG=-95.57; EAVE=5.2; TOTAL=8.8; W=15.3; D=24.0; CU=0.0; CV=0.0
WALL=[0.62, 0.55, 0.45, 1]; ROOF=[0.42, 0.33, 0.26, 1]; ACCENT=[0.23,0.25,0.27,1]; TEXTURE="stone"
ANCHOR=(-114.05077932,35.19125230)
FOOTPRINTS=[
 {'gersId': '9984da7b-4642-448e-bcd4-29ac90ec2b6c', 'version': 2, 'outline': [[-114.0506658, 35.1911875], [-114.0506492, 35.1913254], [-114.0509496, 35.1913495], [-114.0509662, 35.1912116], [-114.0506658, 35.1911875]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000a581c41b3e835cc0b6f3fdd478984140636424d63d835cc072f2c7597d984140a26f1cc242835cc0904df2237e984140e48cbc0743835cc0d44e289f79984140a581c41b3e835cc0b6f3fdd478984140",-114.05077932,35.19125230)
T,_th=uv_transform(ANG)
U0=CU-W/2; U1=CU+W/2; V0=CV-D/2; V1=CV+D/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing (gable_v roof, 1 floor(s))
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis='v',over=0.45)
    # Stage 2: openings/features on modelled walls (front bays [0.2, 0.8], door t=0.5, 5 side bays/floor)
    s.win(F,0.2,0.95,1.00,2.70,'rect')
    s.win(F,0.8,0.95,1.00,2.70,'rect')
    s.win(Lf,0.17,0.9,1.00,2.70,'rect')
    s.win(Lf,0.33,0.9,1.00,2.70,'rect')
    s.win(Lf,0.50,0.9,1.00,2.70,'rect')
    s.win(Lf,0.67,0.9,1.00,2.70,'rect')
    s.win(Lf,0.83,0.9,1.00,2.70,'rect')
    s.win(Rt,0.17,0.9,1.00,2.70,'rect')
    s.win(Rt,0.33,0.9,1.00,2.70,'rect')
    s.win(Rt,0.50,0.9,1.00,2.70,'rect')
    s.win(Rt,0.67,0.9,1.00,2.70,'rect')
    s.win(Rt,0.83,0.9,1.00,2.70,'rect')
    s.win(Bk,0.3,0.9,1.00,2.70,'rect'); s.win(Bk,0.7,0.9,1.00,2.70,'rect')
    s.win(F,0.5,1.15,0.25,2.55,'door')
    s.win(Bk,0.5,1.05,0.25,2.45,'door')
    # Stage 3: porch/features/materials refinement
    s.box(-7.65,7.65,V1,V1+2.2,0,0.28,mat='trim')  # porch deck
    s.column(-7.40,V1+1.9500000000000002,0.28,3.15,0.13)
    s.column(-4.93,V1+1.9500000000000002,0.28,3.15,0.13)
    s.column(-2.47,V1+1.9500000000000002,0.28,3.15,0.13)
    s.column(0.00,V1+1.9500000000000002,0.28,3.15,0.13)
    s.column(2.47,V1+1.9500000000000002,0.28,3.15,0.13)
    s.column(4.93,V1+1.9500000000000002,0.28,3.15,0.13)
    s.column(7.40,V1+1.9500000000000002,0.28,3.15,0.13)
    s.steps(F,0.5,w=2.2,top=0.35,n=2)
    s.box(U0-0.2,U1+0.2,V1+1.6,V1+2.0,5.2,5.55,mat='trim')  # portico entablature
    s.pyramid(CU,V1+1.0,W/2+0.3,1.2,5.55,7.4,mat='wall')  # temple pediment (approx)
    s.band(U0,U1,V0,V1,0.0,0.45,mat='trim',off=0.05)  # foundation band
    # Stage 5 fix (judge largest discrepancy): lower side wings with windows, 6 Tuscan columns on raised podium, entablature and pediment, grouped windows, double doors
    for _a,_b in ((U0-3.6,U0),(U1,U1+3.6)):  # side wings, lower than temple block
        s.walls(_a,_b,V1-9.5,V1,0,3.9); s.box(_a-0.2,_b+0.2,V1-9.7,V1+0.2,3.9,4.25,mat='roof')
        _seg=((_a,V1),(_b,V1)); s.win(_seg,0.5,1.5,1.0,3.1,'rect')
    for _u in (-6.25,-3.75,-1.25,1.25,3.75,6.25): s.column(_u,V1+2.35,0.55,5.25,0.27)  # 6 Tuscan columns
    s.box(U0-0.3,U1+0.3,V1,V1+3.0,0,0.55,mat='trim')  # raised podium
    s.box(U0-0.35,U1+0.35,V1+1.55,V1+2.85,5.25,5.7,mat='trim')  # entablature
    s.pyramid(CU,V1+1.55,W/2+0.55,1.75,5.7,7.75,mat='wall')  # pedimented temple front
    for _t in (0.14,0.26,0.74,0.86): s.win(F,_t,1.05,1.15,3.85,'rect')  # grouped leaded windows with transoms
    s.win(F,0.5,2.2,0.55,3.6,'door')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.2m/total 8.8m from inventory stories/form and photo proportion; Overture height not used as sole source.",photo_credit="NRHP nomination Photos PDF (Arizona inventory form)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
