#!/usr/bin/env python3
"""Ray Opera House (78001997), 111 Main St., Ray.
Evidence read/viewed 2026-12-30: 2-story frame opera house, fieldstone foundation, curved roof concealed by stamped-metal false front simulating rusticated stone, plate-glass storefront flanking center doorway plus north stair entrance, four 1/1 upper windows with semicircular pediment head casings, classical cornice with consoles/dentils, Ray Opera House name block. Photo viewed.
Match: reassigned by name-sim 0.81 'Ray Opera House Museum' 132m SE; nearer unnamed houses rejected; held. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u at ANG degrees from east, v 90deg CCW from u; X(f)/Y(f) map 0..1
across footprint UV extents. No procedural generator; explicit massing,
identity and finish below from the evidence above. Rounds: stage-1 massing,
stage-2 identity/openings, stage-3 materials/finish candidate (no stage-4;
judge gate), stage-5 fix of judge largest discrepancy; re-judge pending, no self-judging."""
import math, sys
from pathlib import Path
REF='78001997'; NAME='Ray Opera House'; GERS='abecd2b3-ee9e-4461-a40c-0dcde95e4f9d'
ANG=0; EAVE=7.6; TOTAL=9.7
WALL=[0.72, 0.66, 0.58, 1]; ROOF=[0.4, 0.38, 0.36, 1]; ACCENT=[0.55, 0.48, 0.4, 1]; TEXTURE='metal'
ANCHOR=(-103.16593879999999,48.34377135)
FOOTPRINTS=[
 {"gersId": 'abecd2b3-ee9e-4461-a40c-0dcde95e4f9d', "version": 1, "outline": [[-103.1658025, 48.3438238], [-103.1660749, 48.343824], [-103.1660751, 48.3437189], [-103.1658027, 48.3437187], [-103.1658025, 48.3438238]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000500000015c616829cca59c0114b146b022c4840ef0b9ef8a0ca59c03acac16c022c484084cb74f9a0ca59c030421dfbfe2b4840aa85ed829cca59c006c36ff9fe2b484015c616829cca59c0114b146b022c4840',-103.16593879999999,48.34377135)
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
    s.walls(X(0.04),X(0.94),Y(0.06),Y(0.94),0,EAVE)
    s.roof_gable(X(0.04),X(0.92),Y(0.06),Y(0.94),EAVE,8.7,axis='u')
    s.walls(X(0.94),X(0.99),Y(0.04),Y(0.96),0,8.8)

def identity(s):
    s.win(((X(0.99),Y(0.04)),(X(0.99),Y(0.96))),0.125,1.05,4.7,7.0,"rect",mat='roof')
    s.win(((X(0.99),Y(0.04)),(X(0.99),Y(0.96))),0.375,1.05,4.7,7.0,"rect",mat='roof')
    s.win(((X(0.99),Y(0.04)),(X(0.99),Y(0.96))),0.625,1.05,4.7,7.0,"rect",mat='roof')
    s.win(((X(0.99),Y(0.04)),(X(0.99),Y(0.96))),0.875,1.05,4.7,7.0,"rect",mat='roof')
    s.win(((X(0.99),Y(0.04)),(X(0.99),Y(0.96))),0.28,3.4,0.5,3.5)
    s.win(((X(0.99),Y(0.04)),(X(0.99),Y(0.96))),0.72,3.4,0.5,3.5)
    s.win(((X(0.99),Y(0.04)),(X(0.99),Y(0.96))),0.5,1.5,0.15,3.4,"door")
    s.win(((X(0.99),Y(0.04)),(X(0.99),Y(0.96))),0.92,1.1,0.15,3.0,"door")
    s.win(((X(0.04),Y(0.06)),(X(0.94),Y(0.06))),0.125,1.0,4.7,7.0,"rect",mat='roof')
    s.win(((X(0.04),Y(0.06)),(X(0.94),Y(0.06))),0.375,1.0,4.7,7.0,"rect",mat='roof')
    s.win(((X(0.04),Y(0.06)),(X(0.94),Y(0.06))),0.625,1.0,4.7,7.0,"rect",mat='roof')
    s.win(((X(0.04),Y(0.06)),(X(0.94),Y(0.06))),0.875,1.0,4.7,7.0,"rect",mat='roof')
    s.win(((X(0.94),Y(0.94)),(X(0.04),Y(0.94))),0.125,1.0,4.7,7.0,"rect",mat='roof')
    s.win(((X(0.94),Y(0.94)),(X(0.04),Y(0.94))),0.375,1.0,4.7,7.0,"rect",mat='roof')
    s.win(((X(0.94),Y(0.94)),(X(0.04),Y(0.94))),0.625,1.0,4.7,7.0,"rect",mat='roof')
    s.win(((X(0.94),Y(0.94)),(X(0.04),Y(0.94))),0.875,1.0,4.7,7.0,"rect",mat='roof')

def finish(s):
    s.band(X(0.94),X(0.99),Y(0.04),Y(0.96),8.15,8.8,mat='trim',off=0.09)
    s.box(X(0.93),X(1.0),Y(0.34),Y(0.66),8.8,TOTAL,mat='trim')
    s.steps(((X(0.99),Y(0.04)),(X(0.99),Y(0.96))),0.5,w=3.0,top=0.5,n=2)

def stage5_fix(s):
    # Stage-5 fix: rusticated false front, classical cornice/consoles/dentils, name block, pedimented windows, plate glass
    for h in (1.0,1.9,2.8,3.7,4.6,5.5,6.4,7.3):
        s.box(X(0.985),X(1.005),Y(0.06),Y(0.94),h,h+0.09,mat='accent')
    s.box(X(0.96),X(1.035),Y(0.02),Y(0.98),8.5,8.95,mat='trim')
    for i in range(13):
        f=0.07+i*0.0717
        s.box(X(0.98),X(1.02),Y(f)-0.14,Y(f)+0.14,8.22,8.5,mat='trim')
    for f in (0.125,0.375,0.625,0.875):
        s.box(X(0.97),X(1.015),Y(f)-0.18,Y(f)+0.18,7.55,8.25,mat='trim')
        s.win(((X(0.99),Y(0.04)),(X(0.99),Y(0.96))),f,1.15,4.6,7.15,"arch",mat='roof')
    s.box(X(0.985),X(1.02),Y(0.32),Y(0.68),8.95,TOTAL,mat='trim')
    s.box(X(1.005),X(1.03),Y(0.38),Y(0.62),9.12,9.52,mat='accent')
    for t in (0.27,0.73):
        s.win(((X(0.99),Y(0.04)),(X(0.99),Y(0.96))),t,3.9,0.4,3.6,"rect",mat='roof')
    for f in (0.06,0.47,0.53,0.94):
        s.box(X(0.975),X(1.01),Y(f)-0.16,Y(f)+0.16,0,3.85,mat='trim')

def build():
    s=make(); massing(s); identity(s); finish(s); stage5_fix(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.6m, total 9.2m from Section 7/photo proportions; Overture height null.',photo_credit='NRHP nomination Photos PDF / Section 7')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
