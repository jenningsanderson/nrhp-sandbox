#!/usr/bin/env python3
"""Moultonborough Town House (89002057), NH 25, .3 mi. SW of NH 109, Moultonborough.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (text+photos).
Tall 1-story gable town house, SE gable front to Route 25, 40ft long x36ft wide x10ft studding (1830s spec in text), clapboard cornerboards, asphalt gable box cornice returns, 3-bay front center double doors, 2/2 windows (2 front +2 gable, 4 SW side, 3 NE side + side door), rear NW small shed restroom + concrete-block exterior chimney, signs/honor roll. Photo 1 viewed.
MATCH: REJECTED top 87bc0370 70m2 9x7.8m: too small vs 40x36ft, is smaller schoolhouse NE in photo. REJECTED d5ee63e8 383.8m2 named Historical Society: merged multi-building complex N. Chosen ee57f047 score26.6 dist13.4m 151.2m2 12.6x11.9m rectangle matching 40x36ft; assumptive identity_held.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 51.7deg, v depth/rear as noted in build.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="89002057"; NAME="Moultonborough Town House"; GERS="ee57f047-afde-488f-88ab-9dae96e866c9"
ANG=51.7; EAVE=4.6; TOTAL=8.2
WALL=[0.94, 0.92, 0.88, 1]; ROOF=[0.3, 0.29, 0.28, 1]; ACCENT=[0.35, 0.3, 0.26, 1]; TEXTURE="clapboard"
ANCHOR=(-71.3999719,43.7521432)
FOOTPRINTS=[
 {'gersId': 'ee57f047-afde-488f-88ab-9dae96e866c9', 'version': 1, 'outline': [[-71.399988, 43.7522207], [-71.40008, 43.7521359], [-71.3999558, 43.7520656], [-71.3998639, 43.7521504], [-71.399988, 43.7522207]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000b7b2446799d951c0e7ef94c448e0454028f224e99ad951c0e2523afd45e045401d3636e098d951c02b3982af43e045407756c15e97d951c02fd6dc7646e04540b7b2446799d951c0e7ef94c448e04540",-71.3999719,43.7521432)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1 massing / Stage 2 openings / Stage 3 refinement (final script folds all)
    s.walls(-6.0,6.0,-6.3,6.3,0,4.6); s.roof_gable(-6.0,6.0,-6.3,6.3,4.6,8.2,axis='v',over=0.35)
    s.walls(-2.6,1.4,6.3,8.3,0.7,3.3); s.roof_shed_v(-2.6,1.4,6.3,8.3,3.9,3.1,over=0.2)
    s.band(-6.0,6.0,-6.3,6.3,0,0.8,mat='accent',off=0.05)
    # Openings/features
    F=((-6.0,-6.3),(6.0,-6.3))
    for t in (0.18,0.82): s.win(F,t,0.95,1.5,3.6); s.win(F,t,0.85,5.2,7.0)
    s.win(F,0.5,1.6,0.8,3.7,'door')
    SW=((-6.0,6.3),(-6.0,-6.3)); NE=((6.0,-6.3),(6.0,6.3))
    for t in (0.16,0.38,0.62,0.84): s.win(SW,t,0.9,1.5,3.6)
    for t in (0.18,0.42,0.86): s.win(NE,t,0.9,1.5,3.6)
    s.win(NE,0.64,1.0,0.8,3.5,'door')
    Bk=((6.0,6.3),(-6.0,6.3))
    for t in (0.68,0.8,0.9): s.win(Bk,t,0.55,2.4,3.4)
    # Materials/refinement
    s.box(2.2,3.4,6.3,7.1,0,7.6,mat='trim')
    s.box(-2.4,2.4,-6.48,-6.3,4.05,4.45,mat='accent'); s.box(-1.8,1.8,-6.48,-6.3,4.65,4.95,mat='trim')
    s.box(3.4,4.6,-6.48,-6.3,1.6,3.4,mat='accent')
    s.steps(F,0.5,w=3.0,top=0.8,n=3); s.steps(NE,0.64,w=2.0,top=0.8,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.6m (10ft stud+foundation)/ridge 8.2m from spec + photo.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
