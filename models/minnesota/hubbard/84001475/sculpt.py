#!/usr/bin/env python3
"""Hubbard County Courthouse (84001475), 3rd and Court Sts., Park Rapids.
Evidence: 1900 two-story red brick courthouse on raised stone foundation (1900 cornerstone), basement+first rectangular windows, second-level arched-transom windows, slightly projecting center-bay pavilion with pediment+oculus on each facade, front pavilion paired pilasters, arched second window and main entrance, hipped roof (large cupola removed), small one-story concrete-block boiler room at rear. Section 7 + Photos viewed (NW/SE perspectives). Now Hubbard County Historical Museum.
MATCH: score 106.7 point-in-footprint, name-sim 'Hubbard County Historical Museum', margin 66.2; 24.0x18.0m/436.5m2, Overture height 10.25m. Identity confident; large government-center/sheriff neighbours explicitly rejected. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 90.2deg, U (-12, 12), V (-9, 9) (m rel. anchor). No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="84001475"; NAME="Hubbard County Courthouse"; GERS="24624ea7-d0e7-4a5f-8e7f-de3a8ab12b4d"
ANG=90.2; EAVE=8.3; TOTAL=10.4; U0,U1=(-12, 12); V0,V1=(-9, 9); W=U1-U0; D=V1-V0
WALL=[0.55, 0.3, 0.24, 1]; ROOF=[0.45, 0.46, 0.48, 1]; ACCENT=[0.25, 0.2, 0.18, 1]; TEXTURE="brick"
ANCHOR=(-95.063800075, 46.9199961)
FOOTPRINTS=[{'gersId': '24624ea7-d0e7-4a5f-8e7f-de3a8ab12b4d', 'version': 2, 'outline': [[-95.063681, 46.9198876], [-95.0636821, 46.9201051], [-95.0639191, 46.9201046], [-95.0639181, 46.9198871], [-95.063681, 46.9198876]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000001a18795913c457c07bff7ae0be754740cc35165e13c457c000b10001c6754740bf05234017c457c018f3cefcc5754740d647f13b17c457c0924149dcbe7547401a18795913c457c07bff7ae0be754740",-95.063800075,46.9199961)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_hip(U0,U1,V0,V1,EAVE,TOTAL,inset=7.0,over=0.4)
    s.box(U0,U1,V0,V1,0,1.35,mat='trim')  # raised stone foundation
    s.box(-3.2,3.2,V0-2.6,V0,0,3.1,mat='trim')  # rear boiler room (west)
    # Stage 2: openings/features
    # east front (Bk, v=V0) and west (F): 7 bays, arched upper, rectangular lower/basement
    for seg in (Bk,F):
        for t in (0.08,0.22,0.36,0.64,0.78,0.92):
            s.win(seg,t,1.05,2.1,4.5); s.win(seg,t,1.05,5.3,7.9,'arch'); s.win(seg,t,0.9,0.35,1.2)
    s.win(Bk,0.5,1.7,1.35,4.3,'door'); s.win(Bk,0.5,1.25,5.3,7.95,'arch')
    s.win(F,0.5,1.1,2.1,4.5); s.win(F,0.5,1.25,5.3,7.95,'arch')
    # north/south short facades: 4 bays
    for seg in (Lf,Rt):
        for t in (0.14,0.36,0.64,0.86):
            s.win(seg,t,1.05,2.1,4.5); s.win(seg,t,1.05,5.3,7.9,'arch'); s.win(seg,t,0.9,0.35,1.2)
    # Stage 3: materials/refinement
    # center pavilions + pediments with oculus, each facade
    s.box(-1.9,1.9,V0-0.45,V0,1.35,EAVE,mat='wall'); s.box(-1.9,1.9,V1,V1+0.45,1.35,EAVE,mat='wall')
    s.box(U0-0.45,U0,-1.9,1.9,1.35,EAVE,mat='wall'); s.box(U1,U1+0.45,-1.9,1.9,1.35,EAVE,mat='wall')
    s.pyramid(0,V0-0.2,2.05,0.75,EAVE,9.35); s.pyramid(0,V1+0.2,2.05,0.75,EAVE,9.35)
    s.pyramid(U0-0.2,0,0.75,2.05,EAVE,9.35); s.pyramid(U1+0.2,0,0.75,2.05,EAVE,9.35)
    s.win(Bk,0.5,0.55,8.55,9.1,'disc'); s.win(F,0.5,0.55,8.55,9.1,'disc')
    for u in (-1.65,1.65): s.column(u,V0-0.55,1.35,EAVE,0.16,mat='trim')  # front paired pilasters
    s.band(U0,U1,V0,V1,7.95,8.3,mat='trim',off=0.1)
    s.steps(Bk,0.5,w=3.2,top=1.35,n=5)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.3/total 10.4m from photos + Overture height 10.25m.",photo_credit="NRHP nomination Text/Photos PDFs (see README evidence quality)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
