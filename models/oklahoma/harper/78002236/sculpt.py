#!/usr/bin/env python3
"""Fox Hotel (78002236), Broadway and NE 1st St., Laverne.
Evidence read/viewed: 1912 two-story frame clapboard hotel, square box plus smaller two-story east addition (52x42 ft overall), shingled hip roof, faced south, narrow porch with second-floor railinged balcony, 22 rooms; photos show white walls, dark hip roof, regular tall windows, two chimneys.
MATCH: nearest candidate 24.3 m SW, 15.0x12.0 m bbox vs nomination 15.8x12.8 m, ML height 4.7 m; score 15.7 below bar, assumptive nearest<=25 m at Broadway/NE 1st; identity_held. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 15.0m at -178.8deg, v depth 12.0m, centre offset (-0.12,0.4) from anchor; front facade at +v unless noted.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="78002236"; NAME="Fox Hotel"; GERS="d1c14161-4e4e-4ebe-b6df-f832a09705b1"
ANG=-178.8; EAVE=6.2; TOTAL=8.6; W=15.0; D=12.0; CU=-0.12; CV=0.4
WALL=[0.92, 0.9, 0.84, 1]; ROOF=[0.35, 0.3, 0.26, 1]; ACCENT=[0.25, 0.25, 0.27, 1]; TEXTURE="clapboard"
ANCHOR=(-99.89343932,36.71094517)
FOOTPRINTS=[
 {'gersId': 'd1c14161-4e4e-4ebe-b6df-f832a09705b1', 'version': 2, 'outline': [[-99.8934433, 36.7109956], [-99.8935233, 36.7109943], [-99.8935206, 36.7108861], [-99.8933524, 36.7108888], [-99.8933541, 36.7109538], [-99.8934422, 36.7109524], [-99.8934433, 36.7109956]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000070000002495ce2c2ef958c0c9cc60e7015b4240b2ed597c2ff958c03b1279dc015b424059d306712ff958c02b57d350fe5a424066738baf2cf958c0dd8b7967fe5a4240d7cfacb62cf958c0c4fbbb88005b4240717731282ef958c0a081fd7c005b42402495ce2c2ef958c0c9cc60e7015b4240",-99.89343932,36.71094517)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=CU-W/2,CU+W/2,CV-D/2,CV+D/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(U0,U1,V0,V1,0,EAVE); s.roof_hip(U0,U1,V0,V1,EAVE,TOTAL,3.2)
    for t in (.14,.32,.68,.86):
     s.win(F,t,.95,1.0,2.9); s.win(F,t,.95,3.9,5.8)
    s.win(F,.5,1.3,.15,2.8,'door'); s.win(F,.5,1.1,3.7,5.8,'door')
    for seg in (Lf,Rt):
     for t in (.22,.5,.78): s.win(seg,t,.9,1.0,2.9); s.win(seg,t,.9,3.9,5.8)
    for t in (.25,.5,.75): s.win(Bk,t,.9,1.0,2.9); s.win(Bk,t,.9,3.9,5.8)
    s.box(U0+.6,U1-.6,V1,V1+1.15,2.95,3.12,mat='trim')
    for u in [U0+1+i*(W-2)/5 for i in range(6)]: s.column(u,V1+1.0,0,2.95,.07)
    s.rail(((U0+.6,V1+1.08),(U1-.6,V1+1.08)),3.12,4.0,n=13)
    s.chimney(CU-3.4,CV,7.2,9.0,.6); s.chimney(CU+3.6,CV+.5,7.2,9.0,.6)
    s.steps(F,.5,w=2.2,top=.3,n=2)
    # stage-5 fix: east addition seam + enlarged chimneys/balcony
    s.box(U1-4.6,U1-4.35,V1,V1+.22,0,EAVE,mat='accent')
    s.box(U1-4.6,U1,V1,V1+.18,0,EAVE,mat='wall')
    s.chimney(CU-3.4,CV,8.2,9.6,.85); s.chimney(CU+3.6,CV+.5,8.2,9.6,.85)
    s.rail(((U0+.6,V1+1.14),(U1-.6,V1+1.14)),3.12,4.05,n=19)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.2m/total 8.6m from nomination form + photo proportion; Overture height not used as truth.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
