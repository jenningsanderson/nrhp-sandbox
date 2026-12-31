#!/usr/bin/env python3
"""Bates School (06000081), 1074 Bates School Rd., Bates.
Evidence: 1916-17 rectangular two-story red brick school, hip roof, stone foundation, front/north facade 60 ft with central double doors (each 3 ft), 8-pane transom, brick arch, seven steps, flanked by two 4/4 double-hung windows, four windows second floor. East/west sides 50 ft: four windows first floor, five second (fifth stair window), side door at south end reached by nine steps. South rear: eight evenly spaced windows over two floors, full-height doorway below grade, basement windows. Small louvered wood cupola approx 5x5x10 ft centered above front door, decorative metal roof and spire. Photos: south and south/west elevations viewed; Photos PDF placeholder.
MATCH: Assumptive identity_held: nearest candidate score 15.5, dist 24.5 m (<=25 m), address 1074 Bates School Rd; 19.6x16.7 m / 328 m2 vs documented 60x50 ft (18.3x15.2 m, 278 m2) - size convergence supports it, margin 15.5 over next candidate at 65 m.
Frame: u width 19.6 m at -5.6 deg, v depth 16.7 m. Anchor = footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="06000081"; NAME="Bates School"; GERS="dc7d73d1-ae6e-472e-8ca4-c1976ad156ff"
ANG=-5.6; EAVE=7.8; TOTAL=10.6; W=19.6; D=16.7
WALL=[0.55, 0.3, 0.24, 1]; ROOF=[0.32, 0.33, 0.35, 1]; ACCENT=[0.88, 0.85, 0.78, 1]; TEXTURE="brick"
ANCHOR=(-94.3817870,34.9069893)
FOOTPRINTS=[{'gersId': 'dc7d73d1-ae6e-472e-8ca4-c1976ad156ff', 'version': 4, 'outline': [[-94.381671, 34.9070559], [-94.381885, 34.9070731], [-94.381903, 34.9069227], [-94.381689, 34.9069055], [-94.381671, 34.9070559]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000039b5334c6d9857c06a1261681a7441404f75c8cd709857c069caa9f81a744140a2cf4719719857c00140040b167441408c0fb3976d9857c00188bb7a1574414039b5334c6d9857c06a1261681a744140",-94.3817870,34.9069893)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))

def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_hip(-W2,W2,-D2,D2,EAVE,TOTAL,4.2,over=0.4)
    # Stage 2: openings/features
    s.win(F,0.5,1.9,0.35,2.9,'door')
    for t in (0.18,0.34,0.66,0.82): s.win(F,t,1.05,1.1,3.0)
    for t in (0.2,0.4,0.6,0.8): s.win(F,t,1.05,4.5,6.6)
    for seg in (Lf,Rt):
     for t in (0.18,0.38,0.58,0.78): s.win(seg,t,1.0,1.1,3.0)
     for t in (0.14,0.32,0.5,0.68,0.86): s.win(seg,t,1.0,4.5,6.6)
     s.win(seg,0.93,1.0,0.3,2.5,'door')
    for t in (0.16,0.38,0.62,0.84): s.win(Bk,t,1.0,1.1,3.0); s.win(Bk,t,1.0,4.5,6.6)
    s.win(Bk,0.5,1.1,0.2,2.6,'door')
    # Stage 3: materials/refinement
    s.box(-0.8,0.8,D2-2.6,D2-1.0,9.3,11.2,mat='trim')
    s.pyramid(0,D2-1.8,0.95,0.95,11.2,12.15,mat='roof')
    s.column(0,D2-1.8,12.0,12.7,0.04,mat='accent')
    s.band(-W2,W2,-D2,D2,0,0.7,mat='accent',off=0.08)
    s.steps(F,0.5,w=2.6,top=0.8,n=4)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.8 m/total 10.6 m (cupola to approx 12.2 m) from two-story form, documented cupola size and photo proportion.",photo_credit="NRHP nomination Text PDF (photos in Text PDF; Photos PDF placeholder)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
