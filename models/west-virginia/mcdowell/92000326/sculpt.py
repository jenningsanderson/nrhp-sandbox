#!/usr/bin/env python3
"""Pocahontas Fuel Company Store and Office Buildings (Co. Rt. 8, Jenkinjones).
Evidence: 1917 A.B. Mahood two-story brick company store (matched building; office across road not in footprint), flat roof, stone foundation, two wide concrete stair sets to platform and two entrances with large flanking display windows, five bays multipaned industrial windows facade second floor, seven-bay sides with brick pilasters, brick cornice/concrete parapet taller on facade with company name inscribed, concrete entablature with dentils, east delivery entrance, one-story rear storage building. Section 7 + Photos viewed (store long side and office across road distinguished).
MATCH: Top candidate score 39.8, dist 0.2 m, 223.3 m2 rectangle; aspect fits store (5-bay facade, 7-bay sides) over office. Accepted for store only, flagged partial complex: office building across road excluded, rear storage approximated.
Frame u at -46 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Gaps/inference labelled in README."""
import math, sys
from pathlib import Path
REF="92000326"; NAME='Pocahontas Fuel Company Store and Office Buildings'; GERS="63b6765c-9ec2-4321-9526-c13d6ddb663b"
ANG=-46; EAVE=9.0; TOTAL=10.1
WALL=[0.57, 0.34, 0.26, 1]; ROOF=[0.34, 0.33, 0.32, 1]; ACCENT=[0.15, 0.18, 0.2, 1]; TEXTURE="brick"
ANCHOR=(-81.423919375, 37.2914247)
FOOTPRINTS=[
 {'gersId': '63b6765c-9ec2-4321-9526-c13d6ddb663b', 'version': 4, 'outline': [[-81.4239393, 37.2915224], [-81.4240406, 37.2914468], [-81.4238995, 37.291327], [-81.4237981, 37.2914026], [-81.4239393, 37.2915224]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import Builder, UVSculptor, footprint_from_wkb, install_panelization, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000004e3f4dd2215b54c09506239b50a54240474b2f7b235b54c00e43f5204ea542409c525e2b215b54c08db800344aa54240d8e610821f5b54c0147c2eae4ca542404e3f4dd2215b54c09506239b50a54240",-81.423919375,37.2914247)
T,_th=uv_transform(ANG)
install_panelization(Builder,[True,2.2])
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)

    s.box(-10.5,10.5,-7,7,0,0.9,mat='trim')
    s.walls(-9.5,9.5,-6.2,6.2,0.9,9.0); s.box(-9.7,9.7,-6.4,6.4,9.0,9.25,mat='roof')
    s.walls(-14,-10.5,-4,4,0.9,4.6); s.box(-14.2,-10.3,-4.2,4.2,4.6,4.85,mat='roof')
    s.box(9.5,12.5,-6.5,6.5,0,0.9,mat='trim')

        # openings/features

    W(((9.5,-6.2),(9.5,6.2)),[0.14,0.32,0.5,0.68,0.86],1.25,5.7,8.4)
    W(((9.5,-6.2),(9.5,6.2)),[0.16,0.84],2.7,1.4,4.7)
    W(((9.5,-6.2),(9.5,6.2)),[0.38,0.62],1.5,0.9,4.7,'door')
    for sgn in (-1,1):
        seg=((-9.5,6.2*sgn),(9.5,6.2*sgn))
        W(seg,[i/8 for i in range(1,8)],1.2,5.7,8.4)
        W(seg,[i/8 for i in range(1,8)],1.2,1.9,4.7)
    W(((-9.5,-6.2),(-9.5,6.2)),[0.3,0.7],1.1,5.7,8.4)

        # materials/refinement

    s.band(-9.5,9.5,-6.2,6.2,8.45,9.0,mat='trim',off=0.1)
    s.band(-9.5,9.5,-6.2,6.2,5.05,5.45,mat='trim',off=0.09)
    s.box(9.45,9.72,-5,5,9.0,10.1,mat='trim')
    for sgn in (-1,1):
        for i in range(8):
            u=-9.5+19*i/7; s.box(u-0.28,u+0.28,6.2*sgn-0.14,6.2*sgn+0.14,0.9,8.45,mat='wall')
    s.brackets(((9.65,-6.2),(9.65,6.2)),5.05,n=14)
    s.steps(((9.5,-6.5),(12.5,-6.5)),0.5,w=2.6,top=0.9,n=4)
    s.steps(((12.5,6.5),(9.5,6.5)),0.5,w=2.6,top=0.9,n=4)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 9.0 m / total 10.1 m facade parapet from two-story store photo; Overture height 4.82 m not used.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=1,texture_from_stage=1,wall_color_from_stage=1))
if __name__=="__main__":
    main()
