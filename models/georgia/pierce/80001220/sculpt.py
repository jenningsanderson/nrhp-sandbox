#!/usr/bin/env python3
"""Pierce County Courthouse (80001220), Main St., Blackshear.
Evidence: 1902 Neoclassical two-story red-brick courthouse (shades of red, pink/white mortar), Corinthian distyle portico jutting forward with fluted metal columns, county name in gold in entablature, gold laurel wreath in pediment, colossal pilasters with stone trim alternating square+round-arched stone-trimmed windows, stone water table, rear brick addition, small rotunda. Photos PDF NOT digitized - text-only.
MATCH: chosen GERS 71c59078-9695-42e0-b6fd-b7915e2e5b9e v2, score 115.0, dist 0.0m, area 798.7m2. Margin 115.0 over next candidate; evidence ['point-in-footprint', 'dist 0.0m', "name-sim 1.00 'Pierce County Courthouse'"]; name=Pierce County Courthouse.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u=28.9m at -46.3deg, v=27.7m, front +v.
No procedural generator; explicit dimensions/features from evidence above. Gaps: Text-only; roof inferred hip; distyle=two portico columns as written; gold lettering/wreath as disc only."""
import math, sys
from pathlib import Path
REF="80001220"; NAME="Pierce County Courthouse"; GERS="71c59078-9695-42e0-b6fd-b7915e2e5b9e"
ANG=-46.31; EAVE=7.8; TOTAL=10.4; W=28.87; D=27.67
WALL=[0.56, 0.32, 0.26, 1]; ROOF=[0.38, 0.4, 0.42, 1]; ACCENT=[0.22, 0.26, 0.3, 1]; TEXTURE="brick"
ANCHOR=(-82.24298791,31.30662497)
FOOTPRINTS=[{'gersId': '71c59078-9695-42e0-b6fd-b7915e2e5b9e', 'version': 2, 'outline': [[-82.2431961, 31.3067188], [-82.2432783, 31.3066522], [-82.2430457, 31.3064427], [-82.2429901, 31.3064877], [-82.2429973, 31.3064942], [-82.2429707, 31.3065157], [-82.2429566, 31.3065031], [-82.2428767, 31.3065679], [-82.2428885, 31.3065785], [-82.2428637, 31.3065986], [-82.2428555, 31.3065912], [-82.2427995, 31.3066367], [-82.2429554, 31.3067767], [-82.2429619, 31.3067715], [-82.2429962, 31.3068024], [-82.2430481, 31.3067604], [-82.2429999, 31.306717], [-82.2431021, 31.3066341], [-82.2431961, 31.3067188]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000013000000f2006086908f54c080118f1f854e3f40e59425df918f54c0173f32c2804e3f40bd3b8d0f8e8f54c013995e07734e3f401d3059268d8f54c0532058fa754e3f400b218c448d8f54c0e7696567764e3f40b898fad48c8f54c0e6351bd0774e3f403bd6d6998c8f54c0649fb6fc764e3f4077ddb64a8b8f54c0df80e03b7b4e3f40c504357c8b8f54c02028b7ed7b4e3f40ad3830148b8f54c0d8ffef3e7d4e3f40d789cbf18a8f54c0cc3dc9c27c4e3f400dffe9068a8f54c0dc4026be7f4e3f40be58ce948c8f54c0c0acf5ea884e3f4023ab11b08c8f54c049d8b793884e3f405803ef3f8d8f54c09555229a8a4e3f40b7369e198e8f54c038b57dd9874e3f409adb734f8d8f54c092205c01854e3f40b1451cfc8e8f54c0a15687927f4e3f40f2006086908f54c080118f1f854e3f40",-82.24298791,31.30662497)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    # Stage 5 fix: rear addition inside outline extents, not added beyond area-scaled rectangle
    s.walls(-W2,W2,-D2*0.82,D2,0,EAVE); s.roof_hip(-W2,W2,-D2*0.82,D2,EAVE,TOTAL,4.5,over=0.5); s.walls(-W*0.28,W*0.28,-D2,-D2*0.82,0,EAVE*0.72)
    # Stage 2: openings/features
    for i,t in enumerate((0.09,0.22,0.35,0.65,0.78,0.91)):  # alternating square / round-arched per text
        k='arch' if i%2 else 'rect'; s.win(F,t,1.15,1.25,3.5,k); s.win(F,t,1.15,4.7,7.0,k)
    s.win(F,0.5,2.1,0.2,3.7,'door'); s.win(F,0.5,1.5,4.7,7.0,'arch')
    Lm=((-W2,-D2*0.82),(-W2,D2)); Rm=((W2,D2),(W2,-D2*0.82))
    for i,t in enumerate((0.2,0.4,0.6,0.8)):
        k='arch' if i%2 else 'rect'; s.win(Lm,t,1.1,1.25,3.5,k); s.win(Lm,t,1.1,4.7,7.0,k); s.win(Rm,t,1.1,1.25,3.5,k); s.win(Rm,t,1.1,4.7,7.0,k)
    s.win(((-W*0.28,-D2),(W*0.28,-D2)),0.5,1.8,0.2,3.4,'door')
    # Stage 3: materials/refinement
    for u in (-2.5,2.5): s.column(u,D2+2.8,0.35,EAVE-0.55,0.34)
    s.box(-3.9,3.9,D2+0.4,D2+3.3,EAVE-0.55,EAVE+0.05,mat='trim'); s.pyramid(0,D2+1.85,3.9,1.45,EAVE+0.05,EAVE+1.65,mat='trim')
    s.win(((-1.2,D2+2.65),(1.2,D2+2.65)),0.5,0.95,EAVE+0.3,EAVE+1.2,'disc',mat='trim')  # gold wreath in pediment face
    for u in (-W2+1.2,-W*0.30,-W*0.13,W*0.13,W*0.30,W2-1.2): s.box(u-0.32,u+0.32,D2,D2+0.22,0.9,EAVE-0.4,mat='trim')
    s.band(-W2,W2,-D2*0.82,D2,0.75,1.05,mat='trim',off=0.09); s.band(-W2,W2,-D2*0.82,D2,EAVE-0.4,EAVE,mat='trim',off=0.09); s.steps(F,0.5,w=3.6,top=0.45,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.8m/total 10.4m from stories + nomination/photo proportion; Overture height 6.846872806549072 not used as eave.",photo_credit="NRHP nomination Text/Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
