#!/usr/bin/env python3
"""US Post Office--Fort Morgan Main (86000177), 300 State St., Fort Morgan.
Evidence (text+photos): Classical Federal square tan Flemish-bond brick post office, monumental pediment 4 columns front entrance, flat asphalt roof balustrade, granite steps, tall double-hung windows, Palladian side windows. Photo1 viewed.
MATCH: candidate#0 score30.5 dist9.5m area615m2 name=None evidence=['dist 9.5m']; problem: assumptive nearest 9.5m. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 32.1m at 179.6deg, v depth 19.0m, front facade at +v (street side inference where not documented).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='86000177'; NAME='US Post Office--Fort Morgan Main'; GERS='fa8eb54a-f17e-44c4-9e34-b76e094bbd2f'
ANG=179.6; EAVE=6.2; TOTAL=7.4; W=32.1; D=19.0
WALL=[0.8, 0.68, 0.5, 1]; ROOF=[0.45, 0.42, 0.4, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='brick'
ANCHOR=(-103.79983302000001, 40.2490496)
FOOTPRINTS=[{"gersId":'fa8eb54a-f17e-44c4-9e34-b76e094bbd2f',"version":2,"outline":[[-103.7996811, 40.2491176], [-103.8000593, 40.2491197], [-103.8000609, 40.2489476], [-103.7996827, 40.2489455], [-103.7996811, 40.2491176]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000005000000adeea2f92df359c0d36de415e31f44401517ec2b34f359c009258227e31f4440bc13a23234f359c07735d483dd1f444054eb58002ef359c0417e3672dd1f4440adeea2f92df359c0d36de415e31f4440',-103.79983302000001,40.2490496)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.box(-W2,W2,-D2,D2,EAVE,TOTAL,mat='roof')  # flat roof/parapet
    # Stage 2: openings/features
    for t in [0.1, 0.3, 0.5, 0.7, 0.9]:
        if not (t==0.5 and 0==0): s.win(F,t,1.15,0.9,4.37,'rect')
        s.win(Bk,t,1.05,0.9,4.37,'rect')
    for t in [0.125, 0.375, 0.625, 0.875]: s.win(Lf,t,1.0,0.9,4.37,'rect'); s.win(Rt,t,1.0,0.9,4.37,'rect')
    s.win(F,0.5,1.7,0.12,2.75,'door')
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.5,EAVE,mat='trim',off=0.09)  # cornice/parapet band
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat='trim',off=0.07)  # foundation/watertable
    s.steps(F,0.5,w=2.6,top=0.55,n=4)
    s.box(-3.4,3.4,D2,D2+2.3,EAVE-0.7,EAVE-0.15,mat='trim')  # portico entablature/pediment base
    s.pyramid(0,D2+1.15,3.6,1.3,EAVE-0.15,EAVE+0.75,mat='trim')
    s.column(-2.7,D2+1.95,0.5,EAVE-0.7,0.19)
    s.column(-0.9,D2+1.95,0.5,EAVE-0.7,0.19)
    s.column(0.9,D2+1.95,0.5,EAVE-0.7,0.19)
    s.column(2.7,D2+1.95,0.5,EAVE-0.7,0.19)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.2m/total 7.4m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
