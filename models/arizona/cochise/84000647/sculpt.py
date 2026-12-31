#!/usr/bin/env python3
"""El Paso and Southwestern Railroad YMCA (84000647), 1000 Pan American Ave., Douglas.
Evidence read/viewed: Mission Revival railroad YMCA: 1905 symmetrically massed 3-bay east elevation, ashlar-capped curvilinear parapets on projecting gable ends and central dormer, recessed centre bay with stair to porch and 2nd-floor balcony, tripartite round-headed windows, oculus ventilators, bracketed window hoods; 1918 south addition 4 bays with pier buttresses and curvilinear parapet; corbelled/brick chimneys documented. Photos 1-3 viewed.
MATCH: Score 90 point-in-footprint, area 1305.7m2, 67.3x19.4m long block. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 67.3m at -106.5deg, v depth 19.4m, modelled block offset (-6.7,-1.9) within footprint; openings sit on modelled walls.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="84000647"; NAME='El Paso and Southwestern Railroad YMCA'; GERS="c2270a5d-76bc-417e-a9cc-7920df71b731"
ANG=-106.5; EAVE=7.2; TOTAL=9.6; W=67.3; D=19.4; OX=-6.7; OY=-1.9
WALL=[0.84, 0.72, 0.6, 1]; ROOF=[0.55, 0.34, 0.26, 1]; ACCENT=[0.5, 0.34, 0.28, 1]; TEXTURE="stucco"
ANCHOR=(-109.55739644,31.34434380)
FOOTPRINTS=[
 {'gersId': 'c2270a5d-76bc-417e-a9cc-7920df71b731', 'version': 2, 'outline': [[-109.5573986, 31.3440908], [-109.5571972, 31.3446739], [-109.5573932, 31.3447233], [-109.5575946, 31.3441402], [-109.5573986, 31.3440908]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000084752d6bac635bc0bfdaac5516583f400fdb711ea9635bc0e748788c3c583f40d2408754ac635bc050ab43c93f583f4047db42a1af635bc0283d789219583f4084752d6bac635bc0bfdaac5516583f40",-109.55739644,31.34434380)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2+OX,D2+OY),(W2+OX,D2+OY)); Bk=((W2+OX,-D2+OY),(-W2+OX,-D2+OY))
Lf=((-W2+OX,-D2+OY),(-W2+OX,D2+OY)); Rt=((W2+OX,D2+OY),(W2+OX,-D2+OY))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    # stage 5: 1905 core 53x150ft (16.2x45.7m) + 1918 one-storey south addition (rest of length)
    s.walls(OX-11.8,OX+33.9,-D2+OY,D2+OY,0,EAVE)
    s.roof_gable(OX-11.8,OX+33.9,-D2+OY,D2+OY,EAVE,TOTAL,axis='u',over=0.4)
    s.walls(-W2+OX,OX-11.8,-D2+OY+1.5,D2+OY-0.5,0,3.9)  # 1918 addition, lower
    s.box(-W2+OX+0.5,OX-12.3,-D2+OY+2.0,D2+OY-1.0,3.9,4.15,mat='roof')
    for bu in (-W2+OX+2,-W2+OX+9,OX-14):  # addition buttresses on front wall
        s.box(bu-0.45,bu+0.45,D2+OY-0.5,D2+OY+0.35,0,3.9,mat='wall')
    # projecting front gable bays: both ends + centre of 1905 core (three-bay composition)
    for cu in (OX-6.3,OX+11.05,OX+28.4):
        s.walls(cu-5.4,cu+5.4,D2+OY-1.2,D2+OY+1.9,0,EAVE+0.7)
        s.roof_gable(cu-5.4,cu+5.4,D2+OY-1.2,D2+OY+1.9,EAVE+0.7,TOTAL+0.7,axis='v',over=0.35)
    # Stage 2: openings/features on modelled walls
    for cu in (OX-6.3,OX+28.4):
        seg=((cu-5.4,D2+OY+1.9),(cu+5.4,D2+OY+1.9))
        for t in (0.25,0.5,0.75):  # tripartite round-headed group + bracketed hoods
            s.win(seg,t,1.15,0.9,3.35,'arch')
            s.box(cu-5.4+10.8*t-0.75,cu-5.4+10.8*t+0.75,D2+OY+1.9,D2+OY+2.35,3.45,3.62,mat='trim')
        for t in (0.32,0.68): s.win(seg,t,1.05,4.5,6.7)
        s.win(seg,0.5,0.7,7.35,8.15,'disc')  # oculus ventilator
    CF=((OX+5.65,D2+OY+1.9),(OX+16.45,D2+OY+1.9))
    s.win(CF,0.5,1.6,0.9,3.3,'door')
    for t in (0.18,0.82): s.win(CF,t,1.0,1.1,3.3); s.win(CF,t,1.0,4.6,6.7)
    BK=((OX+33.9,-D2+OY),(OX-11.8,-D2+OY))
    for t in (0.1,0.26,0.42,0.58,0.74,0.9):
        s.win(BK,t,1.05,1.0,3.2,'arch'); s.win(BK,t,1.05,4.5,6.7)
    AF=((-W2+OX,D2+OY-0.5),(OX-11.8,D2+OY-0.5))
    for t in (0.2,0.5,0.8): s.win(AF,t,1.05,1.0,3.1,'arch')
    # Stage 3: materials/refinement (porches attached, documented features only)
    # curvilinear-parapet suggestion: stepped caps on front bays + centre balcony + chimneys
    for cu in (OX-6.3,OX+11.05,OX+28.4):  # curvilinear parapet approximated in 5 curved steps
        for i,hh in enumerate((0.55,1.05,1.45,1.05,0.55)):
            s.box(cu-5.4+i*2.16,cu-3.24+i*2.16,D2+OY+1.6,D2+OY+1.95,EAVE+0.55,EAVE+0.55+hh,mat='trim')
    s.box(OX+7.85,OX+14.25,D2+OY+1.9,D2+OY+3.4,3.75,3.95,mat='trim')  # centre balcony
    s.rail(((OX+7.85,D2+OY+3.3),(OX+14.25,D2+OY+3.3)),3.95,4.8,n=11)
    for u in (OX+8.3,OX+10.2,OX+12.1,OX+13.8): s.column(u,D2+OY+3.25,0.55,3.75,0.07,mat='accent')
    s.box(OX+8.85,OX+13.25,D2+OY+1.9,D2+OY+3.7,0,0.55,mat='trim')
    s.chimney(OX-2,OY,8.2,10.7,0.9); s.chimney(OX+24,OY,8.2,10.7,0.9)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.2m/total 9.6m from nomination form + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
