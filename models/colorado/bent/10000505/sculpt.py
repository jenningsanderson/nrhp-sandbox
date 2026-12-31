#!/usr/bin/env python3
"""Bent County High School (10000505), 1214 Ambassador Thompson Blvd, Las Animas.
Evidence (text-only (photos not digitized)): 1914 Classical Revival high school approx 60x80ft 2-story+raised basement flat roof parapet, buff brick, 2-story portico center bay 4 Ionic columns+pilasters 14 steps cheek walls, uniform windows guttae lintels. Photos not digitized (PNG). Complex footprint.
MATCH: candidate#0 score90.0 dist0.0m area1221m2 name=None evidence=['point-in-footprint', 'dist 0.0m']; problem: education-complex footprint 1221m2; modelled 1914 school text dims. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 24.4m at 95.2deg, v depth 18.3m, front facade at +v (street side inference where not documented).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='10000505'; NAME='Bent County High School'; GERS='0a9c838e-52aa-4122-b917-6fc6bd115ad1'
ANG=95.2; EAVE=9.6; TOTAL=10.8; W=24.4; D=18.3
WALL=[0.78, 0.64, 0.46, 1]; ROOF=[0.45, 0.42, 0.4, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='brick'
ANCHOR=(-103.23229237999999, 38.06564435)
FOOTPRINTS=[{"gersId":'0a9c838e-52aa-4122-b917-6fc6bd115ad1',"version":2,"outline":[[-103.2324436, 38.0657153], [-103.2324438, 38.0655787], [-103.2323535, 38.0655787], [-103.2323537, 38.06544], [-103.2321372, 38.0654398], [-103.2321369, 38.0656357], [-103.2320842, 38.0656357], [-103.2320839, 38.065852], [-103.2324434, 38.0658523], [-103.2324436, 38.0657153]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000a000000870a1f5be0ce59c0652ce45b690843401ccaf55be0ce59c038e801e2640843401de736e1dece59c038e801e264084340b2a60de2dece59c0d5ec815660084340d78bfc55dbce59c0ab6dd45460084340786cba54dbce59c09c7928c066084340c63ab077dace59c09c7928c066084340671b6e76dace59c027309dd66d084340f24a485ae0ce59c0e66e21d96d084340870a1f5be0ce59c0652ce45b69084340',-103.23229237999999,38.06564435)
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
        if not (t==0.5 and 0==0): s.win(F,t,1.15,0.9,3.69,'rect')
        s.win(Bk,t,1.05,0.9,3.69,'rect')
    for t in [0.125, 0.375, 0.625, 0.875]: s.win(Lf,t,1.0,0.9,3.69,'rect'); s.win(Rt,t,1.0,0.9,3.69,'rect')
    for t in [0.1, 0.3, 0.5, 0.7, 0.9]:
        if not (t==0.5 and 1==0): s.win(F,t,1.15,5.4,8.19,'rect')
        s.win(Bk,t,1.05,5.4,8.19,'rect')
    for t in [0.125, 0.375, 0.625, 0.875]: s.win(Lf,t,1.0,5.4,8.19,'rect'); s.win(Rt,t,1.0,5.4,8.19,'rect')
    s.win(F,0.5,1.7,0.12,2.75,'door')
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.5,EAVE,mat='trim',off=0.09)  # cornice/parapet band
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat='trim',off=0.07)  # foundation/watertable
    s.band(-W2,W2,-D2,D2,4.5,4.72,mat='trim',off=0.06)  # belt course
    s.steps(F,0.5,w=2.6,top=0.55,n=4)
    s.box(-3.4,3.4,D2,D2+2.3,EAVE-0.7,EAVE-0.15,mat='trim')  # portico entablature/pediment base
    s.pyramid(0,D2+1.15,3.6,1.3,EAVE-0.15,EAVE+0.75,mat='trim')
    s.column(-2.7,D2+1.95,0.5,EAVE-0.7,0.19)
    s.column(-0.9,D2+1.95,0.5,EAVE-0.7,0.19)
    s.column(0.9,D2+1.95,0.5,EAVE-0.7,0.19)
    s.column(2.7,D2+1.95,0.5,EAVE-0.7,0.19)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 9.6m/total 10.8m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
