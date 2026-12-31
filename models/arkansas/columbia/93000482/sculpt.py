#!/usr/bin/env python3
"""Couch, Harvey C., School (93000482), NE of jct. of Co. Rd. 11 (Calhoun Rd.) and Co. Rd. 25, Calhoun.
Evidence: 1928 Harvey C. Couch School: single-storey brick-veneer Craftsman school, rectangular plan, combination hipped/gable asbestos-shingle roof, continuous brick foundation, three brick chimneys, projecting open gable front/south porch slightly east of centre sheltering recessed double-leaf 18-pane doors with 6-pane transoms, concrete pediment signage (lettering not modelled), 8-pane fanlight in main gable peak, 9/9 sash throughout (two each side of porch south; west four triple groups + single; east triple/triple/quad/pair groups), rear/side doors with bracketed shed roofs and concrete stairs, Craftsman eave brackets. Section 7 + embedded photo viewed.
MATCH: Score 36.0, dist 4.0m, area 425.8m2, margin 3.1 over 144.9m2 east fragment rejected on size (school is the large rectangle). Identity_held for small margin.
Frame: u at -6.5deg from east, W=16.9m D=26.4m from footprint bbox; anchor = footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="93000482"; NAME="Couch, Harvey C., School"; GERS="f3414118-1554-4e2d-949f-58f45836be3e"
ANG=-6.5; EAVE=4.7; TOTAL=7.4; W=16.9; D=26.4
WALL=[0.56, 0.33, 0.26, 1]; ROOF=[0.42, 0.42, 0.4, 1]; ACCENT=[0.18, 0.22, 0.28, 1]; TEXTURE="brick"
ANCHOR=(-93.15376645,33.22010558)
FOOTPRINTS=[{'gersId': 'f3414118-1554-4e2d-949f-58f45836be3e', 'version': 4, 'outline': [[-93.1538722, 33.2199985], [-93.1536983, 33.219979], [-93.1536607, 33.2202126], [-93.1538346, 33.2202322], [-93.1538722, 33.2199985]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000deb0c80ad94957c0a4552de9289c4040dafc6431d64957c045679945289c40408d4bb093d54957c065952ded2f9c404091ff136dd84957c058439891309c4040deb0c80ad94957c0a4552de9289c4040",-93.15376645,33.22010558)
_T0,_th=uv_transform(ANG)
def T(u,v):
    return _T0(u+0.0,v+0.0)
W2=W/2; D2=D/2
Nf=((-W2,D2),(W2,D2)); Sf=((W2,-D2),(-W2,-D2)); Ef=((W2,-D2),(W2,D2)); Wf=((-W2,D2),(-W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_hip(-W2,W2,-D2,D2,EAVE,TOTAL,inset=6.2,over=0.55)
    s.box(-1.2,4.6,-D2-2.0,-D2+0.4,3.55,3.85,mat='trim')
    for u in (-0.8,1.7,4.2):
        s.column(u,-D2-1.65,0.45,3.55,0.2)
    s.roof_gable(-1.5,4.9,-D2-2.2,-D2+0.6,3.85,5.9,axis='v',over=0.3)
    # Stage 2: openings/features
    for t in (0.14,0.3,0.76,0.9):
        s.win(Sf,t,1.35,1.25,3.55)
    s.win(Sf,0.59,1.9,0.35,3.3,'door'); s.win(Sf,0.59,1.1,5.15,6.15,'disc')
    for i in range(12):
        s.win(Wf,0.1+i*0.068,1.05,1.25,3.55)
    for i,t in enumerate((0.12,0.19,0.26,0.38,0.45,0.52,0.72,0.79,0.86,0.93)):
        s.win(Ef,t,1.05,1.25,3.55)
    s.win(Nf,0.42,1.8,1.25,3.55); s.win(Nf,0.58,1.8,1.25,3.55)
    s.win(Nf,0.22,1.15,0.6,3.1,'door'); s.win(Nf,0.84,1.15,0.35,2.9,'door')
    # Stage 3: materials/refinement
    s.box(-0.6,4.0,-D2-2.28,-D2-2.05,4.15,4.75,mat='trim')
    s.brackets(Nf,4.62,n=12); s.brackets(Sf,4.62,n=10)
    for u,v in ((-W2+1.2,-2.0),(W2-1.6,D2-3.0),(W2-1.2,-1.0)):
        s.chimney(u,v,5.2,7.9,0.85)
    s.steps(Sf,0.59,w=3.2,top=0.6,n=4); s.steps(Nf,0.22,w=2.0,top=0.85,n=5); s.steps(Nf,0.84,w=2.0,top=0.55,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.7m/total 7.4m from nomination form, storey count and photo proportion; Overture height not used as sole source.",photo_credit="NRHP nomination Text PDF embedded photos")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
