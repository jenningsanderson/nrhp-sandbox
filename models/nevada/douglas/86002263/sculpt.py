#!/usr/bin/env python3
"""Minden Butter Manufacturing Company (1617 Water St., Minden).
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache tranche2-1).
Minden Butter Co: red-brick masonry flat roof low parapet concrete cap molded cornice decorative brickwork, principal S elevation 2-story gable parapet, entries either side double brick pilasters molded cornice, 1/1 sash (plate glass c.1970 same openings), belt course; 2-story corrugated metal industrial rear attachment c.1970 not modelled as historic (Photo 1).
MATCH: score 54.0 name exact dist 11m BUT merged plant footprint 2378.9m2 132m long; masonry front block modelled near point, fit low. Duplicate add8987b also top for 86002266 (wrong point there) and 78001721 namesake. Chosen GERS add8987b-534b-4949-b58c-b1da0a4b4a95 v1, 2378.9 m2,
dist 11.0 m, score 54.0, sources ['OpenStreetMap'], evidence ['dist 11.0m', "name-sim 1.00 'Minden Butter Manufacturing Company'"].
Anchor = footprint ring vertex-mean (-119.76407219545455, 38.95564404090909), never NRHP point.
Frame u at 64 deg (footprint long axis), front -v. Heights eave 7.2 /
total 8.4 m from text/photos/Overture height None.
No procedural generator; explicit dimensions from evidence above. Unseen
elevations follow documented bay rhythm; sign lettering not modelled."""
import math, sys
from pathlib import Path
REF="86002263"; NAME="Minden Butter Manufacturing Company"; GERS="add8987b-534b-4949-b58c-b1da0a4b4a95"
ANG=64; EAVE=7.2; TOTAL=8.4
WALL=[0.64, 0.34, 0.26, 1]; ROOF=[0.42, 0.4, 0.38, 1]; ACCENT=[0.88, 0.82, 0.7, 1]; TEXTURE="brick"
ANCHOR=(-119.76407219545455, 38.95564404090909)
FOOTPRINTS=[
 {'gersId': 'add8987b-534b-4949-b58c-b1da0a4b4a95', 'version': 1, 'outline': [[-119.7642726, 38.9555096], [-119.7642664, 38.9555072], [-119.7644005, 38.9552933], [-119.7644084, 38.9552963], [-119.7644679, 38.9552014], [-119.764422, 38.955184], [-119.7644239, 38.955181], [-119.7642289, 38.955107], [-119.7638699, 38.9556795], [-119.7638739, 38.955681], [-119.7636919, 38.9559713], [-119.7636538, 38.9559568], [-119.7635205, 38.9561694], [-119.763637, 38.9562135], [-119.76388, 38.9558259], [-119.7639378, 38.9558478], [-119.7640031, 38.9558726], [-119.7640349, 38.9558846], [-119.7641064, 38.9557706], [-119.7640989, 38.9557677], [-119.76419, 38.9556224], [-119.7641996, 38.955626], [-119.7642726, 38.9555096]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000017000000a68e9fd7e9f05dc0cc8179234e7a4340a05b9ebde9f05dc0d88b570f4e7a4340f22213f0ebf05dc041cb040d477a434069b23511ecf05dc0b23e2f26477a4340e055c50aedf05dc0f50b1b0a447a4340f295404aecf05dc0ccd42478437a4340f8b13852ecf05dc05b61fa5e437a43401e0a5520e9f05dc0209738f2407a434086b9933ee3f05dc094fab2b4537a434026b15a4fe3f05dc04c3448c1537a434016aefd53e0f05dc012b57e445d7a4340d51d30b4dff05dc0c531dcca5c7a4340d6541685ddf05dc0cd3747c2637a4340ff40b96ddff05dc0313f3734657a43406284f068e3f05dc0bb95ca80587a434067cb5e5be4f05dc00e7a8038597a4340ba22426de5f05dc03d128a085a7a43402b20a3f2e5f05dc001e0336d5a7a434084aa871ee7f05dc039bde6b0567a4340369a12ffe6f05dc05d099398567a4340897b2c7de8f05dc09ba9b5d5517a4340716770a5e8f05dc0899ae8f3517a4340a68e9fd7e9f05dc0cc8179234e7a4340",-119.76407219545455,38.95564404090909)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage5: principal south elevation. FOOTPRINT PROBLEM retained:
    # duplicate/merged GERS vs 86002266/78001721 namesakes, anchor unverified.
    s.box(-32.93,-6.43,11.76,28.26,0,0.35,mat='trim')
    s.walls(-32.68,-6.68,12.01,28.01,0.35,7.20)
    s.box(-32.68,-6.68,12.01,28.01,7.20,7.55,mat='roof')  # flat roof, low parapet
    s.band(-32.68,-6.68,12.01,28.01,3.55,3.85,mat='trim',off=0.10)  # belt course
    s.band(-32.68,-6.68,12.01,28.01,6.75,7.20,mat='trim',off=0.13)  # molded cornice
    s.band(-32.68,-6.68,12.01,28.01,7.20,7.48,mat='trim',off=0.08)  # concrete parapet cap
    # 2-story gable parapet full width of principal elevation
    s.prism([(-32.68,11.85),(-6.68,11.85),(-6.68,12.45),(-32.68,12.45)],7.20,7.75,mat='wall',cap='trim')
    s.roof_gable(-32.68,-6.68,11.80,12.60,7.75,9.55,axis='v',over=0.12)
    for t in [0.16,0.84]: s.win(((-6.68,12.01),(-32.68,12.01)),t,1.8,0.35,3.15,'door')  # paired entries
    for t in [0.34,0.5,0.66]:
        s.win(((-6.68,12.01),(-32.68,12.01)),t,1.25,1.05,3.15,'rect')
        s.win(((-6.68,12.01),(-32.68,12.01)),t,1.25,4.25,6.25,'rect')
    for t in [0.16,0.84]: s.win(((-6.68,12.01),(-32.68,12.01)),t,1.25,4.25,6.25,'rect')
    for cx in [-29.6,-26.9,-12.5,-9.8,-32.68,-6.68]:  # double pilasters at entries + corners
        s.box(cx-0.30,cx+0.30,11.68,12.05,0.35,7.20,mat='trim')
        s.box(cx-0.42,cx+0.42,11.62,12.05,6.75,7.20,mat='trim')  # pilaster capital/cornice
    for t in [0.3,0.7]:
        s.win(((-32.68,12.01),(-32.68,28.01)),t,1.15,1.05,3.15,'rect')
        s.win(((-6.68,28.01),(-6.68,12.01)),t,1.15,1.05,3.15,'rect')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.2/total 8.4 m from Section 7/photos; Overture height None. Match: score 54.0 name exact dist 11m BUT merged plant footprint 2378.9m2 132m long; masonry front block modelled near point, fit low. Duplicate add8987b also top for 86002266 (wrong poin",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
