#!/usr/bin/env python3
"""Townsend Farm (83004084), E. Harrisville Rd., Dublin.
Evidence read/seen: NPS nomination Text (Section 7/inventory description) + Photos PDF viewed. White painted frame in two sections: oldest 1.5-story 5-bay low-eaved cape cottage 6/6 windows with 8/8 dormer and circular gable window added by Brush; main front 2.5-story Greek Revival section 2/2 fenestration; smaller shed additions at back; large barn at rear. Photos 1 and 3 viewed: taller gabled main block west, long low cape east, dormer on cape front slope, round window in east gable, barn separate to east/rear.
MATCH: ASSUMPTIVE identity_held: chosen 2nd candidate 791b92fd 113.0m2 dist24.7m irregular west footprint (two-section house+sheds); REJECTED top 47488f2b 118.3m2 dist24.0m simple rectangle east as the large barn seen east/rear in Photo 3. Both <=25m, no name/address in Overture; identity_held flagged.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 10deg, front/facade as coded.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="83004084"; NAME="Townsend Farm"; GERS="791b92fd-bdba-4852-8c09-e74be5fc51e8"
ANG=10; EAVE=6.2; TOTAL=8.8
WALL=[0.93, 0.92, 0.88, 1]; ROOF=[0.35, 0.33, 0.32, 1]; ACCENT=[0.4, 0.38, 0.35, 1]; TEXTURE="clapboard"
ANCHOR=(-72.03834175, 42.917553749999996)
FOOTPRINTS=[{'gersId': '791b92fd-bdba-4852-8c09-e74be5fc51e8', 'version': 4, 'outline': [[-72.038396, 42.917589], [-72.038385, 42.917544], [-72.038429, 42.917538], [-72.038419, 42.917497], [-72.038211, 42.917525], [-72.038224, 42.917577], [-72.038331, 42.917563], [-72.038339, 42.917597], [-72.038396, 42.917589]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000900000006137f14750252c0ad156d8e737545400cea5be6740252c00d52f01472754540f38de89e750252c02b6b9be271754540e222f774750252c0cc96ac8a707545403dd68c0c720252c096218e7571754540077b1343720252c0e947c3297375454012dbdd03740252c0848252b47275454053ca6b25740252c030f488d17375454006137f14750252c0ad156d8e73754540",-72.03834175,42.917553749999996)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)

    s.walls(-7.3,1.1,-5.1,4.7,0,6.2)  # main 2.5-story Greek Revival block (west)
    s.roof_gable(-7.3,1.1,-5.1,4.7,6.2,8.8,axis='v',over=0.35)
    s.walls(1.1,9.9,-5.0,0.9,0,3.1)  # 1.5-story cape cottage (east)
    s.roof_gable(1.1,9.9,-5.0,0.9,3.1,5.6,axis='u',over=0.35)
    s.walls(-3.7,1.1,0.9,4.7,0,2.6)  # rear shed addition inside footprint notch
    s.roof_shed_v(-3.7,1.1,0.9,4.7,3.2,2.6,over=0.2)
#STAGE2
    F=((-7.3,-5.1),(1.1,-5.1)); C=((1.1,-5.0),(9.9,-5.0))
    for u in (-6.0,-3.8,-1.6,0.2):
        s.win(F,(u+7.3)/8.4,0.95,1.1,3.1); s.win(F,(u+7.3)/8.4,0.95,3.9,5.8)
    s.win(F,0.62,1.1,0.1,2.6,'door')
    for u in (2.6,4.4,6.2,8.0,9.2): s.win(C,(u-1.1)/8.8,0.9,1.0,2.7)
    s.win(C,0.42,1.0,0.1,2.4,'door')
    s.dormer(5.2,-4.2,'S',3.4,w=1.3,h=1.4,depth=1.6)  # Brush 8/8 dormer
    s.win(((9.9,-5.0),(9.9,0.9)),0.5,0.9,3.6,4.5,'disc')  # circular gable window
    for t in (0.3,0.7):
        s.win(((-7.3,-5.1),(-7.3,4.7)),t,0.9,1.2,3.0); s.win(((-7.3,-5.1),(-7.3,4.7)),t,0.9,4.0,5.8)
#STAGE3
    s.band(-7.3,1.1,-5.1,4.7,5.85,6.2,mat='trim',off=0.08)
    s.chimney(-3.1,2.8,7.5,9.6,w=0.8,mat='accent'); s.chimney(8.6,-2.0,4.6,6.4,w=0.7,mat='accent')
    s.steps(F,0.62,w=1.6,top=0.35,n=2); s.steps(C,0.42,w=1.4,top=0.3,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.2m/total 8.8m from nomination description/photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
