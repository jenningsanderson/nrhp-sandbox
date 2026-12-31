#!/usr/bin/env python3
"""Oddfellows Home (87002571), 808 Eighth Ave., Safford.
Evidence: 1921 Tudor Revival brick with stone detail, 2 stories 45x75ft, gable with two cross gables wood shingle, plain boxed cornice, casement windows (10-light second story), double wood door in quoined stone arch, arched arcade with central oriel, stone belt courses; form+photo viewed, Text is resubmission only.
MATCH: chosen GERS 3e5b211e-1f7b-43fc-ae8c-b3399d318790 score 8.9 dist 31.1m area 412.0m2 name 'Safford City Hall Annex'. Safford City Hall Annex footprint 31m south (city-owned library/museum in 1987 form); identity_held, score<34, offset pattern + depth match
Anchor = footprint ring vertex-mean, never NRHP point. Frame u=26.0m at 68.5deg, v=24.2m, front +v long side (street side inferred).
Stage-5 fix: shrunk to 75x45 ft; two perpendicular cross gables, attached arched arcade, central oriel, quoined arch door, stone belt courses; unevidenced chimney removed. Modelled block 22.9x13.7 m centred on footprint bbox centre (CU,CV); openings/porch on modelled walls, not footprint bbox.
No procedural generator; explicit dimensions/features from evidence above."""
import sys
from pathlib import Path
REF="87002571"; NAME='Oddfellows Home'; GERS="3e5b211e-1f7b-43fc-ae8c-b3399d318790"
ANG=68.5; EAVE=6.8; TOTAL=9.6; W=22.86; D=13.72  # modelled dims (stage-5), footprint bbox 26.0x24.2 m
WALL=[0.55, 0.36, 0.29, 1]; ROOF=[0.4, 0.34, 0.29, 1]; ACCENT=[0.25,0.27,0.3,1]; TEXTURE="brick"
ANCHOR=(-109.71686127,32.83037758)
FOOTPRINTS=[{'gersId': '3e5b211e-1f7b-43fc-ae8c-b3399d318790', 'version': 2, 'outline': [[-109.7167607, 32.8304773], [-109.7169067, 32.8304771], [-109.7169066, 32.8304583], [-109.7169336, 32.8304583], [-109.7169334, 32.8303977], [-109.7169213, 32.8303977], [-109.7169212, 32.8303844], [-109.7169489, 32.8303843], [-109.7169487, 32.83032], [-109.7169348, 32.8303201], [-109.7169347, 32.8302903], [-109.7169054, 32.8302904], [-109.7169053, 32.8302723], [-109.7167625, 32.8302725], [-109.7167626, 32.8303023], [-109.716728, 32.8303024], [-109.7167283, 32.8304457], [-109.7167607, 32.8304456], [-109.7167607, 32.8304773]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000013000000b7634568df6d5bc002c985144d6a404021b2a3cce16d5bc0d949d8124d6a4040575238cce16d5bc08b9823754c6a4040d459773de26d5bc08b9823754c6a40403f9aa03ce26d5bc03916ca784a6a40409253e009e26d5bc03916ca784a6a4040c8f37409e26d5bc0e68d38094a6a4040ce99a37de26d5bc051ce61084a6a404039dacc7ce26d5bc07c9bfeec476a404051d77f42e26d5bc0115bd5ed476a404086771442e26d5bc0d057daf3466a4040dad42fc7e16d5bc06517b1f4466a40400f75c4c6e16d5bc029a3db5c466a4040f31fd26fdf6d5bc05322895e466a4040bd7f3d70df6d5bc094258458476a404029081edfde6d5bc029e55a59476a4040882760e0de6d5bc04a4d710b4c6a4040b7634568df6d5bc0b58d9a0a4c6a4040b7634568df6d5bc002c985144d6a4040",-109.71686127,32.83037758)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2; CU=0.68; CV=-2.54  # footprint bbox centre in uv frame
U0,U1,V0,V1=CU-W2,CU+W2,CV-D2,CV+D2  # modelled walls
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis='u',over=0.45)
    s.roof_gable(CU-8.6,CU-4.2,V0,V1,EAVE,9.25,axis='v',over=0.35)  # cross gable 1
    s.roof_gable(CU+4.2,CU+8.6,V0,V1,EAVE,9.25,axis='v',over=0.35)  # cross gable 2
    s.band(U0,U1,V0,V1,3.28,3.55,mat='trim',off=0.1)  # stone belt course
    s.band(U0,U1,V0,V1,6.35,6.62,mat='trim',off=0.1)  # stone belt course
    s.win(F,0.100,0.95,0.95,2.85)
    s.win(F,0.100,0.95,4.05,5.9)
    s.win(F,0.240,0.95,0.95,2.85)
    s.win(F,0.240,0.95,4.05,5.9)
    s.win(F,0.380,0.95,0.95,2.85)
    s.win(F,0.380,0.95,4.05,5.9)
    s.win(F,0.620,0.95,0.95,2.85)
    s.win(F,0.620,0.95,4.05,5.9)
    s.win(F,0.760,0.95,0.95,2.85)
    s.win(F,0.760,0.95,4.05,5.9)
    s.win(F,0.900,0.95,0.95,2.85)
    s.win(F,0.900,0.95,4.05,5.9)
    s.win(Lf,0.250,0.95,0.95,2.85)
    s.win(Lf,0.250,0.95,4.05,5.9)
    s.win(Lf,0.500,0.95,0.95,2.85)
    s.win(Lf,0.500,0.95,4.05,5.9)
    s.win(Lf,0.750,0.95,0.95,2.85)
    s.win(Lf,0.750,0.95,4.05,5.9)
    s.win(Rt,0.250,0.95,0.95,2.85)
    s.win(Rt,0.250,0.95,4.05,5.9)
    s.win(Rt,0.500,0.95,0.95,2.85)
    s.win(Rt,0.500,0.95,4.05,5.9)
    s.win(Rt,0.750,0.95,0.95,2.85)
    s.win(Rt,0.750,0.95,4.05,5.9)
    s.win(Bk,0.143,0.95,0.95,2.85)
    s.win(Bk,0.143,0.95,4.05,5.9)
    s.win(Bk,0.286,0.95,0.95,2.85)
    s.win(Bk,0.286,0.95,4.05,5.9)
    s.win(Bk,0.429,0.95,0.95,2.85)
    s.win(Bk,0.429,0.95,4.05,5.9)
    s.win(Bk,0.571,0.95,0.95,2.85)
    s.win(Bk,0.571,0.95,4.05,5.9)
    s.win(Bk,0.714,0.95,0.95,2.85)
    s.win(Bk,0.714,0.95,4.05,5.9)
    s.win(Bk,0.857,0.95,0.95,2.85)
    s.win(Bk,0.857,0.95,4.05,5.9)
    s.win(F,0.5,1.75,0.1,2.85,'arch')  # double door in quoined stone arch
    s.box(-5.72,7.08,V1,V1+1.9,0,0.2,mat='trim')  # arcade deck
    s.box(-5.72,7.08,V1-0.05,V1+1.95,3.18,3.48,mat='roof')  # arcade roof attached to front wall
    s.box(-5.98,-5.46,V1+1.42,V1+1.95,0.2,3.2,mat='wall')  # arcade pier
    s.box(-2.78,-2.26,V1+1.42,V1+1.95,0.2,3.2,mat='wall')  # arcade pier
    s.box(0.42,0.94,V1+1.42,V1+1.95,0.2,3.2,mat='wall')  # arcade pier
    s.box(3.62,4.14,V1+1.42,V1+1.95,0.2,3.2,mat='wall')  # arcade pier
    s.box(6.82,7.34,V1+1.42,V1+1.95,0.2,3.2,mat='wall')  # arcade pier
    s.win(((-5.72,V1+1.68),(7.08,V1+1.68)),0.125,2.15,0.5,3.12,'arch')  # arcade arch between piers
    s.win(((-5.72,V1+1.68),(7.08,V1+1.68)),0.375,2.15,0.5,3.12,'arch')  # arcade arch between piers
    s.win(((-5.72,V1+1.68),(7.08,V1+1.68)),0.625,2.15,0.5,3.12,'arch')  # arcade arch between piers
    s.win(((-5.72,V1+1.68),(7.08,V1+1.68)),0.875,2.15,0.5,3.12,'arch')  # arcade arch between piers
    s.box(CU-1.35,CU+1.35,V1,V1+0.95,3.85,6.15,mat='wall')  # central oriel
    s.roof_hip(CU-1.35,CU+1.35,V1,V1+0.95,6.15,6.8,0.85,over=0.18)
    s.win(((CU-1.35,V1+0.95),(CU+1.35,V1+0.95)),0.5,1.75,4.25,5.85)  # oriel casements
    s.steps(((-5.72,V1+1.9),(7.08,V1+1.9)),0.5,w=2.4,top=0.32,n=2)
    s.band(U0,U1,V0,V1,EAVE-0.28,EAVE,mat='trim',off=0.07)  # cornice/eaves band on modelled walls
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.8m/total 9.6m from form stories + photo proportion.",photo_credit="NRHP nomination Photos PDF / Historic Building Form")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
