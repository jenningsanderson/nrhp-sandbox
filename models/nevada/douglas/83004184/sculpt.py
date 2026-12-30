#!/usr/bin/env python3
"""Carson Valley Improvement Club Hall (1606 Esmeralda Ave., Minden).
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache tranche2-1).
1912 CVIC Hall 2-story brick vernacular Classical Revival, rectangular 50x105ft, low-pitch hip roof, semi-elliptical arched double-door entry fan tympanum central symmetric facade, parapet cornice rowlock brick, herringbone brick 2nd story, double-hung sash (Photo 1).
MATCH: score 38.5 at 1.5m BUT merged block footprint 1585m2; 50x105ft hall modelled near NRHP point, fit low. Duplicate candidate fe9d22a3 also listed for 00000338 (rejected there). Chosen GERS fe9d22a3-2de2-492d-8e6e-d18d8609a3bb v1, 1585.0 m2,
dist 1.5 m, score 38.5, sources ['OpenStreetMap'], evidence ['dist 1.5m'].
Anchor = footprint ring vertex-mean (-119.76417601666667, 38.95319366666667), never NRHP point.
Frame u at 156 deg (footprint long axis), front -v. Heights eave 8.2 /
total 9.6 m from text/photos/Overture height None.
No procedural generator; explicit dimensions from evidence above. Unseen
elevations follow documented bay rhythm; sign lettering not modelled."""
import math, sys
from pathlib import Path
REF="83004184"; NAME="Carson Valley Improvement Club Hall"; GERS="fe9d22a3-2de2-492d-8e6e-d18d8609a3bb"
ANG=156; EAVE=8.2; TOTAL=9.6
WALL=[0.64, 0.34, 0.26, 1]; ROOF=[0.36, 0.32, 0.29, 1]; ACCENT=[0.88, 0.8, 0.68, 1]; TEXTURE="brick"
ANCHOR=(-119.76417601666667, 38.95319366666667)
FOOTPRINTS=[
 {'gersId': 'fe9d22a3-2de2-492d-8e6e-d18d8609a3bb', 'version': 1, 'outline': [[-119.7638491, 38.9532509], [-119.7644176, 38.9534536], [-119.7645763, 38.9531844], [-119.7641661, 38.9530381], [-119.7641026, 38.9531457], [-119.7639444, 38.9530893], [-119.7638491, 38.9532509]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000070000000fe555e7e2f05dc0f8302020047a4340281fcc37ecf05dc072207fc40a7a4340fdf26ed1eef05dc0588748f2017a43408f0dee18e8f05dc0c6ab0727fd7943407872970ee7f05dc059e9a4ad007a4340977d0d77e4f05dc072d586d4fe7943400fe555e7e2f05dc0f8302020047a4340",-119.76417601666667,38.95319366666667)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage5: arched entry centred/readable; hip above parapet. Text 50x105 ft
    # = 15.2x32.0 m matches model long axis u. FOOTPRINT PROBLEM retained:
    # merged 1,585 m2 block footprint, placement near NRHP point only.
    s.box(16.29,48.79,-7.15,8.55,0,0.35,mat='trim')
    s.walls(16.54,48.54,-6.90,8.30,0.35,8.20)
    s.roof_hip(16.54,48.54,-6.90,8.30,8.55,9.85,5.2,over=0.35)  # low hip above parapet
    s.band(16.54,48.54,-6.90,8.30,8.20,8.62,mat='wall',off=0.06)  # parapet
    s.band(16.54,48.54,-6.90,8.30,8.62,8.82,mat='trim',off=0.11)  # rowlock cornice cap
    s.band(16.54,48.54,-6.90,8.30,5.85,6.55,mat='accent',off=0.035)  # herringbone 2nd-storey cue band
    for t in [0.09,0.23,0.37,0.63,0.77,0.91]:  # symmetric bays, centre left to entry
        s.win(((48.54,-6.90),(16.54,-6.90)),t,1.2,1.05,3.35,'rect')
        s.win(((48.54,-6.90),(16.54,-6.90)),t,1.2,4.75,7.05,'rect')
    for t in [0.25,0.75]:
        s.win(((16.54,-6.90),(16.54,8.30)),t,1.15,1.05,3.35,'rect')
        s.win(((48.54,8.30),(48.54,-6.90)),t,1.15,1.05,3.35,'rect')
        s.win(((16.54,8.30),(48.54,8.30)),t,1.15,4.75,7.05,'rect')
    s.win(((48.54,-6.90),(16.54,-6.90)),0.5,3.1,0.35,4.45,'arch')  # semi-elliptical arched entry
    s.win(((48.54,-7.05),(16.54,-7.05)),0.5,1.15,4.55,5.55,'disc')  # fan tympanum
    for u in [30.55,34.55]: s.box(u-0.22,u+0.22,-7.18,-6.90,0.35,4.60,mat='trim')  # entry surround pilasters
    s.steps(((48.54,-6.90),(16.54,-6.90)),0.5,w=3.6,top=0.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.2/total 9.6 m from Section 7/photos; Overture height None. Match: score 38.5 at 1.5m BUT merged block footprint 1585m2; 50x105ft hall modelled near NRHP point, fit low. Duplicate candidate fe9d22a3 also listed for 00000338 (rejected there)",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
