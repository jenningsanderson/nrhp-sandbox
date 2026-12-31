#!/usr/bin/env python3
"""Kinjockity Ranch (96000759), 10047 E. AZ 92, Hereford.
Evidence: 1939-40 Kinjockity main house: Pueblo Revival stuccoed adobe, flat built-up roof irregular stepped parapet, second-storey mass, entry patio/portal ocotillo ribs + peeled logs stucco fascia, carved painted vertical-board door, casement windows, vigas, second covered patio, living-room wing (Section 7 + photo). Ranch complex 5 buildings, modelled main house only.
MATCH: nearest 205.6m2 at 23.9m score 16.1 assumptive as main house; complex partial. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 18m at 2.4deg, v depth 14m, front facade at +v (offset u 0.0m).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="96000759"; NAME="Kinjockity Ranch"; GERS="9d671436-6304-4a92-ae18-e3648b5a2784"
ANG=2.38; EAVE=4.4; TOTAL=6.2; W=18; D=14; OX=0.0
WALL=[0.87, 0.8, 0.68, 1]; ROOF=[0.74, 0.68, 0.58, 1]; ACCENT=[0.32, 0.22, 0.16, 1]; TEXTURE="stucco"
ANCHOR=(-110.22157192,31.38699001)
FOOTPRINTS=[
 {'gersId': '9d671436-6304-4a92-ae18-e3648b5a2784', 'version': 1, 'outline': [[-110.221627, 31.3869053], [-110.2215429, 31.3869083], [-110.2215482, 31.3870163], [-110.2214316, 31.3870205], [-110.2214349, 31.3870883], [-110.2216006, 31.3870823], [-110.2215973, 31.3870146], [-110.2216323, 31.3870133], [-110.2216301, 31.3869683], [-110.2215951, 31.3869696], [-110.221594, 31.3869473], [-110.221629, 31.386946], [-110.221627, 31.3869053]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d000000473a03232f8e5bc02926ca390c633f404e8a45c22d8e5bc00c0d1f6c0c633f40365f80d82d8e5bc0d8840f8013633f40431372ef2b8e5bc0ae6186c613633f405b6c49fd2b8e5bc00b2a053818633f40897148b42e8e5bc0475c5bd317633f40711871a62e8e5bc014138a6313633f402f0f3e392f8e5bc0f69dba4d13633f40cad303302f8e5bc0b616c15a10633f400cdd369d2e8e5bc0d48b907010633f4059bf99982e8e5bc087c66efa0e633f4017b6662b2f8e5bc069519fe40e633f40473a03232f8e5bc02926ca390c633f40",-110.22157192,31.38699001)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
# modelled-wall segments (front +v); OX shifts block within merged footprint where noted
F=((-W2+OX,D2),(W2+OX,D2)); Bk=((W2+OX,-D2),(-W2+OX,-D2)); Lf=((-W2+OX,-D2),(-W2+OX,D2)); Rt=((W2+OX,D2),(W2+OX,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing (walls are the modelled rectangle; openings below sit on these walls)
    s.walls(-W2+OX,W2+OX,-D2,D2,0,EAVE)
    s.roof_shed_v(-W2+OX,W2+OX,-D2,D2,EAVE+0.28,EAVE-0.02,over=0.12)
    s.win(F,0.16,1.0,1.05,2.75)
    s.win(F,0.34,1.0,1.05,2.75)
    s.win(F,0.72,1.0,1.05,2.75)
    s.win(F,0.88,1.0,1.05,2.75)
    s.win(F,0.52,1.15,0.22,2.45,'door')
    s.win(Lf,0.25,0.95,1.05,2.75); s.win(Rt,0.25,0.95,1.05,2.75)
    s.win(Lf,0.5,0.95,1.05,2.75); s.win(Rt,0.5,0.95,1.05,2.75)
    s.win(Lf,0.75,0.95,1.05,2.75); s.win(Rt,0.75,0.95,1.05,2.75)
    s.win(Bk,0.32,0.95,1.05,2.75); s.win(Bk,0.68,0.95,1.05,2.75)
    s.win(Bk,0.5,1.05,0.22,2.35,'door')
    # irregular stepped parapet over pale built-up roof
    s.band(-W2,W2,-D2,D2,EAVE-0.2,EAVE+0.55,mat='wall',off=0.15)
    for i,hh in enumerate((4.95,5.3,5.05,5.55,5.2,4.9)):
        u0=-W2+i*(W/6); s.box(u0,u0+W/6+0.02,D2-0.2,D2+0.2,EAVE,hh,mat='wall')
    s.box(-W2+0.4,W2-0.4,-D2+0.4,D2-0.4,EAVE-0.05,EAVE+0.15,mat='roof')
    s.walls(-6.5,1.5,-D2+1.5,D2-2.5,EAVE-0.1,TOTAL-0.4)  # second-storey mass
    UF=((-6.5,D2-2.5),(1.5,D2-2.5))
    for t in (0.2,0.5,0.8): s.win(UF,t,0.95,EAVE+0.25,TOTAL-0.75)  # casements on upper front wall
    s.band(-6.5,1.5,-D2+1.5,D2-2.5,TOTAL-0.6,TOTAL-0.1,mat='wall',off=0.13)
    s.box(-6.3,1.3,-D2+1.7,D2-2.7,TOTAL-0.45,TOTAL-0.22,mat='roof')
    # entry portal/patio: thick stucco slab, peeled-log fascia beam, ocotillo-rib screen
    s.box(-2.0,3.6,D2,D2+2.9,3.05,3.45,mat='wall')
    s.box(-2.0,3.6,D2+2.62,D2+2.95,2.78,3.12,mat='accent')  # peeled-log fascia
    for u in (-1.7,0.8,3.3): s.column(u,D2+2.65,0,2.85,0.16,mat='accent')
    for i in range(11): s.column(-1.45+i*0.46,D2+2.68,0.25,2.78,0.035,mat='accent')  # ocotillo ribs
    s.box(-2.0,3.6,D2,D2+2.9,0,0.22,mat='trim')  # patio floor
    # second covered patio, same language
    s.box(4.4,8.6,D2,D2+2.6,2.85,3.22,mat='wall')
    s.box(4.4,8.6,D2+2.34,D2+2.65,2.6,2.92,mat='accent')
    for u in (4.7,8.3): s.column(u,D2+2.38,0,2.68,0.15,mat='accent')
    for i in range(8): s.column(5.15+i*0.44,D2+2.4,0.25,2.6,0.035,mat='accent')
    s.box(4.4,8.6,D2,D2+2.6,0,0.22,mat='trim')
    for u in (-7.5,-4.5,5.5,8): s.box(u-0.16,u+0.16,D2,D2+0.7,EAVE-0.85,EAVE-0.52,mat='accent')  # vigas
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.4m/total 6.2m from nomination form + photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
