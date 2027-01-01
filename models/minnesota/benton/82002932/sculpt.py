#!/usr/bin/env python3
"""Church of Sts. Peter and Paul--Catholic (82002932), State St., Gilman.
Evidence read/viewed: NPS nomination Text (Section 7/description) + Photos PDF, cache-mn3.
1930 Beaux Arts basilica church (Cordelia and Olson), polychromed brick on elevated banded brick foundation; symmetrical front, central coped gable, tri-part entry portico, monumental stair, wheel window, flanking square towers with octagonal open belfries, onion domes, crosses and urns; side facades eight bays, engaged pilasters/corbels, coupled arched windows, semi-polygonal side-apse in second bay from west; semicircular rear apse with clerestory and single-story side rooms. Complex also has 1909 school south and 1924 rectory north, not modelled. Photo 1 (looking northeast) viewed: front at WNW end, SW side visible.
MATCH: Chosen candidate score 49.8, dist 6.6 m, area 581.5 m2, name 'Saints Peter-Paul Catholic Church' (name-sim 0.66); margin 49.8 over 0.0-score neighbours. Footprint is a skewed 17.8x32.5 m quad; model rectangle rooted on its axes, front WNW inferred from photo caption/view. Complex: matched church only; school and rectory flagged, not sculpted.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 57.4deg.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="82002932"; NAME="Church of Sts. Peter and Paul--Catholic"; GERS="cd857914-2854-448f-ab1c-a77cfddd246c"
ANG=57.4; EAVE=9.5; TOTAL=23.5
WALL=[0.48, 0.3, 0.22, 1]; ROOF=[0.25, 0.26, 0.28, 1]; ACCENT=[0.16, 0.2, 0.26, 1]; TEXTURE="brick"
ANCHOR=(-93.94546304,45.73655470)
FOOTPRINTS=[
 {'gersId': 'cd857914-2854-448f-ab1c-a77cfddd246c', 'version': 1, 'outline': [[-93.9455432, 45.7366892], [-93.9456595, 45.7365501], [-93.9453466, 45.7363544], [-93.9452227, 45.7364906], [-93.9455432, 45.7366892]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000223da0c7837c57c080a8ead44bde4640b6696caf857c57c0caae0f4647de4640a098068f807c57c0032269dc40de4640f5fb59877e7c57c0dd67f05245de4640223da0c7837c57c080a8ead44bde4640",-93.94546304,45.73655470)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)

    # STAGE1
    s.walls(-8.8,4.6,-16.0,11.0,0,9.5)  # nave
    s.roof_gable(-8.8,4.6,-16.0,11.0,9.5,13.5,axis='v',over=0.35)
    s.walls(-8.8,4.6,11.0,12.4,0,11.0)  # central front gable block
    s.roof_gable(-8.8,4.6,10.6,12.4,11.0,13.8,axis='v',over=0.25)
    for a,b in ((-11.0,-6.8),(2.6,6.8)):  # square towers
        s.walls(a,b,-0+8.8,13.0,0,16.5)
    s.cyl(-2.1,-16.0,4.6,0,7.0,mat='wall',seg=14)  # rear apse
    s.cone(-2.1,-16.0,4.9,7.0,9.6,mat='roof',seg=14)
    s.box(-9.6,-6.2,-19.2,-15.6,0,4.2,mat='wall'); s.box(2.0,5.4,-19.2,-15.6,0,4.2,mat='wall')  # rear side rooms
    # STAGE2
    Lf=((-8.8,-14.0),(-8.8,9.0)); Rt=((4.6,9.0),(4.6,-14.0)); F=((-8.8,12.4),(4.6,12.4))
    for i in range(8):
        t=(i+0.5)/8
        for seg in (Lf,Rt):
            s.win(seg,max(0.02,t-0.022),0.75,2.6,6.4,'arch'); s.win(seg,min(0.98,t+0.022),0.75,2.6,6.4,'arch')
    for t in (0.28,0.5,0.72): s.win(F,t,1.5,1.4,4.6,'door')
    s.win(F,0.5,2.2,7.6,9.8,'disc')  # wheel window
    for a,b in ((-11.0,-6.8),(2.6,6.8)):
        seg=((a,13.0),(b,13.0))
        s.win(seg,0.5,0.8,3.0,5.2,'arch'); s.win(seg,0.5,0.7,8.0,9.6,'arch'); s.win(seg,0.5,1.0,11.5,14.8,'arch')
    # STAGE3
    for cx in (-8.9,4.7):  # octagonal open belfry + onion dome + cross + urns
        s.cyl(cx,10.9,2.05,16.5,19.6,mat='accent',seg=8)
        s.cone(cx,10.9,2.45,19.6,22.6,mat='roof',seg=8)
        s.column(cx,10.9,22.6,23.5,0.06,mat='trim'); s.box(cx-0.45,cx+0.45,10.82,10.98,22.95,23.1,mat='trim')
        for dx,dy in ((-1.9,9.2),(1.9,9.2),(-1.9,12.6),(1.9,12.6)): s.cyl(cx+dx,dy,0.28,16.5,17.5,mat='trim',seg=8)
    for u in (-6.4,-2.1,2.2): s.column(u,13.15,1.2,5.0,0.28,mat='trim')  # portico columns
    s.box(-8.2,4.0,12.4,13.5,5.0,5.45,mat='trim')
    s.steps(F,0.5,w=7.0,top=1.4,n=6)  # monumental stair
    s.band(-8.8,4.6,-16.0,11.0,8.9,9.5,mat='trim',off=0.09)
    s.band(-8.8,4.6,-16.0,12.4,0,1.3,mat='accent',off=0.08)  # elevated banded foundation
    s.cyl(-9.3,-8.0,1.5,0,5.5,mat='wall',seg=10); s.cyl(5.1,-8.0,1.5,0,5.5,mat='wall',seg=10)  # side apses
    s.cone(-9.3,-8.0,1.7,5.5,7.2,mat='roof',seg=10); s.cone(5.1,-8.0,1.7,5.5,7.2,mat='roof',seg=10)
    s.column(-2.1,12.4,13.8,14.7,0.06,mat='trim')  # gable cross
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 9.5m/total 23.5m from nomination description + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
