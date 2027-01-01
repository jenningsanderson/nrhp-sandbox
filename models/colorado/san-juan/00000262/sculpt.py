#!/usr/bin/env python3
"""Shenandoah--Dives Mill (00000262), CO 110, 2 mi. NE of Silverton, Silverton.
Evidence: Four-level frame/metal mill irregular plan, truss-timber Oregon fir, native timber sheeting, gable+shed corrugated galvanized roofs various levels (aluminum/green/rust-red), concrete foundations, approx 90ft back/106ft front x 252ft sides; banks of windows each level originally, many covered 1981 corrugated siding; top level gabled, second shed, third gabled, lower aluminum shed; north three 9/9 triple, east triple sets, south fifteen 9-pane third level, west six 9/9 third; tram terminal/workshop/crushing additions not modelled separately.
MATCH: score33.4 dist6.6m area3549m2 named Mayflower Mill (other name in nomination), margin20.1; huge stepped footprint 126x95m bounding, model terraced mill mass inside outline axis. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 76.0m at -18deg, v depth 30.0m, front facade at +v unless noted in evidence.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="00000262"; NAME="Shenandoah--Dives Mill"; GERS="5eca837f-4939-4869-9983-0fbcec97c5ed"
ANG=-18; EAVE=15.0; TOTAL=19.0; W=76.0; D=30.0; CX=0; CY=0
WALL=[0.58, 0.55, 0.5, 1]; ROOF=[0.5, 0.48, 0.45, 1]; ACCENT=[0.85, 0.83, 0.78, 1]; TEXTURE="metal"
ANCHOR=(-107.62765649722222,37.82884263333333)
FOOTPRINTS=[
 {'gersId': '5eca837f-4939-4869-9983-0fbcec97c5ed', 'version': 2, 'outline': [[-107.6284732, 37.8285341], [-107.6284502, 37.8284767], [-107.6282168, 37.8285512], [-107.6278579, 37.828426], [-107.6278261, 37.8285315], [-107.6279069, 37.8285557], [-107.6277621, 37.8288537], [-107.6276621, 37.8288291], [-107.6275989, 37.8290135], [-107.6270704, 37.8288642], [-107.6269387, 37.8287027], [-107.6268922, 37.8287273], [-107.6268456, 37.8287519], [-107.6269264, 37.8288309], [-107.6268421, 37.8288116], [-107.6268298, 37.828866], [-107.6269211, 37.8288941], [-107.6269124, 37.828959], [-107.6270089, 37.8289661], [-107.627332, 37.8290503], [-107.627346, 37.8289906], [-107.6276217, 37.8290732], [-107.6276129, 37.8291083], [-107.6277885, 37.829161], [-107.6277797, 37.8291855], [-107.6280747, 37.8292803], [-107.6281326, 37.8291469], [-107.6279957, 37.8290977], [-107.6280396, 37.8290135], [-107.6279922, 37.8289942], [-107.6280431, 37.8289187], [-107.6281115, 37.8287413], [-107.6281677, 37.8286237], [-107.6281976, 37.8286272], [-107.6282204, 37.8285745], [-107.6282362, 37.8286026], [-107.6284732, 37.8285341]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000025000000661aa8e738e85ac0768fc7670dea42408a0a308738e85ac0bfff45860bea42400fb33cb434e85ac0e18739f70dea424041c2e6d22ee85ac0fb93f8dc09ea4240d0c4854d2ee85ac0581af8510dea4240b21b6ca02fe85ac00b35f91c0eea4240c54a16412de85ac09555c7e017ea4240131ca89d2be85ac08f3c6b1217ea42405ba093942ae85ac0a438471d1dea42408912e3eb21e85ac0a0e9db3818ea424031467fc31fe85ac0af4d19ee12ea4240854776001fe85ac0b46675bc13ea42400ee9013d1ee85ac0ba7fd18a14ea4240f03fe88f1fe85ac006b5842117ea424062d0532e1ee85ac0d1459e7f16ea424020cabcfa1de85ac01762f54718ea4240086bad791fe85ac076acad3319ea42403ddd2f551fe85ac0c85c19541bea424043f3efe920e85ac0107fa88f1bea4240feee1d3526e85ac0979efa511eea4240b151d66f26e85ac080d82d5d1cea4240a3f034f42ae85ac0bbfe13121fea42400e034ccf2ae85ac0ccab843820ea42408313d1af2de85ac0300f99f221ea4240ef25e88a2de85ac0a1681ec022ea42407bfc396032e85ac0c9db5bdb25ea42404ba3135333e85ac0368a517c21ea4240d561e01431e85ac02b5899df1fea4240f2a501cd31e85ac0a438471d1dea42402849320631e85ac06ec9607b1cea42409fbeafdb31e85ac07cc509021aea424075af93fa32e85ac0192ce63114ea4240d4f94be633e85ac06318665710ea42403edbb46334e85ac0bc49c27410ea4240862b56c334e85ac058e6adba0eea4240744a9b0535e85ac0b73066a60fea4240661aa8e738e85ac0768fc7670dea4240",-107.62765649722222,37.82884263333333)
T,_th=uv_transform(ANG)
X0=CX-W/2; X1=CX+W/2; Y0=CY-D/2; Y1=CY+D/2
F=((X0,Y1),(X1,Y1)); Bk=((X1,Y0),(X0,Y0)); Lf=((X0,Y0),(X0,Y1)); Rt=((X1,Y1),(X1,Y0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    # four terraced levels descending along +u
    for i,(a,b,h) in enumerate(((-38,-19,19.0),(-19,0,15.5),(0,19,12.0),(19,38,8.5))):
        s.walls(a,b,Y0,Y1,0,h-2.6)
        if i%2==0: s.roof_gable(a,b,Y0,Y1,h-2.6,h,axis='u',over=0.3)
        else: s.roof_shed_v(a,b,Y0,Y1,h-3.4,h-0.4,over=0.3)
    # Stage 2: openings/features
    for seg in (F,Bk):
        for i in range(14):
            t=(i+0.5)/14; u=X0+W*t; h=17.5-11*t
            s.win(seg,t,1.7,h-4.6,h-2.2); s.win(seg,t,1.7,max(1.2,h-8.2),max(3.4,h-5.8))
    for seg in (Lf,Rt):
        for t in (0.25,0.5,0.75): s.win(seg,t,1.8,3.0,5.4); s.win(seg,t,1.8,7.0,9.4)
    # Stage 3: materials/refinement
    for a in (-19,0,19): s.band(a-0.2,a+0.2,Y0,Y1,0,10,mat='trim',off=0.05)
    s.chimney(X0+8,CY,17.5,21.0,1.1)
    s.box(X1-6,X1,Y1,Y1+3,0,5.5,mat='wall'); s.roof_shed_v(X1-6,X1,Y1,Y1+3,6.4,5.5,over=0.25)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 15.0m/total 19.0m from nomination form, story count and photo proportion; Overture height not used as authority.",photo_credit="NRHP nomination Photos PDF" if "text+photos"!="none-substitute" else "substitute evidence, see README")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
