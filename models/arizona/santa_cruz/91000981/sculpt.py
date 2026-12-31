#!/usr/bin/env python3
"""Canelo School (91000981), 18 mi. SE of Sonoita on AZ 93, Canelo.
Evidence: NPS nomination Text (Section 7/form) read + Photos PDF viewed, cache-az2-1. 1912 Canelo one-room adobe school 42x22ft, 1 story rectangular, low-pitched front-gable tin roof (1934 over cedar), plastered adobe, bell tower 4x4ft pyramidal roof front, east 4 windows+door, west 5 windows, north front door, south blank; photo bell tower + tin gable. Openings follow text counts (east/west assignment to modelled sides inferred).
MATCH: GERS dea1475a-9d08-4706-8830-0d072cc19889 v2 score 55.6 dist 4.8m area 75.9m2 margin 55.6; ['dist 4.8m', "name-sim 0.81 'Canille School'"]. Anchor=footprint ring vertex-mean, never NRHP point [-110.51066763999995, 31.542186800000025].
Frame: u front width 6.2m at 4.6deg, v depth 12.8m, front +v, centre offset (0,0). No generator; explicit dimensions."""
import math, sys
from pathlib import Path
REF="91000981"; NAME='Canelo School'; GERS="dea1475a-9d08-4706-8830-0d072cc19889"
ANG=4.6; EAVE=3.4; TOTAL=5.0; W=6.2; D=12.8; CU=0; CV=0
WALL=[0.88, 0.82, 0.72, 1]; ROOF=[0.62, 0.6, 0.58, 1]; ACCENT=[0.32, 0.28, 0.24, 1]; TEXTURE="adobe"
ANCHOR=(-110.51065420,31.54208490)
FOOTPRINTS=[{'gersId': 'dea1475a-9d08-4706-8830-0d072cc19889', 'version': 2, 'outline': [[-110.5106292, 31.5421459], [-110.5106902, 31.5421419], [-110.5106792, 31.5420239], [-110.5106182, 31.5420279], [-110.5106292, 31.5421459]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000007d981826aea05bc01629de12ca8a3f40d0d8f225afa05bc0934ac2cfc98a3f40d6afcff7aea05bc07f260c14c28a3f40836ff5f7ada05bc002052857c28a3f407d981826aea05bc01629de12ca8a3f40",-110.51065420,31.54208490)
T,_th=uv_transform(ANG)
U0=CU-W/2; U1=CU+W/2; V0=CV-D/2; V1=CV+D/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis='v',over=0.45)
    # openings on modelled walls (segments F/Bk/Lf/Rt are modelled rect, not footprint bbox)
    s.win(F,.5,1.1,0.15,2.6,'door')
    for t in (.18,.38,.58,.78,.92): s.win(Rt,t,0.95,1.1,2.7)
    for t in (.2,.42,.64,.86): s.win(Lf,t,0.95,1.1,2.7); s.win(Lf,.08,1.0,0.15,2.5,'door')
    # features/materials refinement
    for du,dv in ((-0.8,-0.8),(0.8,-0.8),(-0.8,0.8),(0.8,0.8)): s.column(du,V1-1.6+dv,TOTAL-0.7,TOTAL+0.9,0.09)
    s.pyramid(0,V1-1.6,1.25,1.25,TOTAL+0.9,TOTAL+1.9,mat='roof')
    s.box(-0.35,0.35,V1-1.95,V1-1.25,TOTAL-0.1,TOTAL+0.65,mat='accent')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.4m/total 5.0m from nomination form/photo proportion"+(" and Overture height" if False else "")+"; inference flagged in README.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
