#!/usr/bin/env python3
"""Bleckley County Courthouse (80000975), Courthouse Sq., Cochran.
Evidence: NPS nomination Section 7 + Photos PDF (cache-ga5). Neo-Classical rectangular cross-plan courthouse, deep red brick with stone trim/quoins, projecting Doric tetrastyle portico, domed clock tower in three stages behind pediment, round-arched first-story windows with keystones, rectangular second-story windows. Text read; Photos PDF not digitized (labelled text-only).
MATCH: Score90 point-in-footprint, margin90, area751.9. GERS 8f51fb9a-4b01-4f3c-9d49-ffad27b0d4b3 v3 score 90.0 dist 0.0m area 751.9m2.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 136.7deg, front at +v (inferred street side; openings on all elevations).
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="80000975"; NAME='Bleckley County Courthouse'; GERS="8f51fb9a-4b01-4f3c-9d49-ffad27b0d4b3"
ANG=136.7; EAVE=7.6; TOTAL=16.4
U0,U1,V0,V1=-18,18,-10,7
WALL=[0.48, 0.2, 0.16, 1]; ROOF=[0.35, 0.36, 0.38, 1]; ACCENT=[0.82, 0.79, 0.72, 1]; TEXTURE="brick"
ANCHOR=(-83.35534012,32.38754200)
FOOTPRINTS=[{'gersId': '8f51fb9a-4b01-4f3c-9d49-ffad27b0d4b3', 'version': 3, 'outline': [[-83.355457, 32.387534], [-83.355345, 32.387444], [-83.355309, 32.387476], [-83.355209, 32.387396], [-83.355082, 32.387509], [-83.355391, 32.387757], [-83.355512, 32.387649], [-83.355416, 32.387571], [-83.355457, 32.387534]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000090000009888b7cebfd654c0460bd0b69a3140400473f4f8bdd654c00684d6c3973140405ebef561bdd654c011fe45d098314040ac8f87bebbd654c0f54c2f31963140407d59daa9b9d654c0edf318e599314040bc92e4b9bed654c0c5e57805a23140407a5567b5c0d654c0dfa9807b9e314040691ec022bfd654c063f030ed9b3140409888b7cebfd654c0460bd0b69a314040",-83.35534012,32.38754200)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE); s.walls(-7,7,V1-2,V1+3.5,0,EAVE)
    # Stage 5 fix: shallower hip so the three-stage tower rises clear; portico in front.
    s.roof_hip(U0,U1,V0,V1,EAVE,9.1,8.5,over=0.4)
    s.box(-3.4,3.4,-3.9,2.9,EAVE,11.4,mat='wall')
    s.cyl(0,-0.5,2.55,11.4,13.8,mat='trim'); s.cone(0,-0.5,2.9,13.8,16.4,mat='roof',seg=12)
    for seg in (((-2.55,-0.5),(2.55,-0.5)),((2.55,-0.5),(-2.55,-0.5)),
                ((0,-3.05),(0,2.05)),((0,2.05),(0,-3.05))):
        s.win(seg,0.5,1.5,11.95,13.35,'disc')
    for t in (0.1,0.24,0.76,0.9):
        s.win(F,t,1.2,1.0,3.6,'arch'); s.win(F,t,1.2,4.6,6.9)
    for t in [i/9 for i in range(1,9)]:
        s.win(Bk,t,1.2,1.0,3.6,'arch'); s.win(Bk,t,1.2,4.6,6.9)
    PF=((-7,V1+3.5),(7,V1+3.5))
    for t in (0.18,0.82):
        s.win(PF,t,1.25,1.0,3.6,'arch'); s.win(PF,t,1.25,4.6,6.9)
    s.win(PF,0.5,2.2,0.15,3.9,'arch')
    for t in (0.2,0.4,0.6,0.8):
        s.win(Lf,t,1.1,1.0,3.6,'arch'); s.win(Lf,t,1.1,4.6,6.9)
        s.win(Rt,t,1.1,1.0,3.6,'arch'); s.win(Rt,t,1.1,4.6,6.9)
    for u in (-5.4,-1.8,1.8,5.4):
        s.column(u,V1+3.35,0,7.05,0.43); s.box(u-0.55,u+0.55,V1+2.8,V1+3.9,0,0.45,mat='trim')
    s.box(-7.3,7.3,V1+2.55,V1+4.05,7.05,7.85,mat='trim')
    s.pyramid(0,V1+3.3,7.3,0.85,7.85,9.55,mat='trim')
    s.band(U0,U1,V0,V1,7.25,7.6,mat='trim',off=0.09); s.band(U0,U1,V0,V1,4.05,4.3,mat='trim',off=0.07)
    for u in (U0+0.4,U1-0.4):
        for v in (V0+0.4,V1-0.4): s.box(u-0.4,u+0.4,v-0.4,v+0.4,0,EAVE,mat='trim')
    s.steps(((-7,V1+3.5),(7,V1+3.5)),0.5,w=4.6,top=0.45,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.6m/total 15.5m from nomination form, photo proportion and footprint scale; Overture height 12.305906295776367 noted not blindly used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
