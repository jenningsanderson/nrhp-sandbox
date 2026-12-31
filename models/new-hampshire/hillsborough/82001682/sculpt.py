#!/usr/bin/env python3
"""Gay, Alpheus, House (82001682), 184 Myrtle St., Manchester.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-hillsborough-4). 2.5-story Italian Villa frame, sand-painted flush boarding, granite foundation; four gable wings pinwheel from center, 3-story hip tower at south/west wing intersection with rusticated arched porch, paired arched tower windows, bracketed ogee cornice; square bay+balcony west gable, semi-octagonal bay south gable, open porch with segmental arches, arched attic windows. Photo: front/south, tower left, long wing right, chimneys.
MATCH: score 90.0, dist 0.0m point-in-footprint, 406m2; second candidate Chandler House 41.7m rejected by name/distance. Identity: confident. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 7deg from east. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="82001682"; NAME="Gay, Alpheus, House"; GERS="0267485d-2db0-4a46-82e4-c399e20a0435"
ANG=7; EAVE=7.2; TOTAL=12.0
WALL=[0.85, 0.78, 0.62, 1]; ROOF=[0.35, 0.32, 0.3, 1]; ACCENT=[0.25, 0.22, 0.2, 1]; TEXTURE="clapboard"
ANCHOR=(-71.45658484642857, 42.99817971428571)
FOOTPRINTS=[{'gersId': '0267485d-2db0-4a46-82e4-c399e20a0435', 'version': 2, 'outline': [[-71.4566828, 42.998212], [-71.4567694, 42.9982037], [-71.4567576, 42.9981378], [-71.456747, 42.9981388], [-71.4567431, 42.9981165], [-71.456734, 42.9981174], [-71.4567265, 42.9980756], [-71.4566944, 42.9980787], [-71.4566928, 42.9980697], [-71.4566008, 42.9980784], [-71.4566018, 42.9980843], [-71.4565536, 42.9980889], [-71.4565621, 42.9981368], [-71.4565225, 42.9981406], [-71.4565266, 42.998164], [-71.4564585, 42.9981705], [-71.456466, 42.9982125], [-71.4564487, 42.9982141], [-71.4564561, 42.9982555], [-71.4563409, 42.9982665], [-71.4563523, 42.99833], [-71.4564859, 42.9983172], [-71.4564771, 42.9982682], [-71.4565459, 42.9982616], [-71.4565386, 42.9982212], [-71.4566013, 42.9982152], [-71.4566044, 42.998232], [-71.456685, 42.9982243], [-71.4566828, 42.998212]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000001d00000053a97e4a3add51c0c53c2b69c57f454011b4b8b53bdd51c0831f8b23c57f4540c48c3a843bdd51c061f3bbfac27f4540f3e2c4573bdd51c0316f1f03c37f45401d4b69473bdd51c08b8c0e48c27f4540293e3e213bdd51c0c6489b4fc27f4540dc2dc9013bdd51c0c177f6f0c07f45400c11267b3add51c0c7aaf70ac17f4540651470743add51c0745078bfc07f4540f5d48ff238dd51c0086c7308c17f4540dd92c1f638dd51c05693f139c17f4540c037972c38dd51c014008860c17f4540f5053e5038dd51c0907758f2c27f4540d8d825aa37dd51c0a8e73812c37f4540433058bb37dd51c0b40584d6c37f4540cc5eb69d36dd51c07eaa0a0dc47f45401a6f2bbd36dd51c0adfa5c6dc57f45404fb39b7436dd51c0faf3c87ac57f4540d263a59336dd51c0acc612d6c67f4540f15476b034dd51c0a0185932c77f454015fd46e034dd51c0cf4e0647c97f454073e5a21037dd51c06484a6dbc87f4540def7b9eb36dd51c082d19b40c77f4540dd674b0c38dd51c0236d3e09c77f45402517aded37dd51c0421658b6c57f4540e9b3a8f438dd51c05f2f0384c57f45406c4da90139dd51c00ce9f010c67f4540b8e4b8533add51c0474959d0c57f454053a97e4a3add51c0c53c2b69c57f4540",-71.45658484642857,42.99817971428571)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)

    s.walls(-12.8,1.3,-10,4.5,0,EAVE); s.roof_gable(-12.8,1.3,-10,4.5,EAVE,10.0,axis="v")
    s.walls(1.3,11.4,-4.9,8.6,0,EAVE); s.roof_gable(1.3,11.4,-4.9,8.6,EAVE,10.0,axis="u")
    s.walls(9.8,20.8,7,14.1,0,6.4); s.roof_gable(9.8,20.8,7,14.1,6.4,9.2,axis="u")
    s.walls(-12.8,-7.8,-10,-5,0,10.2); s.roof_hip(-12.8,-7.8,-10,-5,10.2,12.0,1.6)  # tower SW
#STAGE2
    for u in (-11,-8.5,-3,0): s.win(((-12.8,-10),(1.3,-10)),(u+12.8)/14.1,.9,1.2,3.4,'arch'); s.win(((-12.8,-10),(1.3,-10)),(u+12.8)/14.1,.9,4.4,6.6,'arch')
    s.win(((-12.8,-10),(1.3,-10)),.38,1.4,0,3.2,'door')
    for u in (3,6,9): s.win(((1.3,-4.9),(11.4,-4.9)),(u-1.3)/10.1,.9,1.2,3.4,'arch'); s.win(((1.3,-4.9),(11.4,-4.9)),(u-1.3)/10.1,.9,4.4,6.6,'arch')
    for u in (12,15,18): s.win(((9.8,7),(20.8,7)),(u-9.8)/11,.85,1.1,3.1); s.win(((9.8,7),(20.8,7)),(u-9.8)/11,.85,4.0,6.0)
    for t in (.3,.7): s.win(((-12.8,-10),(-7.8,-10)),t,.8,7.6,9.8,'arch'); s.win(((-12.8,-5),(-12.8,-10)),t,.8,7.6,9.8,'arch')
    s.walls(-6,-2,-11,-10,0,3.4); s.roof_hip(-6,-2,-11,-9.8,3.4,4.3,.8)  # semi-octagonal bay approx
    s.walls(-13.6,-12.8,-4,0,.8,3.6)  # west square bay
#STAGE3
    s.band(-12.8,1.3,-10,4.5,6.8,7.2,mat='trim',off=.12); s.band(1.3,11.4,-4.9,8.6,6.8,7.2,mat='trim',off=.12)
    s.brackets(((-12.8,-10.35),(1.3,-10.35)),6.8,n=12)
    s.box(-12.4,-8.2,-11,-10,0,3.6,mat='trim'); s.steps(((-12.8,-11),(-7.8,-11)),.5,w=2,top=.5,n=3)  # tower porch
    for u in (-4,-2,0): s.column(u,-10.9,.4,3.3,.09)
    s.box(-6.2,-1.8,-11.1,-9.9,3.4,3.65,mat='trim')
    s.chimney(-2,0,9,11.2,.9); s.chimney(15,10.5,8.2,10.4,.9)

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.2m/total 12.0m from nomination form + photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
