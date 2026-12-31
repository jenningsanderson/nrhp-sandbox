#!/usr/bin/env python3
"""Littleton Town Building (73000164), 1 Union St., Littleton.
Evidence: 1894-95 Victorian municipal/opera house, clapboard, rectangular 89 ft Union x 77 ft Cottage, 3 stories front / 5 rear on river bank, granite foundation S, brick basement, six-sided tower at NW corner with truncated top (tower top/roof altered by 1973), truncated hip roof. Photo viewed: octagonal clock tower center-front, arched upper windows, gabled entrance bays with canopy porches left, opera-house gable right, rows of sash windows, fire-station basement openings right.
MATCH: Confident: 9572e027 score 39.5, 0.5 m, 681.4 m2 vs 89x77 ft (~637 m2); rejected Kilburn Building candidate by name/distance. Adjacent 0796331a (601.6 m2, 30 m) is neighbouring block, not chosen.
Anchor = footprint ring vertex-mean (-71.76982635, 44.305926424999996), never NRHP point [-71.76999828099997, 44.30589288600004].
Frame: u at 15 deg from east. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="73000164"; NAME="Littleton Town Building"; GERS="9572e027-b656-4ff2-8b0a-8408e02b2791"
ANG=15; EAVE=10.6; TOTAL=16.5
WALL=[0.92, 0.9, 0.85, 1]; ROOF=[0.3, 0.29, 0.28, 1]; ACCENT=[0.42, 0.36, 0.3, 1]; TEXTURE="clapboard"
ANCHOR=(-71.76982635, 44.305926424999996)
FOOTPRINTS=[
 {'gersId': '9572e027-b656-4ff2-8b0a-8408e02b2791', 'version': 2, 'outline': [[-71.7696986, 44.3060628], [-71.770039, 44.3060044], [-71.769947, 44.3057878], [-71.7696208, 44.3058507], [-71.7696986, 44.3060628]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000bab1eabd42f151c0d742da102d2746404069a85148f151c04f37f5262b274640d029c8cf46f151c00542fc0d242746409194997741f151c0b7faa01d26274640bab1eabd42f151c0d742da102d274640",-71.76982635,44.305926424999996)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-14.0,13.7,-12.3,12.6,0,10.6)  # front +v (NW, Union St)
    s.roof_hip(-14.0,13.7,-12.3,12.6,10.6,13.8,7.0,over=0.45)  # truncated hip
    s.cyl(-1.5,12.2,3.1,0,15.2,seg=8)  # six/eight-sided NW tower, truncated top
    s.cyl(-1.5,12.2,3.35,15.2,15.65,mat='trim',seg=8)
    s.cyl(-1.5,12.2,3.2,15.65,15.82,mat='roof',seg=8)  # stage5: flat truncated cap, cone removed
    s.walls(7.0,13.7,10.2,12.6,0,10.6)  # opera-house front gable bay
    s.roof_gable(7.0,13.7,6.0,12.6,10.6,13.0,axis='v',over=0.3)
    s.chimney(-9.0,-4.0,11.5,14.2,w=0.85); s.chimney(9.0,-6.0,11.5,14.2,w=0.85)

    F=((-14.0,12.6),(13.7,12.6)); Bk=((13.7,-12.3),(-14.0,-12.3)); Lf=((-14.0,-12.3),(-14.0,12.6)); Rt=((13.7,12.6),(13.7,-12.3))
    for u in (-12.0,-9.5,-6.5,3.5,6.0,9.0,12.0):
        s.win(F,(u+14.0)/27.7,1.2,1.0,3.6); s.win(F,(u+14.0)/27.7,1.2,4.6,7.4); s.win(F,(u+14.0)/27.7,1.15,8.0,10.2,'arch')
    for u in (-11.0,-5.5): s.win(F,(u+14.0)/27.7,1.6,0.25,3.2,'door')
    for seg in (Bk,Lf,Rt):
        for t in (0.16,0.38,0.6,0.82):
            s.win(seg,t,1.15,1.0,3.6); s.win(seg,t,1.15,4.6,7.4); s.win(seg,t,1.1,8.0,10.2,'arch')
    import math as _m
    for a in (-0.65,0,0.65):
        seg=((-1.5+3.1*_m.sin(a-0.32),12.2+3.1*_m.cos(a-0.32)),(-1.5+3.1*_m.sin(a+0.32),12.2+3.1*_m.cos(a+0.32)))
        s.win(seg,0.5,1.05,4.6,7.6); s.win(seg,0.5,1.05,8.2,10.8,'arch')
        s.win(seg,0.5,1.25,12.4,14.3,'disc')  # stage5: clock discs on all tower faces
    for a in (2.2,3.14,-2.2):  # rear/side clocks too
        seg=((-1.5+3.1*_m.sin(a-0.32),12.2+3.1*_m.cos(a-0.32)),(-1.5+3.1*_m.sin(a+0.32),12.2+3.1*_m.cos(a+0.32)))
        s.win(seg,0.5,1.25,12.4,14.3,'disc')

    s.band(-14.0,13.7,-12.3,12.6,0,1.1,mat='accent',off=0.09)  # granite/brick basement
    s.band(-14.0,13.7,-12.3,12.6,10.15,10.6,mat='trim',off=0.14)
    s.brackets(((-14.0,12.95),(13.7,12.95)),10.15,n=16)
    for u in (-11.0,-5.5):  # entrance canopy porches
        s.box(u-1.7,u+1.7,12.6,14.1,3.35,3.6,mat='roof')
        s.column(u-1.45,13.9,0,3.35,0.11); s.column(u+1.45,13.9,0,3.35,0.11)
        s.steps(((-14.0,12.6),(13.7,12.6)),(u+14.0)/27.7,w=2.4,top=0.4,n=3)
    s.dormer(-9.5,9.0,'N',10.8,w=1.6,h=1.8,depth=1.7); s.dormer(4.5,9.0,'N',10.8,w=1.6,h=1.8,depth=1.7)
    for i in range(8):  # stage5: railing all round truncated tower top
        a0=_m.radians(i*45+22.5); a1=_m.radians((i+1)*45+22.5)
        s.rail(((-1.5+3.05*_m.sin(a0),12.2+3.05*_m.cos(a0)),(-1.5+3.05*_m.sin(a1),12.2+3.05*_m.cos(a1))),15.82,16.45,n=4)
    s.win(((7.0,12.6),(13.7,12.6)),0.5,1.3,11.0,12.5,'arch')  # opera gable window
    for t in (0.2,0.4,0.6,0.8): s.win(Bk,t,1.0,0.25,0.95)  # rear basement (river-bank drop)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 10.6m/total 16.5m from nomination form/photo proportion; no Overture height used.",photo_credit="NRHP nomination (see README evidence)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
