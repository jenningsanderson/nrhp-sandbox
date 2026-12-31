#!/usr/bin/env python3
"""Lane, Edward H., House (80000286), 16 Cottage St., Littleton.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (see README).
Connected complex: Greek Revival/Cape ell east, larger late-19c Queen Anne 2.5-story hipped-roof addition facing Cottage St, porch S+W elevations pedimented entries fishscale tympanums turned balustrade, 2 bay windows flanking projecting central tower above porch (enclosed porch small-pane, bracketed hipped tower windows 3 sides), double front doors, Queen Anne sash, bracketed cornice/frieze, dormer S pitch, 2 chimneys. Photo (W+S facades): tower SW, wraparound porch, bay windows, cape ell right.
MATCH: Chosen nearest 48278692 14.1m 82.6m2 12x6.8m = Queen Anne main block scale. REJECTED named 'Lane House' apartments d66cea52/44375561 (43 Cottage St senior housing, 1390/458m2, W across street) and a6630293 merged northern complex. Ell/wing/barn east are separate/absent footprints - complex truncated, identity_held.
Frame: u at 32deg from east; explicit dimensions in build(); no generator.
Anchor = footprint ring vertex-mean, never NRHP point."""
import math, sys
from pathlib import Path
REF="80000286"; NAME='Lane, Edward H., House'; GERS="48278692-07d3-4d37-b8f0-59b420450ead"
ANG=32; EAVE=7.2; TOTAL=12.3
WALL=[0.93, 0.9, 0.83, 1]; ROOF=[0.28, 0.26, 0.25, 1]; ACCENT=[0.18, 0.18, 0.18, 1]; TEXTURE="clapboard"
ANCHOR=(-71.7666888,44.3051790)
FOOTPRINTS=[
 {'gersId': '48278692-07d3-4d37-b8f0-59b420450ead', 'version': 2, 'outline': [[-71.7667756, 44.3051762], [-71.76673, 44.3051242], [-71.766602, 44.3051818], [-71.7666476, 44.3052338], [-71.7667756, 44.3051762]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000bb57f7d912f151c03f428303102746402cb7b41a12f151c0ed1b4e4f0e27464016c3d50110f151c0ce2a7d3210274640a46318c110f151c02151b2e611274640bb57f7d912f151c03f42830310274640",-71.7666888,44.3051790)
T,_th=uv_transform(ANG)
F=((-6.0,-3.4),(6.0,-3.4)); Bk=((6.0,3.4),(-6.0,3.4)); Lf=((-6.0,3.4),(-6.0,-3.4)); Rt=((6.0,-3.4),(6.0,3.4))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-6.0,6.0,-3.4,3.4,0.0,7.2)
    s.roof_hip(-6.0,6.0,-3.4,3.4,7.2,10.2,3.4,over=0.45)
    s.cyl(-4.6,-3.6,1.65,3.4,9.0,seg=12)  # stage5: conical turret, not square tower
    s.cone(-4.6,-3.6,1.95,9.0,12.3,seg=12)
    s.cyl(-4.6,-3.6,1.8,8.75,9.05,mat='trim',seg=12)
    # Stage 5: bay windows flanking turret above porch, regular sash
    for cu in (-1.3,2.3):
        s.prism([(cu-1.15,-3.4),(cu+1.15,-3.4),(cu+0.8,-4.45),(cu-0.8,-4.45)],3.55,6.75,mat='wall')
        s.pyramid(cu,-3.9,1.3,0.75,6.75,7.7,mat='roof')
        s.win(((cu-0.8,-4.45),(cu+0.8,-4.45)),0.5,1.05,4.1,6.35)
        s.win(((cu-1.15,-3.4),(cu-0.8,-4.45)),0.5,0.55,4.1,6.35)
        s.win(((cu+0.8,-4.45),(cu+1.15,-3.4)),0.5,0.55,4.1,6.35)
    # Stage 5: Greek Revival/Cape ell east + barn beyond (connected complex;
    # ell/barn are separate/absent footprints, offsets schematic)
    s.walls(6.0,13.0,-2.8,2.8,0.0,2.9)
    s.roof_gable(6.0,13.0,-2.8,2.8,2.9,5.5,axis='u',over=0.35)
    for u in (7.6,9.5,11.4):
        s.win(((6.0,-2.8),(13.0,-2.8)),(u-6.0)/7.0,0.9,0.9,2.45)
        s.win(((13.0,2.8),(6.0,2.8)),(13.0-u)/7.0,0.9,0.9,2.45)
    s.win(((13.0,-2.8),(13.0,2.8)),0.5,0.85,3.4,4.6)
    s.chimney(9.5,0,4.6,6.4,w=0.9,mat='accent')
    s.walls(15.0,20.5,1.5,7.0,0.0,3.8)
    s.roof_gable(15.0,20.5,1.5,7.0,3.8,6.8,axis='u',over=0.35)
    s.win(((15.0,1.5),(20.5,1.5)),0.5,2.8,0.05,3.2,'door')
    s.win(((15.0,1.5),(20.5,1.5)),0.5,0.8,4.4,5.6)
    s.band(-6.0,6.0,-3.4,3.4,0.0,0.7,mat='accent',off=0.07)
    for t in (0.3,0.5,0.72,0.9):
        s.win(F,t,0.95,1.0,2.9); s.win(F,t,0.95,4.2,6.4)
    s.win(F,0.14,1.5,0.05,2.9,'door')
    for t in (0.25,0.55,0.85):
        s.win(Bk,t,0.95,1.0,2.9); s.win(Bk,t,0.95,4.2,6.4)
        s.win(Rt,t,0.9,4.2,6.4)
    for a in (-0.65,0,0.65):  # turret windows, 3 sides, both floors
        import math as _m
        seg=((-4.6+1.67*_m.sin(a-0.3),-3.6-1.67*_m.cos(a-0.3)),(-4.6+1.67*_m.sin(a+0.3),-3.6-1.67*_m.cos(a+0.3)))
        s.win(seg,0.5,0.8,4.1,6.35); s.win(seg,0.5,0.8,7.2,8.65)
    s.win(Lf,0.5,0.95,4.2,6.4)
    s.box(-6.3,6.3,-5.15,-3.3,3.25,3.55,mat='roof')
    s.box(-6.3,-4.4,-3.4,2.5,3.25,3.55,mat='roof')
    for u in (-6.0,-3.6,-1.2,1.2,3.6,6.0): s.column(u,-4.95,0.0,3.25,0.09)
    s.rail(((-6.0,-4.95),(6.0,-4.95)),0.25,1.05,n=18)
    s.chimney(-0.5,0.8,8.6,11.0,w=0.8,mat='accent')
    s.chimney(4.2,0.8,8.4,10.8,w=0.8,mat='accent')
    s.dormer(1.8,-2.5,'S',7.6,w=1.4,h=1.4,depth=1.6)
    s.band(-6.0,6.0,-3.4,3.4,6.8,7.2,mat='trim',off=0.1)
    s.brackets(((-6.0,-3.75),(6.0,-3.75)),7.15,n=12)
    s.roof_gable(-6.2,-3.0,-5.3,-3.2,3.55,4.75,axis='v',over=0.15)  # porch pediment over entry
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.2m/total 12.3m from nomination form, photo proportion and Overture height where present.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
