#!/usr/bin/env python3
"""Lanier County Auditorium and Grammar School (86000743), E. Church Ave., Lakeland.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-ga3). 1925 Lloyd Greer; two separate one-story brick-and-concrete buildings over raised basements, arched keystoned recessed entries, modified hipped roofs, concrete keystones/quoins/wall below window level, gablets, original chimneys, grouped windows under wide eaves. Photos 1-15 viewed: photo 1 overview grammar left/auditorium right facing NW; photo 8 auditorium front facing NW (central arched gablet entry, grouped windows, quoins, raised light basement, chimneys at end). Matched footprint is the eastern/right building = auditorium; grammar school (second contributing building) NOT modelled - one model per matched GERS.
MATCH: score 90.0 point-in-footprint, margin 65.4; 18.6x35.7m. Identity: auditorium by overview position (right/east); identity_held flag for which-of-two naming. Anchor = footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="86000743"; NAME="Lanier County Auditorium and Grammar School"; GERS="2fa3d027-7b5f-419f-9f8c-c960a70729dd"
ANCHOR=(-83.07208968,31.0430188)
FOOTPRINTS=[{'gersId': '2fa3d027-7b5f-419f-9f8c-c960a70729dd', 'version': 2, 'outline': [[-83.0722179, 31.0431634], [-83.0721537, 31.0428456], [-83.0719614, 31.0428742], [-83.0720257, 31.043192], [-83.0722179, 31.0431634]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000e4abd3379fc454c05962afc10c0b3f4044728d2a9ec454c00ac7e2edf70a3f40c3e4fc039bc454c098d7b6cdf90a3f402d7eae119cc454c0e77283a10e0b3f40e4abd3379fc454c05962afc10c0b3f40",-83.07208968,31.0430188)
ANG=100; EAVE=5.6; TOTAL=8.0
T,_th=uv_transform(ANG)
U0,U1,V0,V1=-17.9,17.9,-9.3,9.3
WALL=[0.5,0.27,0.21,1]; ROOF=[0.42,0.4,0.38,1]; ACCENT=[0.84,0.81,0.74,1]; TEXTURE="brick"
F=((U1,V0),(U0,V0)); Bk=((U0,V1),(U1,V1)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: one-story auditorium over raised basement, modified hipped roof, wide eaves, entry gablet (east/front)
    s.walls(U0,U1,V0,V1,0,1.6,mat='trim'); s.walls(U0,U1,V0,V1,1.6,EAVE)
    s.roof_hip(U0,U1,V0,V1,EAVE,TOTAL,8.5,over=0.45)  # stage-5: reduced heavy overhang swallowing eave
    s.walls(-2.2,2.2,-10.2,V0,0,4.9); s.roof_gable(-2.2,2.2,-10.2,-7.5,4.9,6.3,axis='v',over=0.3)
    # === STAGE2 ===
    # recessed arched/keystoned entry; grouped classroom/auditorium windows under wide eaves
    Ef=((2.2,-10.2),(-2.2,-10.2)); s.win(Ef,0.5,1.8,1.4,4.3,'arch')
    for t in (0.09,0.24,0.38,0.62,0.76,0.91):
        s.win(F,t,2.7,2.3,5.0)
    # stage-5: auditorium rear is a tall largely-blank wall (photo 10), not uniform grouped windows
    for t in (0.16,0.84):
        s.win(Bk,t,1.2,3.9,5.05)  # small high rear windows only; centre rear wall blank
    for seg in (Lf,Rt):
        for t in (0.3,0.7): s.win(seg,t,2.2,2.3,5.0)
    for t in (0.2,0.5,0.8):  # raised-basement windows
        s.win(F,t,1.4,0.45,1.35); s.win(Bk,t,1.4,0.45,1.35)
    # === STAGE3 ===
    for u in (U0+0.35,U1-0.35):  # concrete quoins
        for v in (V0+0.35,V1-0.35):
            for h in (1.7,2.7,3.7,4.7): s.box(u-0.38,u+0.38,v-0.38,v+0.38,h,h+0.55,mat='trim')
    s.band(U0,U1,V0,V1,1.55,1.85,mat='trim',off=0.07)  # concrete below window level
    s.band(U0,U1,V0,V1,5.25,5.6,mat='trim',off=0.09)
    s.chimney(14.5,-3.0,6.4,9.2,0.85); s.chimney(14.5,3.0,6.4,9.2,0.85); s.chimney(-15.0,0,6.4,9.2,0.85)
    s.steps(Ef,0.5,w=2.8,top=1.35,n=5)
    # === STAGE5 fix (f-ga3, judge largest discrepancy) folded in above ===
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.6m/total 8.0m from raised-basement one-story form + photo proportion; Overture height 4.30m noted. Chimneys to 9.2m.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
