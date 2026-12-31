#!/usr/bin/env python3
"""First Church of Christ, Scientist (501 Riverside Dr., Reno).
Evidence: Two-story Neoclassical Revival church irregular cross plan single-story side/rear extensions raised landscape, light gray stucco (orig pale yellow/white), composition shingle roof, twin curving balustrades raised terrace, entry portico central third front transept four slender columns pilasters three double doors, pediment dentils sunburst fanlight, tri-part nave windows (Section 7; photo front portico).
MATCH: ACCEPT top: score 90, point-in, 990 m2.
Frame u at 28 deg from east (facade-parallel), v 90 deg CCW, front -v;
anchor = footprint ring vertex-mean, never the NRHP point.
No procedural generator; explicit dimensions from evidence above.
Stage 5 fix (1 massing, 2 openings/features, 3 materials candidate, 4 judge gate, 5 fix)."""
import math, sys
from pathlib import Path
REF="99000939"; NAME="First Church of Christ, Scientist"; GERS="f96d9e2a-7888-40d6-9067-ce3eeeaba1b0"
ANG=28; EAVE=8.6; TOTAL=12.2
WALL=[0.92, 0.88, 0.78, 1]; ROOF=[0.3, 0.28, 0.26, 1]; ACCENT=[0.95, 0.94, 0.9, 1]; TEXTURE="stucco"
ANCHOR=(-119.81977311428571, 39.52400575238095)
FOOTPRINTS=[
 {'gersId': 'f96d9e2a-7888-40d6-9067-ce3eeeaba1b0', 'version': 3, 'outline': [[-119.819686, 39.5242169], [-119.8199787, 39.5241643], [-119.8199546, 39.5240847], [-119.8199606, 39.5240836], [-119.8199538, 39.5240611], [-119.8199613, 39.5240597], [-119.8199257, 39.5239423], [-119.8199123, 39.5239447], [-119.8198828, 39.523847], [-119.8198178, 39.5238587], [-119.819765, 39.5238682], [-119.8197581, 39.5238452], [-119.8196163, 39.5238707], [-119.8196233, 39.5238937], [-119.8195844, 39.5239007], [-119.8196121, 39.5239922], [-119.8196288, 39.5239892], [-119.819658, 39.5240858], [-119.8196327, 39.5240903], [-119.8196544, 39.5241622], [-119.8196687, 39.5241596], [-119.819686, 39.5242169]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000160000004dbf44bc75f45dc058c1148a19c34340a9faf0877af45dc0891dd7d017c343401bcddb227af45dc0c06a1b3515c343408c40063c7af45dc05a2fe12b15c34340c7ce801f7af45dc08acd226f14c3434015dff53e7af45dc06753646314c3434098a9a4a979f45dc0dabe918a10c34340a485707179f45dc0ceb4b39e10c343406323b5f578f45dc0ca8d226b0dc343406feb13e577f45dc0cf1c48cd0dc34340f3599e0777f45dc00b35f91c0ec343406488adea76f45dc05215095c0dc3434030f1ec9774f45dc094eaf1310ec34340892249b574f45dc04c0ae2f20ec34340f493201274f45dc0fe6c9a2d0fc34340fa394f8674f45dc0f72d292d12c3434006b75acc74f45dc086bafe1312c34340e8f9d34675f45dc025a6553e15c34340dc4eb6dc74f45dc04e53156415c343407181ba3775f45dc0536639bf17c343408203b57375f45dc035f169a917c343404dbf44bc75f45dc058c1148a19c34340",-119.81977311428571,39.52400575238095)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)
    s.box(-9.59,10.60,-9.81,14.07,0,0.45,mat='trim')  # foundation/plinth
    s.walls(-9.44,10.44,-9.66,13.92,0.45,8.6)  # main block rooted in footprint
    s.roof_gable(-9.44,10.44,-9.66,13.92,8.6,12.2,axis='v',over=0.4)
    W((-9.44,-9.66),(10.44,-9.66),[0.12, 0.31, 0.5, 0.69, 0.88],0.99,0.90,3.79,'rect')  # front floor 1
    W((10.44,13.92),(-9.44,13.92),[0.12, 0.373, 0.627, 0.88],0.95,0.90,3.79,'rect')  # rear floor 1 (documented rhythm)
    W((10.44,-9.66),(10.44,13.92),[0.12, 0.373, 0.627, 0.88],0.95,0.90,3.79,'rect')  # side E floor 1
    W((-9.44,13.92),(-9.44,-9.66),[0.12, 0.373, 0.627, 0.88],0.95,0.90,3.79,'rect')  # side W floor 1
    W((-9.44,-9.66),(10.44,-9.66),[0.12, 0.31, 0.5, 0.69, 0.88],0.99,5.67,7.87,'rect')  # front floor 2
    W((10.44,13.92),(-9.44,13.92),[0.12, 0.373, 0.627, 0.88],0.95,5.67,7.87,'rect')  # rear floor 2 (documented rhythm)
    W((10.44,-9.66),(10.44,13.92),[0.12, 0.373, 0.627, 0.88],0.95,5.67,7.87,'rect')  # side E floor 2
    W((-9.44,13.92),(-9.44,-9.66),[0.12, 0.373, 0.627, 0.88],0.95,5.67,7.87,'rect')  # side W floor 2
    W((-9.44,-9.66),(10.44,-9.66),[0.5],1.12,0.45,3.10,'door')  # main entrance front centre
    s.column(-3.47,-11.17,0.45,8.10,r=0.31)  # portico column 1/4
    s.column(-0.82,-11.17,0.45,8.10,r=0.31)  # portico column 2/4
    s.column(1.83,-11.17,0.45,8.10,r=0.31)  # portico column 3/4
    s.column(4.47,-11.17,0.45,8.10,r=0.31)  # portico column 4/4
    s.roof_gable(-3.72,4.72,-11.34,-9.55,8.10,9.50,axis='v',over=0.25)  # portico pediment
    s.steps(((-9.44,-11.17),(10.44,-11.17)),0.5,w=3.72,top=0.45,n=4)
    s.steps(((-9.44,-9.66),(10.44,-9.66)),0.5,w=1.86,top=0.45,n=4)
    s.band(-9.44,10.44,-9.66,13.92,8.18,8.52,mat='trim',off=0.07)  # cornice/frieze band
    s.band(-9.44,10.44,-9.66,13.92,4.37,4.54,mat='trim',off=0.055)  # stringcourse floor 2
    s.band(-9.44,10.44,-9.66,13.92,0.95,1.18,mat='trim',off=0.06)  # sill/string band
    s.brackets(((-9.44,-9.66),(10.44,-9.66)),8.55,n=14)  # eave brackets/dentils front
    # stage-5: sunburst fanlight, twin curving balustrades (rails), low side extensions, tri-part windows
    W((-3.72,-11.42),(4.72,-11.42),[0.5],1.30,8.25,9.35,'disc')  # sunburst fanlight
    s.rail(((-8.50,-13.50),(-3.50,-11.20)),0.55,1.45,n=7)  # curving balustrade L (approx)
    s.rail(((9.50,-13.50),(4.50,-11.20)),0.55,1.45,n=7)  # curving balustrade R (approx)
    s.walls(-13.50,-9.44,-6.00,4.00,0.45,4.20)  # single-story side extension W
    s.walls(10.44,14.50,-6.00,4.00,0.45,4.20)  # single-story side extension E
    s.box(-13.65,-9.30,-6.15,4.15,4.20,4.65,mat='trim')  # extension flat roof W
    s.box(10.30,14.65,-6.15,4.15,4.20,4.65,mat='trim')  # extension flat roof E
    W((-9.44,-9.73),(10.44,-9.73),[0.18,0.82],2.20,1.20,4.60,'rect')  # tri-part nave windows
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.6 m, total 12.2 m from Section 7 story count/dimensions + photo proportion; Overture height 4.458662986755371 (ML, checked not blindly used).",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
