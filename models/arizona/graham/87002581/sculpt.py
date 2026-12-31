#!/usr/bin/env python3
"""Talley, William, House (87002581), 219 Eleventh St., Safford.
Evidence: 1926 Spanish Colonial Revival wood frame stucco 40x30ft, gable with cross gable red Spanish tile, flush curved cornice, triple-arched focal windows, heavy plank door brick surround, shed-roof porch triple round arch on brick piers; form+photo viewed (Text not digitized).
MATCH: chosen GERS 1d349229-7654-4055-84d1-bb026e9be37a score 22.5 dist 33.7m area 281.6m2 name 'William Talley House'. named footprint 33.7m south chosen; identity_held
Anchor = footprint ring vertex-mean, never NRHP point. Frame u=23.6m at -72.2deg, v=18.0m, front +v long side (street side inferred).
Stage-5 fix: shrunk to 40x30 ft; shed-roof porch with triple round arches on brick piers attached, triple-arched focal windows, cross gable; unevidenced chimney removed. Modelled block 12.2x9.1 m centred on footprint bbox centre (CU,CV); openings/porch on modelled walls, not footprint bbox.
No procedural generator; explicit dimensions/features from evidence above."""
import sys
from pathlib import Path
REF="87002581"; NAME='Talley, William, House'; GERS="1d349229-7654-4055-84d1-bb026e9be37a"
ANG=-72.2; EAVE=3.6; TOTAL=6.2; W=12.19; D=9.14  # modelled dims (stage-5), footprint bbox 23.6x18.0 m
WALL=[0.84, 0.78, 0.68, 1]; ROOF=[0.62, 0.34, 0.24, 1]; ACCENT=[0.25,0.27,0.3,1]; TEXTURE="stucco"
ANCHOR=(-109.70978962,32.82727150)
FOOTPRINTS=[{'gersId': '1d349229-7654-4055-84d1-bb026e9be37a', 'version': 2, 'outline': [[-109.7097937, 32.8273515], [-109.7098172, 32.8273515], [-109.7098172, 32.8273426], [-109.7098615, 32.8273426], [-109.7098615, 32.8273004], [-109.7098696, 32.8273004], [-109.7098696, 32.8272638], [-109.7098602, 32.8272638], [-109.7098603, 32.8272261], [-109.7098408, 32.8272261], [-109.7098409, 32.8271539], [-109.7097562, 32.8271538], [-109.7097562, 32.8271634], [-109.7096938, 32.8271634], [-109.7096937, 32.8272127], [-109.7097426, 32.8272128], [-109.7097426, 32.8272511], [-109.709703, 32.8272511], [-109.7097029, 32.8273238], [-109.7097452, 32.8273239], [-109.7097452, 32.8273571], [-109.7097937, 32.8273571], [-109.7097937, 32.8273515]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000170000000a1a8e426d6d5bc0f56569a7e6694040da081fa56d6d5bc0f56569a7e6694040da081fa56d6d5bc037cbc05ce669404021cced5e6e6d5bc037cbc05ce669404021cced5e6e6d5bc0defbc0fae46940402d1be7806e6d5bc0defbc0fae46940402d1be7806e6d5bc01415bbc7e3694040d9ee79596e6d5bc01415bbc7e3694040a44ee5596e6d5bc0e5f27a8be269404074571b086e6d5bc0e5f27a8be26940403fb786086e6d5bc022a1d22de069404087c844a56c6d5bc08de1fb2ce069404087c844a56c6d5bc05eb9837de0694040224b8b9f6b6d5bc05eb9837de069404058eb1f9f6b6d5bc0fdaa121be2694040fee4396c6c6d5bc0926ae91be2694040fee4396c6c6d5bc03e0a325de3694040e1b721c66b6d5bc03e0a325de36940401658b6c56b6d5bc0ea190cbfe56940408d9f21776c6d5bc07fd9e2bfe56940408d9f21776c6d5bc0844e63d6e66940400a1a8e426d6d5bc0844e63d6e66940400a1a8e426d6d5bc0f56569a7e6694040",-109.70978962,32.82727150)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2; CU=2.29; CV=0.47  # footprint bbox centre in uv frame
U0,U1,V0,V1=CU-W2,CU+W2,CV-D2,CV+D2  # modelled walls
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis='u',over=0.45)
    s.roof_gable(CU+0-2.5,CU+0+2.5,V0,V1,EAVE,5.95,axis='v',over=0.35)  # cross gable, perpendicular axis
    s.win(F,0.136,0.68,0.9,2.7,'arch')
    s.win(F,0.200,0.68,0.9,2.7,'arch')
    s.win(F,0.264,0.68,0.9,2.7,'arch')
    s.win(Lf,0.250,0.95,0.9,2.7,'arch')
    s.win(Lf,0.500,0.95,0.9,2.7,'arch')
    s.win(Lf,0.750,0.95,0.9,2.7,'arch')
    s.win(Rt,0.250,0.95,0.9,2.7,'arch')
    s.win(Rt,0.500,0.95,0.9,2.7,'arch')
    s.win(Rt,0.750,0.95,0.9,2.7,'arch')
    s.win(Bk,0.250,0.95,0.9,2.7,'arch')
    s.win(Bk,0.500,0.95,0.9,2.7,'arch')
    s.win(Bk,0.750,0.95,0.9,2.7,'arch')
    s.win(F,0.720,1.15,0.1,2.3,'door')
    s.box(-2.59,7.17,V1,V1+1.9,0,0.18,mat='trim')  # porch deck
    s.roof_shed_v(-2.59,7.17,V1-0.05,V1+1.9,3.02,2.72,over=0.2)  # shed porch roof attached to front wall
    s.box(-2.83,-2.35,V1+1.42,V1+1.9,0.18,2.74,mat='wall')  # brick porch pier
    s.box(0.42,0.90,V1+1.42,V1+1.9,0.18,2.74,mat='wall')  # brick porch pier
    s.box(3.67,4.15,V1+1.42,V1+1.9,0.18,2.74,mat='wall')  # brick porch pier
    s.box(6.93,7.41,V1+1.42,V1+1.9,0.18,2.74,mat='wall')  # brick porch pier
    s.win(((-2.59,V1+1.66),(7.17,V1+1.66)),0.167,1.85,0.55,2.68,'arch')  # triple round porch arch between piers
    s.win(((-2.59,V1+1.66),(7.17,V1+1.66)),0.500,1.85,0.55,2.68,'arch')  # triple round porch arch between piers
    s.win(((-2.59,V1+1.66),(7.17,V1+1.66)),0.833,1.85,0.55,2.68,'arch')  # triple round porch arch between piers
    s.steps(((-2.59,V1+1.9),(7.17,V1+1.9)),0.5,w=2.0,top=0.3,n=2)
    s.band(U0,U1,V0,V1,EAVE-0.28,EAVE,mat='trim',off=0.07)  # cornice/eaves band on modelled walls
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 6.0m from form stories + photo proportion.",photo_credit="NRHP nomination Photos PDF / Historic Building Form")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
