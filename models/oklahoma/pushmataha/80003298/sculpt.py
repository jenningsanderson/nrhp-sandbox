#!/usr/bin/env python3
"""Antlers Frisco Depot and Antlers Spring (80003298), Main St., Antlers.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF in cache-ok2-4. Antlers Frisco Depot c.1911: approx 100x30 ft, fireproof red brick/concrete, parapets with terra cotta cap, flat roof, horizontal wooden canopy over controller's observation window, low long symmetrical vaguely Italian style; passenger half and freight half. Antlers Spring well structure not modelled. Photos 1-2 viewed (track front with bracketed canopy, raised parapet blocks, train-order signal).
MATCH: named candidates FirstBank/Fire/Police/City Hall explicitly rejected; chosen unnamed candidate dist 32.0 m, 30.0x8.9 m = 98x29 ft matching nomination 100x30 ft, area 265.9 m2 -- size convergence, identity_held (score 8.0). Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u 30.0m at 123.7deg, v 8.9m, front facade at +v (inferred where noted).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="80003298"; NAME='Antlers Frisco Depot and Antlers Spring'; GERS="0cf561bb-445a-4c89-8aba-06a25fea1c3b"
ANG=123.70; EAVE=4.6; TOTAL=5.45
U0=-15.01; U1=15.01; V0=-4.44; V1=4.44; CU=-0.001; CV=0.002
WALL=[0.4, 0.14, 0.1, 1]; ROOF=[0.78, 0.7, 0.6, 1]; ACCENT=[0.88, 0.85, 0.78, 1]; TEXTURE="brick"
ANCHOR=(-95.62112672,34.23038095)
FOOTPRINTS=[{'gersId': '0cf561bb-445a-4c89-8aba-06a25fea1c3b', 'version': 4, 'outline': [[-95.6209961, 34.2302902], [-95.6211768, 34.2305158], [-95.6212573, 34.2304717], [-95.6210767, 34.2302461], [-95.6209961, 34.2302902]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000631c6d66bee757c06ecb36267a1d41402c42565cc1e757c00b1baf8a811d4140ae79faadc2e757c0a713bf18801d4140b0b37cb8bfe757c00ac446b4781d4140631c6d66bee757c06ecb36267a1d4140",-95.62112672,34.23038095)
T,_th=uv_transform(ANG)
_ca,_sa=math.cos(math.radians(-ANG)),math.sin(math.radians(-ANG))
UVPTS=[(x*_ca-y*_sa-CU,x*_sa+y*_ca-CV) for x,y in PTS]
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.box(U0-0.15,U1+0.15,V0-0.15,V1+0.15,EAVE,EAVE+0.3,mat='roof')  # terra cotta parapet cap
    # Stage 2: openings/features
    for t in (0.1,0.24,0.66,0.8,0.92): s.win(F,t,1.5,1.0,3.5)
    s.win(F,0.42,1.1,0.15,3.1,'door'); s.win(F,0.56,1.1,0.15,3.1,'door')
    for t in (0.18,0.38,0.62,0.84): s.win(Bk,t,1.4,1.1,3.4)
    s.win(Lf,0.5,1.2,1.0,3.3); s.win(Rt,0.5,1.2,1.0,3.3)
    # Stage 3: materials/refinement
    s.box(-6.5,6.5,V1,V1+2.3,3.55,3.78,mat='accent')  # wooden track canopy
    s.brackets(((-6.5,V1+1.9),(6.5,V1+1.9)),3.55,n=9)
    for u in (U0+2.2,0,U1-2.2): s.box(u-1.5,u+1.5,V1-0.4,V1+0.25,EAVE+0.3,TOTAL,mat='wall')  # raised parapet blocks
    s.box(U0+0.8,U0+5.5,V1,V1+0.09,3.95,4.45,mat='accent')  # ANTLERS sign band, lettering not modelled
    s.column(7.6,V1+2.0,0,8.6,0.09,mat='accent')  # train-order signal mast
    s.box(7.25,7.95,V1+1.92,V1+2.08,7.7,8.5,mat='accent')
    # Stage 5 fix (judge largest discrepancy)
    for t in (0.06,0.16,0.26,0.36,0.64,0.74,0.84,0.94): s.win(F,t,1.25,1.0,3.55); s.win(Bk,t,1.25,1.0,3.55)
    s.box(U0-0.22,U1+0.22,V0-0.22,V1+0.22,EAVE+0.28,EAVE+0.48,mat='accent')  # terra-cotta parapet cap
    for u in (U0+2.2,0,U1-2.2): s.box(u-1.65,u+1.65,V1-0.5,V1+0.32,TOTAL-0.12,TOTAL+0.08,mat='accent')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.6m/total 5.45m from nomination dims/photo proportion; Overture height None noted, not sole source.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
