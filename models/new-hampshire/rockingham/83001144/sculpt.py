#!/usr/bin/env python3
"""Crockett, John, House (83001144), 245 Portsmouth Ave., Stratham.
Evidence: NPS nomination Section 7 read + Photos PDF viewed. c.1760 simplified Georgian 5x2-bay 2.5-story frame house ~31ft wide, gable asphalt roof, central brick chimney corbelled cap, feather-edge clapboard (dark in photo), granite foundation, center south entrance 5-light transom pilasters/architrave, 9/6 first-story 6/6 second-story sash, 1-story 2x1-bay east wing gable roof. Photo 1 viewed.
MATCH: Chosen dd2b929d score39.4 dist0.6m 118.2m2, L-plan main+wing matching text; next 15.6m. Confident (nearest, plan convergence).
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 24.3deg.
No procedural generator; explicit dimensions from evidence above."""
import sys
from pathlib import Path
REF="83001144"; NAME="Crockett, John, House"; GERS="dd2b929d-451e-4222-8542-8d921d685c2e"
ANG=24.3; EAVE=6.2; TOTAL=8.9
WALL=[0.45, 0.36, 0.3, 1]; ROOF=[0.4, 0.38, 0.36, 1]; ACCENT=[0.9, 0.88, 0.82, 1]; TEXTURE="clapboard"
ANCHOR=(-70.899295043,43.040743986)
FOOTPRINTS=[{'gersId': 'dd2b929d-451e-4222-8542-8d921d685c2e', 'version': 4, 'outline': [[-70.8993718, 43.040684], [-70.8991808, 43.0407476], [-70.8992016, 43.0407809], [-70.8992526, 43.0407638], [-70.8992734, 43.0407971], [-70.8994133, 43.0407505], [-70.8993718, 43.040684]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000700000075fcbc4e8fb951c038bc2022358545403b4ca02d8cb951c0fcb1a43737854540b220de848cb951c096e6fb4e38854540f3f5c65a8db951c02bee89bf378545406aca04b28db951c0c522e1d6388545409945cdfc8fb951c0d865f84f3785454075fcbc4e8fb951c038bc202235854540",-70.899295043,43.040743986)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)

    s.walls(-8.5,4.0,-3.5,4.6,0,EAVE)  # main block, front v=-3.5
    s.roof_gable(-8.5,4.0,-3.5,4.6,EAVE,TOTAL,axis='u',over=0.3)
    s.walls(4.0,8.6,-3.5,0.6,0,3.4)  # east 1-story wing
    s.roof_gable(4.0,8.6,-3.5,0.6,3.4,5.0,axis='u',over=0.25)
#STAGE2
    F=((-8.5,-3.5),(4.0,-3.5))
    s.win(F,0.5,1.15,0.15,2.6,'door')
    for t in (0.12,0.31,0.69,0.88):
        s.win(F,t,0.9,1.25,2.95,'rect'); s.win(F,t,0.9,4.0,5.6,'rect')
    s.win(F,0.5,0.9,4.0,5.6,'rect')
    for seg in [((-8.5,4.6),(-8.5,-3.5)),((4.0,4.6),(4.0,0.6))]:
        for t in (0.3,0.7):
            s.win(seg,t,0.85,1.25,2.95,'rect'); s.win(seg,t,0.85,4.0,5.6,'rect')
    s.win(((4.0,-3.5),(8.6,-3.5)),0.35,0.85,1.1,2.5,'rect')
    s.win(((4.0,-3.5),(8.6,-3.5)),0.75,0.85,1.1,2.5,'rect')
    for t in (0.25,0.5,0.75): s.win(((4.0,4.6),(-8.5,4.6)),t,0.9,1.25,2.95,'rect')
#STAGE3
    s.chimney(-2.25,0.55,TOTAL-1.2,TOTAL+1.1,1.0,mat='accent')
    s.band(-8.5,4.0,-3.5,4.6,0,0.5,mat='accent',off=0.06)
    s.box(-3.15,-1.35,-3.8,-3.45,2.6,2.95,mat='trim')
    s.steps(F,0.5,w=1.8,top=0.3,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.2m/total 8.9m from nomination form, story count and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
