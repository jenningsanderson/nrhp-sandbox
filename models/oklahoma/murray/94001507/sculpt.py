#!/usr/bin/env python3
"""Davis Santa Fe Depot (94001507), 12 Main St., Davis.
Evidence: Section 7 + 2 photos viewed: 1908 one-story weatherboard Italianate depot, gabled roof red diamond slate, wide overhanging eaves with brackets, large gabled bay window west (track) side, two corbelled brick chimneys, 8 entrances 20+ windows, 6/6 double-hung with pediment lintels, freight doors south-west (some elevated), painted DAVIS name + Santa Fe cross-in-circle on gable ends (lettering/symbol simplified to disc), raised platform. Frame u along long axis NNW, +v = west/track front.
MATCH: score 90 point-in-footprint, margin 73.1; 47.0x11.7m long depot footprint. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 109.3deg, u -18.7..28.0m, v -4.2..6.2m.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="94001507"; NAME='Davis Santa Fe Depot'; GERS="4d3f2471-84bc-4592-819e-6c7c2494bd30"
ANG=109.3; EAVE=3.9; TOTAL=6.4
U0=-18.67; U1=28.01; V0=-4.17; V1=6.20
WALL=[0.88, 0.86, 0.8, 1]; ROOF=[0.42, 0.3, 0.28, 1]; ACCENT=[0.2, 0.22, 0.24, 1]; TEXTURE="clapboard"
ANCHOR=(-97.12188002,34.50332766)
FOOTPRINTS=[{'gersId': '4d3f2471-84bc-4592-819e-6c7c2494bd30', 'version': 4, 'outline': [[-97.1217712, 34.5031803], [-97.1219377, 34.5035786], [-97.1220432, 34.5035487], [-97.1218768, 34.5031504], [-97.1217712, 34.5031803]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000000f666e19cb4758c0e83e4a36684041409169c8d3cd4758c094fb784375404140bf2c488ecf4758c0bf38a74874404140088959d4cc4758c0137c783b674041400f666e19cb4758c0e83e4a3668404140",-97.12188002,34.50332766)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(U0,U1,V0,V1,0,EAVE); s.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis='u',over=1.0)
    for t in (0.08,0.18,0.3,0.42,0.62,0.74): s.win(F,t,1.1,1.1,3.1)
    s.win(F,0.52,1.3,0.4,3.1,'door'); s.win(F,0.86,2.2,0.9,3.2,'door'); s.win(F,0.95,2.2,0.9,3.2,'door')
    for t in (0.12,0.28,0.44,0.6,0.78,0.9): s.win(Bk,t,1.1,1.1,3.1)
    s.win(Bk,0.7,1.3,0.4,3.1,'door')
    for seg in (Lf,Rt):
        for t in (0.3,0.55,0.8): s.win(seg,t,1.0,1.1,3.0)
        s.win(seg,0.5,0.85,4.7,5.6,'disc')  # Santa Fe emblem disc in gable
    s.box(2.0,7.0,V1-0.1,V1+1.3,0,3.5,mat='wall')  # gabled trackside bay window
    s.roof_gable(2.0,7.0,V1-0.1,V1+1.3,3.5,4.7,axis='v',over=0.35)
    s.win(((2.0,V1+1.3),(7.0,V1+1.3)),0.5,2.6,1.0,3.1)
    s.chimney(-8,0,5.2,7.0,0.75); s.chimney(12,0,5.2,7.0,0.75)
    s.brackets(F,EAVE-0.15,n=16); s.brackets(Bk,EAVE-0.15,n=16)
    s.box(U0,U1,V1,V1+2.2,0,0.85,mat='trim')  # raised platform, track side
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.9m/total 6.4m from nomination form + photo proportion.",photo_credit="NRHP nomination Text/Photos PDF (cache-ok2-2)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
