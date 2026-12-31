#!/usr/bin/env python3
"""Canaan Baptist Church (90000903), Jct. of Laurel and 10th Sts., Texarkana.
Evidence: 1929 single-story brick Colonial/Gothic Revival church, rectangular plan, hipped asphalt roof with intersecting wall gables, west front symmetrical with lower gable porch on square brick columns, arched opening, double doors with Gothic arched transom, arched louvered vent in gable, four upper + two lower 1/1 windows around porch, north/south central projecting gabled bays with three arched openings, rear shed behind parapet with six windows, concrete stair. Section 7 read; photo viewed.
MATCH: score 90.0 point-in-footprint dist 0.0m area 510.6m2, margin 58.0; identity high.
Frame: u width 19.9m at 90deg, v depth 28.2m, front facade at +v (U0..U1 x V0..V1 extents from footprint outline in metres, offset from vertex-mean anchor).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="90000903"; NAME="Canaan Baptist Church"; GERS="48219aa5-3a96-485b-ad65-577f0f96273c"
ANG=90; EAVE=6.6; TOTAL=9.2; W=19.9; D=28.2
U0=-10.0; U1=9.9; V0=-13.9; V1=14.3
WALL=[0.52, 0.31, 0.25, 1]; ROOF=[0.38, 0.36, 0.35, 1]; ACCENT=[0.92, 0.9, 0.86, 1]; TEXTURE="brick"
ANCHOR=(-94.04174713,33.43306218)
FOOTPRINTS=[
 {'gersId': '48219aa5-3a96-485b-ad65-577f0f96273c', 'version': 5, 'outline': [[-94.0418328, 33.4329883], [-94.0418327, 33.4329728], [-94.0416613, 33.4329722], [-94.0416612, 33.4329908], [-94.0415985, 33.4329906], [-94.0415977, 33.433136], [-94.0416567, 33.4331364], [-94.0416568, 33.4331509], [-94.0418339, 33.4331517], [-94.041834, 33.4331338], [-94.0418996, 33.4331341], [-94.0419004, 33.4329886], [-94.0418328, 33.4329883]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d0000009bf97a63ad8257c07b061e296cb74040d1990f63ad8257c05e0718a76bb7404091402894aa8257c0e1890fa26bb74040c6e0bc93aa8257c004bc163e6cb740400344c18ca98257c0da3c693c6cb74040af456689a98257c0315c1d0071b74040320add80aa8257c0855a780371b74040fc694881aa8257c0d2dd1a7d71b740404e171868ad8257c079dad08371b7404018778368ad8257c067e5a8ed70b74040caeda87bae8257c025242df070b740401eec037fae8257c03a45a22b6cb740409bf97a63ad8257c07b061e296cb74040",-94.04174713,33.43306218)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); B=((U1,V0),(U0,V0)); L=((U0,V0),(U0,V1)); R=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)

    s.walls(U0,U1,V0,11.5,0,6.6)
    s.roof_hip(U0,U1,V0,11.5,6.6,9.2,7.0,over=0.5)
    s.roof_gable(-6,6,2,12.2,6.6,9.0,axis='v',over=0.35)  # front wall gable
    s.box(-2.6,2.6,11.5,14.0,0,1.0,mat='trim')  # porch/stair platform
# STAGE2
    s.win(F,0.5,2.2,1.0,4.6,'arch')
    for t in (0.14,0.32,0.68,0.86): s.win(F,t,1.2,4.4,6.1)
    for t in (0.2,0.8): s.win(F,t,1.2,1.6,3.8)
    s.win(F,0.5,0.9,7.2,8.3,'arch')  # gable louvered vent
    for seg in (L,R):
        for t in (0.38,0.5,0.62): s.win(seg,t,1.5,2.2,5.8,'arch')
        for t in (0.14,0.26): s.win(seg,t,1.1,1.6,3.8); s.win(seg,t,1.1,4.5,6.1)
        s.win(seg,0.86,1.2,0.4,3.2,'door'); s.win(seg,0.78,1.1,2.0,4.6)
    for t in (0.2,0.32,0.46,0.58,0.72,0.84): s.win(B,t,1.1,1.8,4.4)
# STAGE3
    s.roof_gable(-2.8,2.8,11.2,14.2,4.9,6.1,axis='v',over=0.25)  # porch gable
    for u in (-2.4,2.4): s.box(u-0.35,u+0.35,13.3,14.0,1.0,4.9,mat='wall')
    s.band(U0,U1,V0,11.5,6.3,6.6,mat='trim',off=0.1)
    s.box(U0,U1,V0-0.2,V0+2.2,4.8,5.6,mat='wall')  # rear parapet shed
    s.steps(F,0.5,w=3.6,top=1.0,n=6)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.6m/total 9.2m from nomination form, storey count and photo proportion; Overture height 4.99m.",photo_credit="NRHP nomination Text PDF photo sheets / Section 7")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
