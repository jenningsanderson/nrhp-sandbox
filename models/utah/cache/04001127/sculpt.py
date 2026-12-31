#!/usr/bin/env python3
"""Merrill, Louis Edgar and Clara H., House (244 W. Main St., Richmond).
Evidence: 1921 one-story brick Arts & Crafts/Prairie bungalow, rectangular footprint front porch under south end of simple gable roof, smaller enclosed porch projecting east, dark purplish-red brick base + half-height porch walls with concrete coping, sulfur-yellow brick walls, square porch columns, stucco gable ends faux half-timbering, exposed rafter tails/purlins, leaded-glass gable window, seamed metal roof, 1,251 sq ft main floor. Photos p.1 viewed (south facade).
MATCH: Point-in-footprint, score 90.0, margin 75.9; accepted.
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean, never
the NRHP point. No procedural generator; explicit dimensions from evidence
above. Unseen elevations follow the documented bay rhythm."""
import math, sys
from pathlib import Path
REF="04001127"; NAME='Merrill, Louis Edgar and Clara H., House'; GERS="862640b1-d7bd-4c62-b5ec-454a680017fb"
ANG=0; EAVE=3.8; TOTAL=6.2
WALL=[0.82, 0.68, 0.32, 1]; ROOF=[0.42, 0.24, 0.26, 1]; ACCENT=[0.13, 0.17, 0.21, 1]; TEXTURE='brick'
ANCHOR=(-111.8155613875, 41.923004)
FOOTPRINTS=[
 {'gersId': '862640b1-d7bd-4c62-b5ec-454a680017fb', 'version': 2, 'outline': [[-111.8155291, 41.9230732], [-111.8156682, 41.9230756], [-111.8156728, 41.9229305], [-111.815534, 41.9229281], [-111.8155323, 41.9229833], [-111.8155128, 41.922983], [-111.8155114, 41.923029], [-111.8155305, 41.9230293], [-111.8155291, 41.9230732]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000009000000ed5bf7a031f45bc033e83a4327f64440c8d864e833f45bc027de5c5727f64440270fb0fb33f45bc08ffd2c9622f64440abb184b531f45bc09b070b8222f644403a5563ae31f45bc08820185124f644400a5e995c31f45bc0cae1934e24f64440f920ba5631f45bc03a2174d025f64440fe98d6a631f45bc0f95ff8d225f64440ed5bf7a031f45bc033e83a4327f64440',-111.8155613875,41.923004)
T,_th=uv_transform(ANG)
_loc=[(x*math.cos(math.radians(ANG))+y*math.sin(math.radians(ANG)),-x*math.sin(math.radians(ANG))+y*math.cos(math.radians(ANG))) for x,y in PTS]
U0=min(q[0] for q in _loc); U1=max(q[0] for q in _loc); V0=min(q[1] for q in _loc); V1=max(q[1] for q in _loc)
CU=(U0+U1)/2; CV=(V0+V1)/2; Wd=U1-U0; Dp=V1-V0
def build():
    if not getattr(Builder,'_ut13_panelized',False):
        install_panelization(Builder,[True,2.4]); Builder._ut13_panelized=True
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    s.walls(U0+0.080*Wd,U0+0.920*Wd,V0+0.160*Dp,V0+0.960*Dp,0.0,3.8,mat='wall')
    s.roof_gable(U0+0.080*Wd,U0+0.920*Wd,V0+0.160*Dp,V0+0.960*Dp,3.8,6.2,axis='v',over=0.35)
    s.walls(U0+0.920*Wd,U0+1.000*Wd,V0+0.400*Dp,V0+0.750*Dp,0.0,3.1,mat='wall')
    s.roof_gable(U0+0.920*Wd,U0+1.000*Wd,V0+0.400*Dp,V0+0.750*Dp,3.1,4.6,axis='u',over=0.35)
    s.box(U0+0.080*Wd,U0+0.920*Wd,V0+0.020*Dp,V0+0.180*Dp,0.0,0.75,mat='trim')
    s.column(U0+0.290*Wd,V0+0.032*Dp,0.75,3.15,r=0.13)
    s.column(U0+0.710*Wd,V0+0.032*Dp,0.75,3.15,r=0.13)
    s.win(((U0+0.080*Wd,V0+0.160*Dp),(U0+0.920*Wd,V0+0.160*Dp)),0.5,1.2,0.75,3.05,'door')
    s.win(((U0+0.080*Wd,V0+0.160*Dp),(U0+0.920*Wd,V0+0.160*Dp)),0.2,1.8,1.35,3.35,'rect')
    s.win(((U0+0.080*Wd,V0+0.160*Dp),(U0+0.920*Wd,V0+0.160*Dp)),0.8,1.8,1.35,3.35,'rect')
    s.win(((U0+0.080*Wd,V0+0.160*Dp),(U0+0.920*Wd,V0+0.160*Dp)),0.5,0.8,4.6,6.0,'rect')
    s.win(((U0+0.080*Wd,V0+0.160*Dp),(U0+0.080*Wd,V0+0.960*Dp)),0.2,1.25,1.35,3.35,'rect')
    s.win(((U0+0.080*Wd,V0+0.160*Dp),(U0+0.080*Wd,V0+0.960*Dp)),0.42,1.25,1.35,3.35,'rect')
    s.win(((U0+0.080*Wd,V0+0.160*Dp),(U0+0.080*Wd,V0+0.960*Dp)),0.64,1.25,1.35,3.35,'rect')
    s.win(((U0+0.080*Wd,V0+0.160*Dp),(U0+0.080*Wd,V0+0.960*Dp)),0.86,1.25,1.35,3.35,'rect')
    s.win(((U0+0.920*Wd,V0+0.160*Dp),(U0+0.920*Wd,V0+0.960*Dp)),0.18,1.25,1.35,3.35,'rect')
    s.win(((U0+0.920*Wd,V0+0.160*Dp),(U0+0.920*Wd,V0+0.960*Dp)),0.85,1.25,1.35,3.35,'rect')
    s.win(((U0+0.080*Wd,V0+0.960*Dp),(U0+0.920*Wd,V0+0.960*Dp)),0.3,1.05,1.35,3.3,'rect')
    s.win(((U0+0.080*Wd,V0+0.960*Dp),(U0+0.920*Wd,V0+0.960*Dp)),0.7,1.05,1.35,3.3,'rect')
    s.win(((U0+1.000*Wd,V0+0.400*Dp),(U0+1.000*Wd,V0+0.750*Dp)),0.5,1.4,1.2,2.9,'rect')
    s.band(U0+0.080*Wd,U0+0.920*Wd,V0+0.160*Dp,V0+0.960*Dp,1.55,1.8,mat='accent',off=0.08)
    s.band(U0+0.080*Wd,U0+0.920*Wd,V0+0.160*Dp,V0+0.960*Dp,3.5,3.8,mat='trim',off=0.08)
    s.steps(((U0+0.080*Wd,V0+0.020*Dp),(U0+0.920*Wd,V0+0.020*Dp)),0.5,w=2.2,top=0.75,n=4)
    s.chimney(U0+0.500*Wd,V0+0.720*Dp,5.9,7.4,w=0.65)
    # stage5: porch under south gable, two-tone brick, half-timbered stucco gable
    s.roof_gable(U0+0.080*Wd,U0+0.920*Wd,V0+0.020*Dp,V0+0.300*Dp,3.15,5.9,axis='v',over=0.4)
    s.band(U0+0.080*Wd,U0+0.920*Wd,V0+0.160*Dp,V0+0.960*Dp,0.0,1.55,mat='roof',off=0.1)
    s.box(U0+0.080*Wd,U0+0.920*Wd,V0+0.020*Dp,V0+0.055*Dp,0.75,2.0,mat='roof')
    s.box(U0+0.080*Wd,U0+0.920*Wd,V0+0.020*Dp,V0+0.055*Dp,2.0,2.18,mat='trim')
    for _u in (0.290,0.710):
        s.box(U0+_u*Wd-0.24,U0+_u*Wd+0.24,V0+0.032*Dp-0.24,V0+0.032*Dp+0.24,0.75,3.15,mat='trim')
    # faux half-timbering on south stucco gable + leaded window
    s.box(U0+0.200*Wd,U0+0.800*Wd,V0+0.160*Dp-0.16,V0+0.160*Dp+0.02,3.8,5.9,mat='trim')
    for _u in (0.30,0.42,0.58,0.70):
        s.box(U0+_u*Wd-0.09,U0+_u*Wd+0.09,V0+0.160*Dp-0.24,V0+0.160*Dp-0.10,3.8,5.75,mat='accent')
    s.box(U0+0.200*Wd,U0+0.800*Wd,V0+0.160*Dp-0.24,V0+0.160*Dp-0.10,4.55,4.73,mat='accent')
    s.win(((U0+0.080*Wd,V0+0.160*Dp-0.24),(U0+0.920*Wd,V0+0.160*Dp-0.24)),0.5,1.0,4.55,6.05,'rect',mat='trim')
    s.brackets(((U0+0.080*Wd,V0+0.160*Dp),(U0+0.080*Wd,V0+0.960*Dp)),3.75,n=12)
    s.brackets(((U0+0.920*Wd,V0+0.160*Dp),(U0+0.920*Wd,V0+0.960*Dp)),3.75,n=12)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'1-story bungalow; eave 3.8/ridge 6.8 from photo; Overture h 3.49 ML low.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,wall_color_from_stage=1))
if __name__=="__main__":
    main()
