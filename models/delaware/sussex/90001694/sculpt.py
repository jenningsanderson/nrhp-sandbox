#!/usr/bin/env python3
"""Hearn Potato House (.6 mi. N of jct. of DE 74 and DE 62, Laurel).
Evidence: NPS Text Sec.7 + Photos p.1 viewed. 'one and one half story, gable fronted, balloon frame structure resting on a brick foundation and built circa 1900...measures 18 feet 3 inches by 28 feet 3 inches...Fenestration is original, and consists of first floor loading door on the front elevation and second floor loading doors on front and rear gable elevations. Doors retain their interior sliding, and exterior hinged doors. Braces for a second floor loading platform may still be seen on the front elevation. North lateral side...centered, second floor loading door, above a six over six light window. South lateral side has extensive fenestration including center hinged loading doors on first and second floor levels each flanked by six over six light windows...exterior vertical weatherboards...roof is of original wood shingles...interior brick chimney...in the southeast corner...approximately three feet from the front gable wall.' Photo: dark vertical-board walls, steep wood-shingle gable, small chimney near front ridge.
MATCH: Top candidate chosen: score 50.8, dist 14.2 m, area 59.1 m2, exact name 'Hearn Potato House', agricultural/farm_auxiliary, 9.1x6.5 m rectangle vs documented 8.61x5.56 m (47.9 m2) - footprint somewhat wide, likely eave/ML dilation. Identity confident by exact name + size. Front gable end (SW, u=-4.6) inferred; farm complex buildings not modelled.
Frame u at 30 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="90001694"; NAME="Hearn Potato House"; GERS="39ee55fd-b730-47f7-be94-330e6f8b1d33"
ANG=30; EAVE=3.9; TOTAL=6.4
WALL=[0.32, 0.24, 0.17, 1]; ROOF=[0.42, 0.36, 0.3, 1]; ACCENT=[0.18, 0.15, 0.12, 1]; TEXTURE="clapboard"
ANCHOR=(-75.4595979, 38.585656775000004)
FOOTPRINTS=[
 {'gersId': '39ee55fd-b730-47f7-be94-330e6f8b1d33', 'version': 1, 'outline': [[-75.4595716, 38.5857029], [-75.4596622, 38.5856615], [-75.4596242, 38.5856107], [-75.4595336, 38.585652], [-75.4595716, 38.5857029]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000005000000e80a009f69dd52c010560850f84a4340460d011b6bdd52c05e83bef4f64a4340cfdc9e7b6add52c005589a4af54a434071da9dff68dd52c0236b0da5f64a4340e80a009f69dd52c010560850f84a4340",-75.4595979,38.585656775000004)
T,_th=uv_transform(ANG)

def massing(s):
    # stage-5: documented 18'3"x28'3" = 5.56x8.61m, centred on anchor (footprint 9.2x6.6
    # was ML/eave dilation); narrower span lets eave rise to 3.9 at the same steep pitch,
    # so lateral upper loading doors are full doors, not slots clipped at the eave.
    s.prism([(-4.4,-2.88),(4.4,-2.88),(4.4,2.88),(-4.4,2.88)],0,0.3,mat='trim',cap='trim')  # brick foundation plinth
    s.walls(-4.3,4.3,-2.78,2.78,0,3.9)  # 1.5-story gable-fronted block (front u=-4.3)
    s.roof_gable(-4.3,4.3,-2.78,2.78,3.9,6.4,axis="u",over=0.35)  # steep wood-shingle roof
def openings(s):
    F=((-4.3,-2.78),(-4.3,2.78)); R=((4.3,2.78),(4.3,-2.78))
    s.win(F,0.5,1.5,0.3,2.4,"door")  # first-floor front loading door
    s.win(F,0.5,1.4,4.0,5.7,"door")  # second-floor front gable loading door
    s.win(R,0.5,1.4,4.0,5.7,"door")  # second-floor rear gable loading door
    # south lateral side (v=-2.78): centre loading doors both levels flanked by 6/6 windows;
    # regular full-height sash, upper door 2.35..3.8 clear of the 3.9 eave (stage-5)
    s.win(((-0.8,-2.78),(0.8,-2.78)),0.5,1.5,0.3,2.3,"door")
    s.win(((-0.8,-2.78),(0.8,-2.78)),0.5,1.4,2.35,3.8,"door")
    for u in (-3.0,2.2):
        s.win(((u,-2.78),(u+1.4,-2.78)),0.5,0.95,0.8,2.2)
        s.win(((u,-2.78),(u+1.4,-2.78)),0.5,0.95,2.25,3.6)
    # north lateral side (v=2.78): centred second-floor loading door above 6/6 window, Photo north
    s.win(((-0.8,2.78),(0.8,2.78)),0.5,1.4,2.35,3.8,"door")
    s.win(((-0.7,2.78),(0.7,2.78)),0.5,0.95,0.8,2.2)
def refine(s):
    s.chimney(-3.4,-1.4,5.0,6.75,0.6,mat='accent')  # interior brick chimney near front (SE corner), Photo p.1
    for v in (-1.1,1.1): s.box(-4.85,-4.3,v-0.09,v+0.09,3.72,3.92,mat='accent')  # loading-platform braces, front
    s.box(-4.9,-4.25,-1.3,1.3,3.9,4.02,mat='accent')  # remnant second-floor loading platform ledge
    s.band(-4.3,4.3,-2.78,2.78,3.68,3.9,mat='accent',off=0.06)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.9 m (stage-5, documented 5.56m width) / ridge 6.4 m from 1.5-story steep gable in Photo p.1 and 18'3 width; no Overture height.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
