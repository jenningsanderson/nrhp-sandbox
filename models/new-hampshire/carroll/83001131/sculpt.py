#!/usr/bin/env python3
"""Hansen's Annex (83001131), Main St., Center Sandwich.
Evidence read/viewed: NPS nomination Section 7 (OCR text) + Photos PDF page 1 rendered/viewed. Two-story framed dwelling, fieldstone foundation, clapboard, gable roof, central chimney, facade NE to Main St three bays, central doorway with sidelights between antae under flat entablature, flanking 6/6 windows with blinds, three smaller second-floor windows, one room deep, each end one window per floor, gable louvers, NW doorway to main house and one-story gable wing (2 windows NW, 3 SE), modern vestibule and one-car garage NW. Photo 1 viewed: white 3-bay facade, dark shutters, central chimney, garage right.
MATCH: assumptive identity_held: REJECTED top fc9ce9ce named Federated Church (church class) ; chosen unnamed d5a6a818 420m2 at 22.8m (<=25m) is merged annex+main house+wing+garage complex, annex modelled at SE/front portion, rest subordinate. Chosen d5a6a818-e8ed-445b-bbb0-7716c621b494 v2 score 17.2 dist 22.8m area 420m2 sources ['OpenStreetMap', 'Microsoft ML Buildings']. Anchor = footprint ring vertex-mean, never NRHP point [-71.43870326099994, 43.80722587300005].
Frame: u at -38.3deg, front toward +v unless noted in build comments.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="83001131"; NAME="Hansen's Annex"; GERS="d5a6a818-e8ed-445b-bbb0-7716c621b494"
ANG=-38.3; EAVE=5.6; TOTAL=8.2
WALL=[0.93, 0.92, 0.87, 1]; ROOF=[0.32, 0.3, 0.3, 1]; ACCENT=[0.16, 0.2, 0.18, 1]; TEXTURE="clapboard"
ANCHOR=(-71.43848866249999,43.807017762499996)
FOOTPRINTS=[
 {'gersId': 'd5a6a818-e8ed-445b-bbb0-7716c621b494', 'version': 2, 'outline': [[-71.4387169, 43.8069431], [-71.4386008, 43.8068764], [-71.4384006, 43.8070579], [-71.4383154, 43.8070089], [-71.4382298, 43.8070865], [-71.4383915, 43.8071793], [-71.4386073, 43.8069836], [-71.438647, 43.8070064], [-71.4387169, 43.8069431]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000f66c0cf013dc51c0ce1d58e949e74540f7ff160912dc51c005f5d2b947e74540fee263c10edc51c03d3d5bac4de745405215095c0ddc51c05c8a50114ce745407dc800f50bdc51c08445459c4ee745400ad6389b0edc51c00cc1bba651e745405c525a2412dc51c04534153d4be7454044dfddca12dc51c0d3d457fc4be74540f66c0cf013dc51c0ce1d58e949e74540",-71.43848866249999,43.807017762499996)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)

    # Stage 1: annex u 1.6..11.6 v 12.9..18.9 (front +v NE); merged attached
    # masses behind/NW modelled subordinate (main house/wing/garage in footprint).
    s.walls(1.6,11.6,12.9,18.9,0,5.6); s.roof_gable(1.6,11.6,12.9,18.9,5.6,8.2,axis="u",over=0.35)
    # Stage-5: merged main-house/wing/garage masses subordinated -- lowered,
    # narrowed and in muted roof material so the 3-bay annex (white, full
    # 2-story height, front) is unmistakably the modelled building. The
    # footprint extent is still hinted, not modelled at house scale.
    s.walls(-2.0,11.6,7.9,12.9,0,3.1,mat='roof'); s.roof_gable(-2.0,11.6,7.9,12.9,3.1,4.5,axis="u",over=0.25)
    s.walls(-1.5,2.8,-8.0,7.9,0,2.9,mat='roof'); s.roof_gable(-1.5,2.8,-8.0,7.9,2.9,4.2,axis="v",over=0.25)
    s.walls(-8.0,-1.5,-16.5,-8.0,0,2.6,mat='roof'); s.roof_gable(-8.0,-1.5,-16.5,-8.0,2.6,3.9,axis="v",over=0.25)
    # STAGE2 openings/features
    F=((1.6,18.9),(11.6,18.9))
    s.win(F,0.5,1.25,0.25,2.75,'door')
    for t in (0.2,0.8): s.win(F,t,1.05,0.95,2.75); 
    for t in (0.2,0.5,0.8): s.win(F,t,1.0,3.55,5.15)
    s.win(((11.6,12.9),(11.6,18.9)),0.5,1.0,0.95,2.7); s.win(((11.6,12.9),(11.6,18.9)),0.5,1.0,3.55,5.1)
    s.win(((1.6,18.9),(1.6,12.9)),0.5,1.0,0.95,2.7); s.win(((1.6,18.9),(1.6,12.9)),0.5,1.0,3.55,5.1)
    for t in (0.25,0.5,0.75): s.win(((2.8,-8.0),(2.8,7.9)),t,0.85,0.9,2.4)
    s.win(((-8.0,-16.5),(-1.5,-16.5)),0.5,2.4,0.15,2.3,'door')  # garage door, subordinate merged mass
    # STAGE3 refinement: shutters, entablature, chimney, foundation band, steps
    for u in (3.6,9.6):
        for h0,h1 in ((0.95,2.75),(3.55,5.15)):
            s.box(u-0.95,u-0.58,18.9,19.02,h0,h1,mat='accent'); s.box(u+0.58,u+0.95,18.9,19.02,h0,h1,mat='accent')
    s.box(5.35,7.85,18.9,19.12,2.8,3.25,mat='trim')
    s.box(5.25,5.5,18.9,19.08,0.2,2.8,mat='trim'); s.box(7.7,7.95,18.9,19.08,0.2,2.8,mat='trim')
    s.chimney(6.6,15.9,6.8,9.3,w=1.15,mat='accent')
    s.band(1.6,11.6,12.9,18.9,0,0.55,mat='accent',off=0.07)
    s.band(1.6,11.6,12.9,18.9,5.25,5.6,mat='trim',off=0.1)
    # annex identity strengthened: gable louvers, corner pilasters, transom
    for seg in (((11.6,12.9),(11.6,18.9)),((1.6,18.9),(1.6,12.9))):
        s.win(seg,0.5,0.55,5.95,6.85,mat='trim')
    for u in (1.75,11.15): s.box(u,u+0.3,18.9,19.04,0.3,5.3,mat='trim')
    s.win(F,0.5,1.25,2.82,3.2,mat='trim')
    s.steps(F,0.5,w=1.9,top=0.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.6m/total 8.2m from nomination form, stated dimensions where given, and photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
