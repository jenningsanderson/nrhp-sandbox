#!/usr/bin/env python3
"""Old St. Paul's Methodist Episcopal Church (High St., Odessa).
Evidence: Text Sec.7: two-story 45x65 ft brick Greek Revival (Samuel Sloan), smooth pressed-brick facade, 3x4 bay rectangular form with apse, low-pitched gable roof with full pedimented returns, trabeated doors/windows, elongated windows north/east/west, leaded/stained casements. Photo p.1 viewed: pedimented front, pilasters, central trabeated door with entablature, tall diamond-leaded windows over panels.
MATCH: Top candidate chosen: exact name, score 50, 74.7 m from NRHP point (point offset), 283.4 m2; footprint 19.3x14.4 m matches nomination 65x45 ft. Newer Saint Paul's UMC 144 m away rejected. Identity confident.
Frame u at 52.5 deg from east (re-derived stage 5 from footprint ring long sides, 52.52/52.53 deg; front/apse on u axis inside 19.4x14.5 m ring); anchor = footprint ring vertex-mean, never
the NRHP point. No procedural generator; explicit dimensions from evidence."""
import math, sys
from pathlib import Path
REF="82002353"; NAME="Old St. Paul's Methodist Episcopal Church"; GERS="7d925411-6325-438f-96a9-f7e32420e3b8"
ANG=52.5; EAVE=8.0; TOTAL=10.4
WALL=[0.52, 0.31, 0.25, 1]; ROOF=[0.16, 0.17, 0.19, 1]; ACCENT=[0.82, 0.8, 0.72, 1]; TEXTURE="brick"
ANCHOR=(-75.66049675, 39.457411525)
FOOTPRINTS=[
 {'gersId': '7d925411-6325-438f-96a9-f7e32420e3b8', 'version': 2, 'outline': [[-75.6604957, 39.4575203], [-75.6606327, 39.4573814], [-75.6604982, 39.4573023], [-75.6603604, 39.4574421], [-75.6604957, 39.4575203]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000500000083a9c18f45ea52c0c8e0720690ba4340c34a60ce47ea52c03c6645798bba434048043e9a45ea52c05b71bbe188ba4340b464445843ea52c023a875768dba434083a9c18f45ea52c0c8e0720690ba4340",-75.66049675,39.457411525)
T,_th=uv_transform(ANG)

def massing(s):
    s.walls(-8.15,9.55,-7.15,7.15,0,8.0)  # front at u+ (NE, High St), inside ring u -9.7..9.7, v -7.25..7.25
    s.roof_gable(-8.15,9.55,-7.15,7.15,8.0,10.4,axis="u",over=0.3)  # low-pitched pediment per photo
    s.box(-9.65,-8.15,-3.2,3.2,0,6.4,mat='wall')  # apse end, inside footprint rear (SW)
    s.roof_hip(-9.65,-8.15,-3.2,3.2,6.4,8.2,inset=0.7,over=0.1)
def openings(s):
    s.win(((9.55,-7.15),(9.55,7.15)),0.5,1.9,0.1,4.4,"door")  # pale door (accent) per photo
    for v in (-4.6,4.6): s.win(((9.55,v-0.6),(9.55,v+0.6)),0.5,1.25,2.6,6.9,mat='roof')  # dark leaded glass
    for u in (-5.9,-1.7,2.5,6.7):
        s.win(((u-0.6,-7.15),(u+0.6,-7.15)),0.5,1.25,2.4,6.9,mat='roof')
        s.win(((u+0.6,7.15),(u-0.6,7.15)),0.5,1.25,2.4,6.9,mat='roof')
    s.win(((-9.65,3.2),(-9.65,-3.2)),0.5,1.2,2.6,6.2,mat='roof')
def refine(s):
    for v in (-6.6,-2.3,2.3,6.6): s.box(9.5,9.82,v-0.5,v+0.5,0,8.0,mat='wall')  # front pilasters
    for v in (-4.6,4.6): s.box(9.55,9.73,v-0.65,v+0.65,0.55,2.45,mat='trim')  # pale panels below front windows (photo)
    s.band(-8.15,9.55,-7.15,7.15,7.55,8.05,mat='trim',off=0.13)  # entablature/pediment return
    s.box(9.5,10.05,-1.7,1.7,4.5,5.15,mat='trim')  # door entablature
    s.steps(((9.55,-7.15),(9.55,7.15)),0.5,w=2.6,top=0.5,n=3)
    # no chimney: none in nomination photos/text (stage-5 removal)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Heights from nomination stories + photo proportions; see README.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
