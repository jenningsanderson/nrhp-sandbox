#!/usr/bin/env python3
"""New Ipswich Town Hall (84000555), Main St., New Ipswich.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (text+photos). 1817/1869 tall clapboard 1.5-story hall 36x61ft, split-granite foundation, asphalt gable roof, east gable facade to Main St: central six-panel door with pilasters/entablature, two tall 12/12 windows, wide corner pilasters, full entablature + raking cornice triangular tympanum, arched 24-light gable window; each side three tall 12/12 windows, corner pilasters/entablature returns; rear blank; single-flue chimney south slope near front. Photo 1 (east+south) viewed.
MATCH: Chosen 1917aa8a v2 score61.7 dist3.3 area231.5 named New Ipswich Town Hall, facade color white/gabled in Overture. Rejected 79337f4b Congregational Church 55m and 02e57a79 32m. Identity: confident: name-sim 1.00 'New Ipswich Town Hall', score 61.7, dist 3.3m, 18.6m depth = 61ft nomination. Anchor = primary footprint ring vertex-mean, never NRHP point.
Frame: u at -76.3deg from east. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="84000555"; NAME='New Ipswich Town Hall'; GERS="1917aa8a-d302-411e-92f3-ae7eb6291e5d"
ANG=-76.3; EAVE=6.4; TOTAL=9.8; W=11.8; D=18.6
WALL=[0.95, 0.94, 0.9, 1]; ROOF=[0.3, 0.3, 0.32, 1]; ACCENT=[0.18, 0.18, 0.2, 1]; TEXTURE="clapboard"
ANCHOR=(-71.854155100,42.748276925)
FOOTPRINTS=[
 {'gersId': '1917aa8a-d302-411e-92f3-ae7eb6291e5d', 'version': 2, 'outline': [[-71.8542474, 42.7482016], [-71.8540258, 42.7482415], [-71.8540628, 42.7483522], [-71.8542844, 42.7483124], [-71.8542474, 42.7482016]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000005b6c49fdabf651c04e68ed11c55f45402d3cd45ba8f651c04701a260c65f4540bbae04f7a8f651c0e0714001ca5f4540e9de7998acf651c07c9862b3c85f45405b6c49fdabf651c04e68ed11c55f4540",-71.854155100,42.748276925)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-5.9,5.9,-9.3,9.3,0,6.4)
    s.roof_gable(-5.9,5.9,-9.3,9.3,6.4,9.8,axis='v',over=0.45)
    # Openings/features
    F=((-5.9,9.3),(5.9,9.3)); Bk=((5.9,-9.3),(-5.9,-9.3)); Lf=((-5.9,-9.3),(-5.9,9.3)); Rt=((5.9,9.3),(5.9,-9.3))
    s.win(F,0.5,1.25,0.15,3.1,'door')
    for u in (-3.7,3.7): s.win(F,(u+5.9)/11.8,1.15,1.0,5.7,'rect')  # tall 12/12 stair windows
    s.win(F,0.5,1.15,7.0,9.0,'arch')  # arched gable window
    for seg in (Lf,Rt):
        for t in (0.24,0.5,0.76): s.win(seg,t,1.15,1.15,5.7,'rect')  # three tall side windows; rear blank
    # Refinement
    s.band(-5.9,5.9,-9.3,9.3,0,0.5,mat='trim',off=0.08)
    s.band(-5.9,5.9,-9.3,9.3,5.95,6.4,mat='trim',off=0.13)  # entablature
    for u in (-5.55,5.55): s.box(u-0.32,u+0.32,9.05,9.38,0,6.4,mat='trim')  # facade corner pilasters
    for u in (-1.05,1.05): s.box(u-0.18,u+0.18,9.08,9.38,0,3.35,mat='trim')  # door pilasters
    s.box(-1.35,1.35,9.05,9.42,3.2,3.5,mat='trim')
    s.chimney(2.2,6.8,7.6,10.5,w=0.75,mat='accent')  # south slope near front
    s.steps(((-5.9,9.3),(5.9,9.3)),0.5,w=2.0,top=0.3,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.4m/total 9.8m from nomination stories/dimensions + photo proportion; Overture height 6.623298168182373 checked, not copied.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
