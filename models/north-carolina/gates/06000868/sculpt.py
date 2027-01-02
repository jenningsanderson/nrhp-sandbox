#!/usr/bin/env python3
"""Eure--Roberts House (06000868), 212 W. Main St., Gatesville.
Evidence: c.1850 large two-story side-gable frame dwelling, Queen Anne remodel c.1901: wraparound porch, bracketed cornice, shingled front gable; c.1850 smokehouse on property not modelled. NPS PDFs not digitized (placeholder); evidence from NC HPO-derived web text (Wikipedia/Gatesville history) cited in README. Colors inferred (white frame/grey roof), no photo viewed.
MATCH: Nearest candidate 17.7m, score 22.3, 234.2m2; article coordinates 36.40639,-76.75250 fall on this footprint centroid, converging with 212 W Main St. Second candidate 47m2 is smokehouse-scale, rejected as main house. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 15deg; rects/windows/features hand-specified below. No procedural generator."""
import math, sys
from pathlib import Path
REF="06000868"; NAME='Eure--Roberts House'; GERS="27287446-6941-43d7-8fd0-753ce99e6f2d"
ANG=15; EAVE=6.4; TOTAL=9.2
WALL=[0.93, 0.9, 0.82, 1]; ROOF=[0.35, 0.36, 0.38, 1]; ACCENT=[0.25, 0.3, 0.28, 1]; TEXTURE="wood"
ANCHOR=(-76.75254413,36.40663997)
FOOTPRINTS=[
 {'gersId': '27287446-6941-43d7-8fd0-753ce99e6f2d', 'version': 2, 'outline': [[-76.7524431, 36.4066173], [-76.7524848, 36.4067372], [-76.7525335, 36.4067263], [-76.7525258, 36.4067041], [-76.7526081, 36.4066856], [-76.7526042, 36.4066743], [-76.7526461, 36.4066649], [-76.7526089, 36.4065581], [-76.7525765, 36.4065654], [-76.7525727, 36.4065545], [-76.7524575, 36.4065804], [-76.7524684, 36.4066116], [-76.7524431, 36.4066173]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d00000074a61a07283053c071be22090c3442402daf01b6283053c08708eef60f3442403ee94482293053c028767e9b0f3442405c19f961293053c0165344e10e3442401a0d2abb2a3053c088e013460e3442404375ceaa2a3053c0d54f49e70d344240913d8c5a2b3053c02ff76e980d3442406d0b85be2a3053c042b687180a3442403ecf9f362a3053c0b357c4550a3442403297af262a3053c054c554fa0934424051888043283053c0e99898d30a34424080513871283053c04d1652d90b34424074a61a07283053c071be22090c344240",-76.75254413,36.40663997)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing (hand-specified rects from footprint plan)
    s.walls(-8,8,-6,6,0,6.4)
    s.roof_gable(-8,8,-6,6,6.4,9.2,axis='u',over=0.35)
    # Stage 2: openings / bay rhythm
    s.win(((-8,-6),(8,-6)),0.18,0.95,1.0,2.9,'rect')
    s.win(((-8,-6),(8,-6)),0.38,0.95,1.0,2.9,'rect')
    s.win(((-8,-6),(8,-6)),0.62,0.95,1.0,2.9,'rect')
    s.win(((-8,-6),(8,-6)),0.82,0.95,1.0,2.9,'rect')
    s.win(((-8,-6),(8,-6)),0.18,0.95,3.9,5.9,'rect')
    s.win(((-8,-6),(8,-6)),0.38,0.95,3.9,5.9,'rect')
    s.win(((-8,-6),(8,-6)),0.5,0.95,3.9,5.9,'rect')
    s.win(((-8,-6),(8,-6)),0.62,0.95,3.9,5.9,'rect')
    s.win(((-8,-6),(8,-6)),0.82,0.95,3.9,5.9,'rect')
    s.win(((-8,-6),(8,-6)),0.5,1.2,0.25,2.9,'door')
    s.win(((-8,6),(8,6)),0.25,0.95,1.0,2.9,'rect')
    s.win(((-8,6),(8,6)),0.5,0.95,1.0,2.9,'rect')
    s.win(((-8,6),(8,6)),0.75,0.95,1.0,2.9,'rect')
    s.win(((-8,6),(8,6)),0.25,0.95,3.9,5.9,'rect')
    s.win(((-8,6),(8,6)),0.5,0.95,3.9,5.9,'rect')
    s.win(((-8,6),(8,6)),0.75,0.95,3.9,5.9,'rect')
    s.win(((8,-6),(8,6)),0.3,0.9,1.0,2.9,'rect')
    s.win(((8,-6),(8,6)),0.7,0.9,1.0,2.9,'rect')
    s.win(((-8,-6),(-8,6)),0.3,0.9,3.9,5.9,'rect')
    s.win(((-8,-6),(-8,6)),0.7,0.9,3.9,5.9,'rect')
    s.win(((8,-6),(8,6)),0.3,0.9,3.9,5.9,'rect'); s.win(((8,-6),(8,6)),0.7,0.9,3.9,5.9,'rect')  # east upper row
    s.win(((-8,-6),(-8,6)),0.3,0.9,1.0,2.9,'rect'); s.win(((-8,-6),(-8,6)),0.7,0.9,1.0,2.9,'rect')  # west ground row
    # Stage 3: materials / documented features / refinement
    # Wraparound porch (front + east): deck, sloped roofs, turned posts with
    # capitals (none blocking the centre door), railing with entrance gap.
    s.box(-8.2,8.2,-8.4,-5.9,0,0.35,mat='trim'); s.box(8,10.4,-8.4,2.2,0,0.35,mat='trim')  # porch deck
    s.roof_shed_v(-8.2,8.2,-8.4,-5.9,3.05,3.5,over=0.1)  # sloped porch roof, front
    s.roof_shed_u(7.9,10.4,-8.4,2.2,3.5,3.05,over=0.1)  # sloped porch roof, east wrap
    for u in (-7.6,-5.7,-3.8,-1.9,1.9,3.8,5.7,7.6):
        s.column(u,-8.1,0.35,3.05,0.09); s.box(u-0.15,u+0.15,-8.25,-7.95,2.82,3.05,mat='trim')
    for v in (-7.6,-4.5,-1.5,1.6):
        s.column(10.1,v,0.35,3.05,0.09); s.box(9.95,10.25,v-0.15,v+0.15,2.82,3.05,mat='trim')
    s.rail(((-7.6,-8.1),(-1.3,-8.1)),0.35,1.15,n=18); s.rail(((1.3,-8.1),(7.6,-8.1)),0.35,1.15,n=18)
    s.rail(((7.6,-8.1),(10.1,-8.1)),0.35,1.15,n=8); s.rail(((10.1,-8.1),(10.1,1.9)),0.35,1.15,n=28)
    # Shingled front gable as a true cross-gable from the eave to the ridge.
    s.roof_gable(-2.2,2.2,-6.35,0,6.4,8.8,axis='v',over=0.15,gable='accent')
    s.win(((-2.2,-6.4),(2.2,-6.4)),0.5,0.8,6.9,8.0,'rect')  # gable attic window
    s.brackets(((-8,-6),(8,-6)),6.4,n=12)  # bracketed cornice
    s.chimney(-6,0,7.5,9.6,0.8); s.chimney(6,0,7.5,9.6,0.8)  # end chimneys, inferred
    s.steps(((-8,-8.2),(8,-8.2)),0.5,w=2.2,top=0.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Heights from documented stories + footprint/Overture height where present; inference flagged in README.",photo_credit="No NPS photo viewed (not digitized); see README evidence")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
