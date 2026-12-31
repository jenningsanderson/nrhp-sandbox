#!/usr/bin/env python3
"""U.S. Inspection Station--Sasabe, Arizona (14000243), AZ 286, Sasabe.
Evidence: 1937 Colonial Revival brick inspection station, side-gable asphalt roof, 5-bay symmetrical front, centered 10-light door+transom, paired outer windows, front-gable porte-cochere paired square columns lunette vent, brick chimneys splitting both side elevations, rear 3-bay shed dormer. Section 7 read.
MATCH: score36.9 dist3.1m area129m2 incl porte-cochere; fits 3-bay station. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u 12m at -20.2deg, v depth 8.5m, front facade at +v (unless body notes otherwise).
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="14000243"; NAME="U.S. Inspection Station--Sasabe, Arizona"; GERS="a6a662fa-1ab9-45c1-ab9b-011f8c813946"
ANG=-20.2; EAVE=3.8; TOTAL=6.0; W=12; D=8.5
WALL=[0.6, 0.32, 0.26, 1]; ROOF=[0.34, 0.32, 0.32, 1]; ACCENT=[0.16, 0.18, 0.2, 1]; TEXTURE="brick"
ANCHOR=(-111.54424885,31.48325807)
FOOTPRINTS=[{'gersId': 'a6a662fa-1ab9-45c1-ab9b-011f8c813946', 'version': 3, 'outline': [[-111.5442761, 31.4832857], [-111.544317, 31.4832959], [-111.5443315, 31.4832535], [-111.5442864, 31.4832422], [-111.5442984, 31.4832073], [-111.5442209, 31.483188], [-111.5442096, 31.4832209], [-111.5442003, 31.4832185], [-111.5441835, 31.4832674], [-111.5441908, 31.4832692], [-111.5441803, 31.4832998], [-111.5442641, 31.4833208], [-111.5442761, 31.4832857]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d000000a55f6c6bd5e25bc0dd1f949cb87b3f400a6af816d6e25bc078cab447b97b3f40b0abc953d6e25bc0732d5a80b67b3f4016ea9f96d5e25bc00e0cc5c2b57b3f40f8d0f4c8d5e25bc03fb03e79b37b3f402ed3e583d4e25bc0d4d17135b27b3f40d58a8054d4e25bc0623e6a5db47b3f404cbe7e2dd4e25bc07a522635b47b3f4076e107e7d3e25bc013398e69b77b3f402e32a605d4e25bc0012ac187b77b3f4028e89bd9d3e25bc0d1292389b97b3f40c3781739d5e25bc0007a75e9ba7b3f40a55f6c6bd5e25bc0dd1f949cb87b3f40",-111.54424885,31.48325807)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)

    s.walls(-6,6,-4.25,4.25,0,3.8)
    s.roof_gable(-6,6,-4.25,4.25,3.8,6.0,axis='u',over=0.4)
#STAGE2
    s.win(F,0.5,1.2,0.15,2.9,'door')
    for t in (0.10,0.20,0.36,0.64,0.80,0.90): s.win(F,t,0.85,1.15,2.85)
    for t in (0.12,0.28,0.72,0.88): s.win(Bk,t,0.9,1.15,2.85)
    for seg in (Lf,Rt):
        s.win(seg,0.28,0.9,1.1,2.8); s.win(seg,0.72,0.9,1.1,2.8)
        s.win(seg,0.28,0.75,4.15,5.15); s.win(seg,0.72,0.75,4.15,5.15)
#STAGE3
    for u in (-2.6,2.6):
        s.column(u-0.35,7.6,0,3.2,0.16,mat='trim'); s.column(u+0.35,7.6,0,3.2,0.16,mat='trim')
    s.roof_gable(-3.2,3.2,4.25,8.0,3.2,4.7,axis='v',over=0.25)
    s.win(((-3.2,8.0),(3.2,8.0)),0.5,0.9,3.65,4.35,'disc')
    s.chimney(-6.2,0,0,6.4,1.1); s.chimney(6.2,0,0,6.4,1.1)
    s.walls(-2.4,2.4,-5.6,-4.0,4.35,5.55,sides='SEW')
    s.roof_shed_v(-2.4,2.4,-5.6,-4.0,5.55,5.95,over=0.15)
    for t in (0.22,0.5,0.78): s.win(((-2.4,-5.6),(2.4,-5.6)),t,0.8,4.6,5.4)
    s.band(-6,6,-4.25,4.25,0,0.55,mat='trim',off=0.06)

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.8m/total 6.0m from nomination form, documented dimensions and photo proportion; flat roofs pale behind parapets where applicable.",photo_credit="NRHP nomination text/photos or substitute cited in README")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
