#!/usr/bin/env python3
"""Hills Memorial Library (84002812), 16 Library St., Hudson.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (text+photos). 1.5-story cross-plan uncoursed fieldstone library, Spanish clay tile gable roof, first floor 7ft above grade/high basement, flat/pointed arch windows with fieldstone voussoirs; transverse block slightly higher with west entrance porch (fieldstone piers, diagonal buttresses, cypress half-timbered gallery above with three 12-light casements, incised vergeboards) and east semicircular rear projection with conical roof, large fieldstone chimney, wide casement windows; main block large multi-light casements each side/end, projecting bargeboards/wooden pinnacles at gable peaks. Photo 1 (front SW) viewed.
MATCH: Chosen a92cfcc4 v3 score90 dist0 area595.5 point-in-footprint, cross/merged outline incl. east rectangular block. REJECTED 9d82472e named Hills Memorial Library score53 dist37m: name-sim only, point not in it; historic building at 16 Library St is the point-in-footprint stone building now superintendent office. identity confident, east block/addition footprint fit flagged in model. Identity: confident: point-in-footprint score90 dist0; footprint now named 'Office of the Superintendent' (historic library repurposed); named 'Hills Memorial Library' candidate 37m NE rejected as later library building/name transfer. Anchor = primary footprint ring vertex-mean, never NRHP point.
Frame: u at 40.0deg from east. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="84002812"; NAME='Hills Memorial Library'; GERS="a92cfcc4-46c8-4730-ae7b-d76c0d5cf474"
ANG=40.0; EAVE=8.0; TOTAL=11.6; W=29.4; D=24.8
WALL=[0.62, 0.58, 0.52, 1]; ROOF=[0.55, 0.3, 0.22, 1]; ACCENT=[0.3, 0.22, 0.16, 1]; TEXTURE="stone"
ANCHOR=(-71.438195673,42.765172767)
FOOTPRINTS=[
 {'gersId': 'a92cfcc4-46c8-4730-ae7b-d76c0d5cf474', 'version': 3, 'outline': [[-71.4383256, 42.7651727], [-71.4383753, 42.7651423], [-71.4383378, 42.7651092], [-71.4382913, 42.7650682], [-71.4382387, 42.7651003], [-71.4381834, 42.7650515], [-71.4380617, 42.7651258], [-71.438071, 42.765134], [-71.4380469, 42.7651487], [-71.4380598, 42.76516], [-71.4379804, 42.7652085], [-71.4381337, 42.7653438], [-71.4382148, 42.7652942], [-71.4382339, 42.765311], [-71.4383808, 42.7652213], [-71.4383256, 42.7651727]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000010000000f93fd1860ddc51c06125d52df1614540f33746570edc51c0a3a4d12ef061454070e6fcb90ddc51c032ef2719ef614540c4e7f3f60cdc51c0d41a39c1ed614540dc15551a0cdc51c074547fceee6145409b2963320bdc51c0bc202235ed61454055c8f03309dc51c0b52968a4ef614540dd94f25a09dc51c0628731e9ef6145404f67ddf508dc51c0d8898164f06145404facf82b09dc51c08b1a4cc3f06145407f92f1de07dc51c0840f255af2614540a131ee610adc51c022991fc9f6614540e2a716b60bdc51c0c4680c29f5614540e81f33060cdc51c07022fab5f561454070cc576e0edc51c0efd984c5f2614540f93fd1860ddc51c06125d52df1614540",-71.438195673,42.765172767)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-7.6,8.1,-11.4,13.4,0,8.0)  # main N-S (uv v) block
    s.roof_gable(-7.6,8.1,-11.4,13.4,8.0,11.4,axis='v',over=0.5)
    s.walls(-12.9,-7.6,-4.3,6.4,0,8.6)  # transverse west porch block, slightly higher
    s.roof_gable(-12.9,8.1,-4.3,6.4,8.6,11.6,axis='u',over=0.5)  # transverse roof to rear bay
    s.cyl(10.6,1.0,3.4,0,8.2,mat='wall',seg=14)  # semicircular east rear projection
    s.cone(10.6,1.0,3.9,8.2,10.8,mat='roof',seg=14)  # conical bay roof
    s.walls(8.1,13.0,-2.2,4.2,0,4.2); s.box(8.1,13.0,-2.2,4.2,4.2,4.6,mat='roof')  # recessed connector (stage 5)
    s.walls(13.0,16.5,-7.0,9.0,0,5.0)  # east later block, reduced + separated so cross-plan/conical bay dominate
    s.roof_gable(13.0,16.5,-7.0,9.0,5.0,6.8,axis='v',over=0.35)
    # Openings/features
    F=((-12.9,-4.3),(-12.9,6.4)); Lf=((-7.6,13.4),(-7.6,-11.4)); Rt=((8.1,-11.4),(8.1,13.4)); Bk=((8.1,13.4),(-7.6,13.4)); S=(( -7.6,-11.4),(8.1,-11.4))
    s.win(F,0.5,1.9,2.1,5.4,'door')  # porch entrance, raised main floor
    for t in (0.32,0.5,0.68): s.win(F,t,0.95,6.1,8.1,'rect')  # half-timber gallery casements
    for seg in (Lf,Rt):
        for t in (0.16,0.84):
            s.win(seg,t,2.3,2.6,6.2,'arch'); s.win(seg,t,1.5,0.5,1.9,'arch')
    for seg in (Bk,S):
        s.win(seg,0.5,3.2,2.6,6.4,'arch'); s.win(seg,0.5,2.2,0.5,1.9,'arch')
    for t in (.25,.5,.75): s.win(((16.5,-7.0),(16.5,9.0)),t,1.5,1.4,4.2,'rect')
    for t in (.3,.7): s.win(((13.0,-7.0),(16.5,-7.0)),t,1.2,1.4,4.2,'rect'); s.win(((16.5,9.0),(13.0,9.0)),t,1.2,1.4,4.2,'rect')
    s.win(((14.0,1.0),(14.0,1.0)),0.5,0.1,0,0.1,'rect') if False else None
    # Refinement
    s.band(-7.6,8.1,-11.4,13.4,0,2.1,mat='accent',off=0.1)  # high fieldstone basement
    for v in (-3.2,-0.6,2.0,4.6): s.box(-13.25,-12.7,v-0.14,v+0.14,5.7,8.6,mat='accent')  # timber studs
    for v in (-4.0,6.1): s.box(-13.3,-11.8,v-0.5,v+0.5,0,5.7,mat='wall')  # porch piers/buttresses
    s.chimney(9.6,1.0,6.0,12.0,w=1.5,mat='wall')  # large fieldstone rear chimney, at conical bay
    s.box(-0.2,0.7,13.2,13.6,10.9,11.9,mat='accent'); s.box(-0.2,0.7,-11.6,-11.2,10.9,11.9,mat='accent')  # gable pinnacles
    s.steps(((-12.9,-4.3),(-12.9,6.4)),0.5,w=3.4,top=2.1,n=7)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.0m/total 11.6m from nomination stories/dimensions + photo proportion; Overture height 6.923525810241699 checked, not copied.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
