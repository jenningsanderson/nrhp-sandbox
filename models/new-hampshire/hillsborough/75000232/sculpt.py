#!/usr/bin/env python3
"""Ash Street School (75000232), Bounded by Ash, Bridge, Maple, and Pearl Sts., Manchester.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF. 1874 French Style ornamented pilastered brick, 2 stories + basement + roof story, slated mansard, Greek cross arms 88x32ft, towers 18ft square NE+SW angles, granite underpinnings/sills/entrance stairs/belt courses, tall narrow arched-top 1st + rounded 2nd windows, wide attic dormers tall narrow windows small pediments; SW main tower 112ft to base of 8ft weathervane support, high mansard ornamented top, 4 round black clock faces on roof, paired round-top louvred bell openings, round windows below; NE tower 70ft shallow pyramidal roof central wooden ornament; 4 entrances broad porticoes bracketed hoods. Photo SW tower corner viewed.
MATCH: assumptive identity_held reassigned: rejected top Ash Street Inn score42.7 dist76.9 188.9m2 (name-sim only, house size); chosen 36fbe419 score35.8 dist4.2 553m2 cross/tower plan size matches 88x32ft Greek cross + 18ft towers, current name Silvertech. Chosen GERS 36fbe419-6029-4f6c-b7ba-209fbe2115cb v2 score 35.8 dist 4.2m area 553.0m2. Anchor = footprint ring vertex-mean, never NRHP point [-71.45419955199998, 42.996267267000064].
Frame: u at -7deg, explicit individual dimensions, no procedural generator."""
import math, sys
from pathlib import Path
REF="75000232"; NAME="Ash Street School"; GERS="36fbe419-6029-4f6c-b7ba-209fbe2115cb"
ANG=-7; EAVE=10.5; TOTAL=34.1
WALL=[0.56, 0.27, 0.21, 1]; ROOF=[0.3, 0.32, 0.36, 1]; ACCENT=[0.09, 0.12, 0.16, 1]; TEXTURE="brick"
ANCHOR=(-71.454320728,42.996118678)
FOOTPRINTS=[{'gersId': '36fbe419-6029-4f6c-b7ba-209fbe2115cb', 'version': 2, 'outline': [[-71.4542681, 42.9962238], [-71.454273, 42.9962511], [-71.4544143, 42.9962376], [-71.4544032, 42.9961756], [-71.4544244, 42.9961574], [-71.4545022, 42.99615], [-71.4544844, 42.9960498], [-71.4544465, 42.9960534], [-71.4544381, 42.9960065], [-71.4543653, 42.9960134], [-71.4543616, 42.9959922], [-71.45423, 42.9960047], [-71.4542401, 42.9960614], [-71.4542208, 42.9960783], [-71.4541409, 42.996086], [-71.4541586, 42.9961844], [-71.4541964, 42.9961807], [-71.4542052, 42.9962299], [-71.4542681, 42.9962238]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000130000006d4782ba12dd51c0993ff042847f45402c9d0fcf12dd51c0518df227857f45406c55b71f15dd51c0d485b3b6847f4540a8cc28f114dd51c05e899bae827f45404820144a15dd51c08e55ef15827f4540713d659016dd51c088f4dbd7817f4540b3a2bc4516dd51c0fb17528f7e7f454007d2c5a615dd51c0e90885ad7e7f45409c638a8315dd51c03d0d18247d7f4540fcfb315214dd51c05bb0f95d7d7f4540ba23ad4214dd51c01a0923ac7c7f45402cb7b41a12dd51c0c694fe147d7f45400982114512dd51c06ce7a0f07e7f45406e4a1ef411dd51c0ad60657e7f7f4540aa51fea410dd51c07100fdbe7f7f45409e8c3bef10dd51c087646df8827f454080fdc68d11dd51c004b463d9827f454015ebafb211dd51c010e61b76847f45406d4782ba12dd51c0993ff042847f4540",-71.454320728,42.996118678)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def _mansard(u0,u1,v0,v1,eave,top,inset):  # steep slate mansard frustum + flat cap (stage5)
     a=[(u0,v0),(u1,v0),(u1,v1),(u0,v1)]; b=[(u0+inset,v0+inset),(u1-inset,v0+inset),(u1-inset,v1-inset),(u0+inset,v1-inset)]
     for k in range(4): s.B.roof_quad('roof',(s.T(*a[k]),eave),(s.T(*a[(k+1)%4]),eave),(s.T(*b[(k+1)%4]),top),(s.T(*b[k]),top))
     s.box(u0+inset,u1-inset,v0+inset,v1-inset,top-0.08,top,mat='roof')
    s.walls(-5,5,-14,15,0,10.5); _mansard(-5.25,5.25,-14.25,15.25,10.5,14.6,2.3)
    s.walls(-15,15,-5,5,0,10.5); _mansard(-15.25,15.25,-5.25,5.25,10.5,14.6,2.3)
    s.walls(-10.5,-5,-10.5,-5,0,20.0); _mansard(-10.75,-4.75,-10.75,-4.75,20.0,27.5,1.9)  # high ornamented SW tower mansard
    s.walls(5,10.5,5,10.5,0,16.0); s.pyramid(7.75,7.75,3.0,3.0,16.0,19.4)  # NE shallow pyramid (70ft with ornament)
    NF=((5,15),(-5,15)); SF=((5,-14),(-5,-14)); EF=((15,5),(15,-5)); WF=((-15,-5),(-15,5))
    for F in (NF,SF,EF,WF):
     for t in (0.22,0.5,0.78): s.win(F,t,1.05,2.2,5.6,'arch'); s.win(F,t,1.05,6.4,9.8,'arch')
    NS_E=((5,15),(5,5)); NS_W=((-5,5),(-5,15)); SS_E=((5,-5),(5,-14)); SS_W=((-5,-14),(-5,-5))
    EW_N=((5,5),(15,5)); EW_S=((15,-5),(5,-5)); WW_N=((-15,5),(-5,5)); WW_S=((-5,-5),(-15,-5))
    for F in (NS_E,NS_W,SS_E,SS_W,EW_N,EW_S,WW_N,WW_S):
     for t in (0.3,0.7): s.win(F,t,1.0,2.2,5.6,'arch'); s.win(F,t,1.0,6.4,9.8,'arch')
    TF_S=((-5,-10.5),(-10.5,-10.5)); TF_W=((-10.5,-10.5),(-10.5,-5)); TF_E=((-5,-5),(-5,-10.5)); TF_N=((-10.5,-5),(-5,-5))
    for F in (TF_S,TF_W,TF_E,TF_N):
     for t in (0.32,0.68): s.win(F,t,0.95,15.8,19.4,'arch')
     s.win(F,0.5,1.15,12.6,13.9,'disc')  # round window below bell openings; clocks moved onto mansard (stage5)
     for t in (0.3,0.7): s.win(F,t,0.95,6.4,9.8,'arch')
    s.win(TF_S,0.5,1.6,0.4,4.2,'door'); s.win(TF_W,0.5,1.6,0.4,4.2,'door')
    UF_N=((10.5,10.5),(5,10.5)); UF_E=((10.5,5),(10.5,10.5)); UF_S=((10.5,5),(5,5)); UF_W=((5,10.5),(5,5))
    for F in (UF_N,UF_E):
     for t in (0.32,0.68): s.win(F,t,0.95,12.4,15.4,'arch')
     s.win(F,0.5,1.1,10.8,12.0,'disc')
    s.band(-5,5,-14,15,0,1.6,mat='trim',off=0.1); s.band(-15,15,-5,5,0,1.6,mat='trim',off=0.1)
    s.band(-5,5,-14,15,9.95,10.5,mat='trim',off=0.1); s.band(-15,15,-5,5,9.95,10.5,mat='trim',off=0.1)
    s.band(-10.5,-5,-10.5,-5,19.4,20.0,mat='trim',off=0.12); s.band(5,10.5,5,10.5,15.4,16.0,mat='trim',off=0.12)
    for u in (-3,0,3): s.dormer(u,14.7,'N',10.6,w=1.7,h=2.3,depth=1.7); s.dormer(u,-13.7,'S',10.6,w=1.7,h=2.3,depth=1.7)  # wide pedimented attic dormers in mansard
    for v in (-3,0,3): s.dormer(14.7,v,'E',10.6,w=1.7,h=2.3,depth=1.7); s.dormer(-14.7,v,'W',10.6,w=1.7,h=2.3,depth=1.7)
    for F in (((-5,-9.5),(-10.5,-9.5)),((-10.5,-10.5),(-10.5,-5)),((-10.5,-6.0),(-5,-6.0)),((-6.0,-5),(-6.0,-10.5))):
     s.win(F,0.5,1.9,23.7,25.6,'disc')  # four black clock faces on SW mansard roof
    for z in (16.6,17.6,18.6):
     s.box(-10.2,-5.3,-10.62,-10.5,z,z+0.14,mat='trim'); s.box(-10.62,-10.5,-10.2,-5.3,z,z+0.14,mat='trim')  # louvred bell-opening slats S+W
    s.box(-8.15,-7.35,-8.15,-7.35,27.5,29.0,mat='trim'); s.cone(-7.75,-7.75,0.75,29.0,31.0,mat='roof',seg=8); s.box(-7.83,-7.67,-7.83,-7.67,31.0,34.1,mat='accent')  # to 112ft weathervane base
    s.box(7.4,8.1,7.4,8.1,19.4,20.5,mat='trim'); s.cone(7.75,7.75,0.5,20.5,21.3,mat='roof',seg=8)  # NE wooden ornament to 70ft
    s.steps(TF_S,0.5,w=2.6,top=0.7,n=4); s.steps(TF_W,0.5,w=2.6,top=0.7,n=4)
    s.chimney(0,10,13.6,15.8,1.0); s.chimney(10,0,13.6,15.8,1.0)
    for F,hood,cols in ((NF,(-2.2,2.2,15.0,16.7),((-1.9,16.4),(1.9,16.4))),(SF,(-2.2,2.2,-15.7,-14.0),((-1.9,-15.4),(1.9,-15.4))),(EF,(15.0,16.7,-2.2,2.2),((16.4,-1.9),(16.4,1.9))),(WF,(-16.7,-15.0,-2.2,2.2),((-16.4,-1.9),(-16.4,1.9)))):
     s.win(F,0.5,1.8,0.4,4.2,'door'); s.box(hood[0],hood[1],hood[2],hood[3],4.35,4.65,mat='roof')  # broad entrance portico, bracketed hood
     s.brackets(F,4.35,n=6)
     for (cu,cv) in cols: s.column(cu,cv,0.4,4.35,0.14)
     s.steps(F,0.5,w=3.0,top=0.7,n=4)  # four entrances (stage5)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 10.5m/total 34.1m from nomination form/story count + photo proportion (documented tower heights where stated); no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
