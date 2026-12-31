#!/usr/bin/env python3
"""Southern Pacific Railroad Depot (87002578), 808 Central, Safford.
Evidence: 1919 Spanish Colonial Revival depot, wood frame stucco 100x25ft, hip roof asbestos tile boxed cornice, double-hung windows, double doors with transom, portico five pillars two engaged under hipped roof, signage; form+photo viewed (Text not digitized).
MATCH: chosen GERS 954119af-832e-4d62-8948-afd7c5784cea score 39.1 dist 13.6m area 396.3m2 name 'Safford Railroad Station'. footprint 52m long includes platform/portico extent; main block modelled within
Anchor = footprint ring vertex-mean, never NRHP point. Frame u=52.0m at -0.3deg, v=9.1m, front +v long side (street side inferred).
Stage-5 fix: modelled at documented 100x25 ft (was 52 m); attached central portico, five pillars (three free, two engaged) under hipped roof, sign band, double doors; unevidenced chimney removed. Modelled block 30.5x7.6 m centred on footprint bbox centre (CU,CV); openings/porch on modelled walls, not footprint bbox.
No procedural generator; explicit dimensions/features from evidence above."""
import sys
from pathlib import Path
REF="87002578"; NAME='Southern Pacific Railroad Depot'; GERS="954119af-832e-4d62-8948-afd7c5784cea"
ANG=-0.3; EAVE=3.8; TOTAL=5.8; W=30.48; D=7.62  # modelled dims (stage-5), footprint bbox 52.0x9.1 m
WALL=[0.8, 0.72, 0.6, 1]; ROOF=[0.55, 0.36, 0.28, 1]; ACCENT=[0.25,0.27,0.3,1]; TEXTURE="stucco"
ANCHOR=(-109.71165187,32.83107446)
FOOTPRINTS=[{'gersId': '954119af-832e-4d62-8948-afd7c5784cea', 'version': 2, 'outline': [[-109.7116951, 32.8311039], [-109.7120124, 32.8311044], [-109.7120125, 32.8310417], [-109.7116946, 32.8310412], [-109.7116946, 32.8310302], [-109.7115113, 32.8310299], [-109.7115112, 32.8310409], [-109.7114563, 32.8310408], [-109.7114561, 32.8311036], [-109.71152, 32.8311037], [-109.71152, 32.8311118], [-109.7116951, 32.831112], [-109.7116951, 32.8311039]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d0000004dce9a698c6d5bc0fe09d39c616a40402d16759c916d5bc0e6c704a1616a4040f775e09c916d5bc05e8e0d935f6a404059ef81678c6d5bc076d0db8e5f6a404059ef81678c6d5bc0827e95325f6a4040010fb166896d5bc0c33f11305f6a404037af4566896d5bc0b791578c5f6a40401f420180886d5bc022d2808b5f6a40408b822a7f886d5bc03fcb4e9a616a4040cb9c2e8b896d5bc0d48a259b616a4040cb9c2e8b896d5bc0ec2818df616a40404dce9a698c6d5bc015a8c5e0616a40404dce9a698c6d5bc0fe09d39c616a4040",-109.71165187,32.83107446)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2; CU=-7.71; CV=-0.36  # footprint bbox centre in uv frame
U0,U1,V0,V1=CU-W2,CU+W2,CV-D2,CV+D2  # modelled walls
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_hip(U0,U1,V0,V1,EAVE,TOTAL,3.46,over=0.45)
    s.win(F,0.080,1.0,0.9,2.7)
    s.win(F,0.200,1.0,0.9,2.7)
    s.win(F,0.320,1.0,0.9,2.7)
    s.win(F,0.680,1.0,0.9,2.7)
    s.win(F,0.800,1.0,0.9,2.7)
    s.win(F,0.920,1.0,0.9,2.7)
    s.win(Lf,0.333,0.95,0.9,2.7)
    s.win(Lf,0.667,0.95,0.9,2.7)
    s.win(Rt,0.333,0.95,0.9,2.7)
    s.win(Rt,0.667,0.95,0.9,2.7)
    s.win(Bk,0.143,0.95,0.9,2.7)
    s.win(Bk,0.286,0.95,0.9,2.7)
    s.win(Bk,0.429,0.95,0.9,2.7)
    s.win(Bk,0.571,0.95,0.9,2.7)
    s.win(Bk,0.714,0.95,0.9,2.7)
    s.win(Bk,0.857,0.95,0.9,2.7)
    s.win(F,0.500,1.8,0.1,2.3,'door')
    s.box(-11.31,-4.11,V1,V1+2.3,0,0.22,mat='trim')  # portico platform
    s.roof_hip(-11.31,-4.11,V1-0.05,V1+2.3,3.18,3.95,1.7,over=0.25)  # hipped portico roof attached to front wall
    s.column(-10.96,V1+2.0,0.22,3.2,0.17)  # free portico pillar
    s.column(-7.71,V1+2.0,0.22,3.2,0.17)  # free portico pillar
    s.column(-4.46,V1+2.0,0.22,3.2,0.17)  # free portico pillar
    s.column(-10.96,V1+0.18,0.22,3.2,0.17)  # engaged portico pillar at wall
    s.column(-4.46,V1+0.18,0.22,3.2,0.17)  # engaged portico pillar at wall
    s.steps(((-11.31,V1+2.3),(-4.11,V1+2.3)),0.5,w=3.2,top=0.34,n=2)
    s.box(CU-2.4,CU+2.4,V1,V1+0.14,3.05,3.62,mat='accent')  # documented signage band, lettering not modelled
    s.band(U0,U1,V0,V1,EAVE-0.28,EAVE,mat='trim',off=0.07)  # cornice/eaves band on modelled walls
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.8m/total 5.6m from form stories + photo proportion.",photo_credit="NRHP nomination Photos PDF / Historic Building Form")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
