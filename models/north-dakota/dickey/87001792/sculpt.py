#!/usr/bin/env python3
"""Klein and Sutmar Block (87001792), 419 Main Ave., Oakes.
Evidence read/viewed 2026-12-30: Two-story commercial block 75ft frontage x100ft deep, ornate pressed-metal south facade wrapping east one bay, Corinthian columns in relief around nine second-floor windows, floral bases, corbelled arch, paterae architrave, bracketed frieze, dentil cornice/parapet with Klein and Sutmar name, large glass storefronts, brick sides, flat roof. Photo viewed (left).
Match: assumptive: nearest footprint 17.7m score 22.3, 75ft frontage convergence, rear merged; held. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u at ANG degrees from east, v 90deg CCW from u; X(f)/Y(f) map 0..1
across footprint UV extents. No procedural generator; explicit massing,
identity and finish below from the evidence above. Rounds: stage-1 massing,
stage-2 identity/openings, stage-3 materials/finish candidate (no stage-4;
judge gate), stage-5 fix of judge largest discrepancy; re-judge pending, no self-judging."""
import math, sys
from pathlib import Path
REF='87001792'; NAME='Klein and Sutmar Block'; GERS='a61441e3-0749-4eb1-82ab-621828b562da'
ANG=0; EAVE=8.6; TOTAL=9.7
WALL=[0.78, 0.72, 0.64, 1]; ROOF=[0.38, 0.36, 0.34, 1]; ACCENT=[0.62, 0.56, 0.48, 1]; TEXTURE='metal'
ANCHOR=(-98.09471397499999,46.1385944)
FOOTPRINTS=[
 {"gersId": 'a61441e3-0749-4eb1-82ab-621828b562da', "version": 1, "outline": [[-98.0945389, 46.1384171], [-98.0945366, 46.1387706], [-98.094889, 46.1387717], [-98.0948914, 46.1384182], [-98.0945389, 46.1384171]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000005000000caece2ec0c8658c084dacaa6b71147409a513de30c8658c0ba522a3cc311474002f04fa9128658c01f8e6445c3114740fcea60b3128658c0e91505b0b7114740caece2ec0c8658c084dacaa6b7114740',-98.09471397499999,46.1385944)
T,_th=uv_transform(ANG)
_c,_s=math.cos(math.radians(ANG)),math.sin(math.radians(ANG))
UV=[(x*_c+y*_s,-x*_s+y*_c) for x,y in PTS]
U0=min(p[0] for p in UV); U1=max(p[0] for p in UV)
V0=min(p[1] for p in UV); V1=max(p[1] for p in UV)
WD=U1-U0; DP=V1-V0; CU=(U0+U1)/2; CV=(V0+V1)/2
def X(f): return U0+f*WD
def Y(f): return V0+f*DP
def make(): return UVSculptor(PTS,T,_th)
def massing(s):
    s.walls(X(0.06),X(0.94),Y(0.04),Y(0.82),0,EAVE)
    s.box(X(0.06),X(0.94),Y(0.04),Y(0.82),EAVE,EAVE+0.45,mat='roof')
    s.walls(X(0.12),X(0.88),Y(0.82),Y(0.98),0,4.2)
    s.box(X(0.12),X(0.88),Y(0.82),Y(0.98),4.2,4.6,mat='roof')

def identity(s):
    s.win(((X(0.06),Y(0.04)),(X(0.94),Y(0.04))),0.056,1.15,4.9,7.6,"rect",mat='roof')
    s.win(((X(0.06),Y(0.04)),(X(0.94),Y(0.04))),0.167,1.15,4.9,7.6,"rect",mat='roof')
    s.win(((X(0.06),Y(0.04)),(X(0.94),Y(0.04))),0.278,1.15,4.9,7.6,"rect",mat='roof')
    s.win(((X(0.06),Y(0.04)),(X(0.94),Y(0.04))),0.389,1.15,4.9,7.6,"rect",mat='roof')
    s.win(((X(0.06),Y(0.04)),(X(0.94),Y(0.04))),0.500,1.15,4.9,7.6,"rect",mat='roof')
    s.win(((X(0.06),Y(0.04)),(X(0.94),Y(0.04))),0.611,1.15,4.9,7.6,"rect",mat='roof')
    s.win(((X(0.06),Y(0.04)),(X(0.94),Y(0.04))),0.722,1.15,4.9,7.6,"rect",mat='roof')
    s.win(((X(0.06),Y(0.04)),(X(0.94),Y(0.04))),0.833,1.15,4.9,7.6,"rect",mat='roof')
    s.win(((X(0.06),Y(0.04)),(X(0.94),Y(0.04))),0.944,1.15,4.9,7.6,"rect",mat='roof')
    s.win(((X(0.06),Y(0.04)),(X(0.94),Y(0.04))),0.100,3.0,0.5,3.9,"rect",mat='roof')
    s.win(((X(0.06),Y(0.04)),(X(0.94),Y(0.04))),0.300,3.0,0.5,3.9,"rect",mat='roof')
    s.win(((X(0.06),Y(0.04)),(X(0.94),Y(0.04))),0.500,3.0,0.5,3.9,"rect",mat='roof')
    s.win(((X(0.06),Y(0.04)),(X(0.94),Y(0.04))),0.700,3.0,0.5,3.9,"rect",mat='roof')
    s.win(((X(0.06),Y(0.04)),(X(0.94),Y(0.04))),0.900,3.0,0.5,3.9,"rect",mat='roof')
    s.win(((X(0.94),Y(0.04)),(X(0.94),Y(0.82))),0.083,1.1,4.9,7.6,"rect",mat='roof')
    s.win(((X(0.94),Y(0.04)),(X(0.94),Y(0.82))),0.250,1.1,4.9,7.6,"rect",mat='roof')
    s.win(((X(0.94),Y(0.04)),(X(0.94),Y(0.82))),0.417,1.1,4.9,7.6,"rect",mat='roof')
    s.win(((X(0.94),Y(0.04)),(X(0.94),Y(0.82))),0.583,1.1,4.9,7.6,"rect",mat='roof')
    s.win(((X(0.94),Y(0.04)),(X(0.94),Y(0.82))),0.750,1.1,4.9,7.6,"rect",mat='roof')
    s.win(((X(0.94),Y(0.04)),(X(0.94),Y(0.82))),0.917,1.1,4.9,7.6,"rect",mat='roof')
    s.win(((X(0.06),Y(0.82)),(X(0.06),Y(0.04))),0.083,1.1,4.9,7.6,"rect",mat='roof')
    s.win(((X(0.06),Y(0.82)),(X(0.06),Y(0.04))),0.250,1.1,4.9,7.6,"rect",mat='roof')
    s.win(((X(0.06),Y(0.82)),(X(0.06),Y(0.04))),0.417,1.1,4.9,7.6,"rect",mat='roof')
    s.win(((X(0.06),Y(0.82)),(X(0.06),Y(0.04))),0.583,1.1,4.9,7.6,"rect",mat='roof')
    s.win(((X(0.06),Y(0.82)),(X(0.06),Y(0.04))),0.750,1.1,4.9,7.6,"rect",mat='roof')
    s.win(((X(0.06),Y(0.82)),(X(0.06),Y(0.04))),0.917,1.1,4.9,7.6,"rect",mat='roof')
    s.win(((X(0.06),Y(0.04)),(X(0.94),Y(0.04))),0.88,1.5,0.15,3.5,"door")

def finish(s):
    s.band(X(0.06),X(0.94),Y(0.04),Y(0.82),8.0,8.65,mat='trim',off=0.10)
    s.band(X(0.06),X(0.94),Y(0.04),Y(0.82),4.15,4.55,mat='trim',off=0.07)
    s.box(X(0.36),X(0.64),Y(0.02),Y(0.07),8.65,TOTAL,mat='trim')
    s.box(X(0.080)-0.22,X(0.080)+0.22,Y(0.025),Y(0.055),4.4,8.1,mat='trim')
    s.box(X(0.185)-0.22,X(0.185)+0.22,Y(0.025),Y(0.055),4.4,8.1,mat='trim')
    s.box(X(0.290)-0.22,X(0.290)+0.22,Y(0.025),Y(0.055),4.4,8.1,mat='trim')
    s.box(X(0.395)-0.22,X(0.395)+0.22,Y(0.025),Y(0.055),4.4,8.1,mat='trim')
    s.box(X(0.500)-0.22,X(0.500)+0.22,Y(0.025),Y(0.055),4.4,8.1,mat='trim')
    s.box(X(0.605)-0.22,X(0.605)+0.22,Y(0.025),Y(0.055),4.4,8.1,mat='trim')
    s.box(X(0.710)-0.22,X(0.710)+0.22,Y(0.025),Y(0.055),4.4,8.1,mat='trim')
    s.box(X(0.815)-0.22,X(0.815)+0.22,Y(0.025),Y(0.055),4.4,8.1,mat='trim')
    s.box(X(0.920)-0.22,X(0.920)+0.22,Y(0.025),Y(0.055),4.4,8.1,mat='trim')

def stage5_fix(s):
    # Stage-5 fix: pressed-metal facade - relief columns/bases/capitals, corbelled arch, paterae, bracketed frieze, name parapet, storefronts
    for i in range(10):
        f=0.055+i*0.0989
        s.box(X(f)-0.26,X(f)+0.26,Y(0.012),Y(0.048),4.4,8.05,mat='trim')
        s.box(X(f)-0.4,X(f)+0.4,Y(0.012),Y(0.048),4.4,4.95,mat='accent')
        s.box(X(f)-0.4,X(f)+0.4,Y(0.012),Y(0.048),7.6,8.1,mat='accent')
    for t in (0.056,0.167,0.278,0.389,0.5,0.611,0.722,0.833,0.944):
        s.win(((X(0.06),Y(0.04)),(X(0.94),Y(0.04))),t,1.3,4.9,7.65,"rect",mat='roof')
    s.box(X(0.05),X(0.95),Y(0.01),Y(0.06),8.05,8.4,mat='trim')
    for i in range(9):
        f=0.11+i*0.0989
        s.box(X(f)-0.22,X(f)+0.22,Y(0.005),Y(0.045),8.42,8.72,mat='accent')
    s.brackets(((X(0.06),Y(0.015)),(X(0.94),Y(0.015))),8.95,n=14)
    s.box(X(0.34),X(0.66),Y(0.01),Y(0.07),8.75,TOTAL,mat='trim')
    s.box(X(0.40),X(0.60),Y(0.0),Y(0.03),8.92,9.5,mat='accent')
    for t in (0.1,0.3,0.5,0.7,0.9):
        s.win(((X(0.06),Y(0.04)),(X(0.94),Y(0.04))),t,3.5,0.45,3.95,"rect",mat='roof')
    s.win(((X(0.94),Y(0.04)),(X(0.94),Y(0.82))),0.07,1.3,4.9,7.65,"rect",mat='roof')

def build():
    s=make(); massing(s); identity(s); finish(s); stage5_fix(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 8.6m, total 9.7m from Section 7/photo proportions; Overture height null.',photo_credit='NRHP nomination Photos PDF / Section 7')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
