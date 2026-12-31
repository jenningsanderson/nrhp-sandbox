#!/usr/bin/env python3
"""Riverside Hotel (17 S. Virginia St., Reno).
Evidence: 1926-27 six-story red brick Period/Gothic Revival hotel, terra-cotta decoration, originally T-shaped, 1950 casino wing west, east facade slightly projecting central pavilion flanked by five-story terra-cotta slanted bays, 2nd-5th paired/triple 1/1 windows zigzag spandrels, 6th Gothic arched terra-cotta surrounds, stepped brick parapet, central pediment Gothic tracery (Section 7; photo south/east elevations).
MATCH: ACCEPT top: score 37.2, 2.8 m, 892 m2.
Frame u at -83 deg from east (facade-parallel), v 90 deg CCW, front -v;
anchor = footprint ring vertex-mean, never the NRHP point.
No procedural generator; explicit dimensions from evidence above.
Stage 5 fix (1 massing, 2 openings/features, 3 materials candidate, 4 judge gate, 5 fix)."""
import math, sys
from pathlib import Path
REF="86002256"; NAME="Riverside Hotel"; GERS="24051f53-5136-425a-b012-c73fe988d10a"
ANG=-83; EAVE=19.5; TOTAL=21.5
WALL=[0.62, 0.32, 0.24, 1]; ROOF=[0.3, 0.28, 0.26, 1]; ACCENT=[0.92, 0.88, 0.78, 1]; TEXTURE="brick"
ANCHOR=(-119.81265423636364, 39.52447499090909)
FOOTPRINTS=[
 {'gersId': '24051f53-5136-425a-b012-c73fe988d10a', 'version': 3, 'outline': [[-119.8125691, 39.5242706], [-119.8123945, 39.5243097], [-119.8125326, 39.5246762], [-119.8125825, 39.524665], [-119.8127072, 39.5246371], [-119.8126752, 39.5245521], [-119.8128406, 39.5245151], [-119.8127952, 39.5243948], [-119.8127901, 39.5243812], [-119.8126848, 39.5244048], [-119.8126248, 39.5244183], [-119.8125691, 39.5242706]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000c0000005f8fd32101f45dc08da08c4c1bc34340d13c8045fef35dc0e03c8b941cc34340c4fbbb8800f45dc0aafef79628c3434053b3075a01f45dc08c2d043928c34340524e0f6503f45dc05762f94e27c343404c91d7de02f45dc02946f18524c343401b77949405f45dc00c61904f23c34340219628d604f45dc0a3186a5e1fc34340ce80c4c004f45dc0915154ec1ec34340347d1b0703f45dc0c6ee4cb21fc34340c9fa720b02f45dc043f68b2320c343405f8fd32101f45dc08da08c4c1bc34340",-119.81265423636364,39.52447499090909)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)
    s.box(-11.75,14.27,-6.97,11.53,0,0.45,mat='trim')  # foundation/plinth
    s.walls(-11.60,14.11,-6.83,11.39,0.45,19.5)  # main block rooted in footprint
    s.box(-11.71,14.22,-6.93,11.49,19.5,21.5,mat='trim')  # parapet/flat roof cap
    W((-11.60,-6.83),(14.11,-6.83),[0.12, 0.215, 0.31, 0.405, 0.5, 0.595, 0.69, 0.785, 0.88],0.99,0.90,3.05,'rect')  # front floor 1
    W((14.11,11.39),(-11.60,11.39),[0.12, 0.31, 0.5, 0.69, 0.88],0.95,0.90,3.05,'rect')  # rear floor 1 (documented rhythm)
    W((14.11,-6.83),(14.11,11.39),[0.12, 0.31, 0.5, 0.69, 0.88],0.95,0.90,3.05,'rect')  # side E floor 1
    W((-11.60,11.39),(-11.60,-6.83),[0.12, 0.31, 0.5, 0.69, 0.88],0.95,0.90,3.05,'rect')  # side W floor 1
    W((-11.60,-6.83),(14.11,-6.83),[0.12, 0.215, 0.31, 0.405, 0.5, 0.595, 0.69, 0.785, 0.88],0.99,4.51,6.23,'rect')  # front floor 2
    W((14.11,11.39),(-11.60,11.39),[0.12, 0.31, 0.5, 0.69, 0.88],0.95,4.51,6.23,'rect')  # rear floor 2 (documented rhythm)
    W((14.11,-6.83),(14.11,11.39),[0.12, 0.31, 0.5, 0.69, 0.88],0.95,4.51,6.23,'rect')  # side E floor 2
    W((-11.60,11.39),(-11.60,-6.83),[0.12, 0.31, 0.5, 0.69, 0.88],0.95,4.51,6.23,'rect')  # side W floor 2
    W((-11.60,-6.83),(14.11,-6.83),[0.12, 0.215, 0.31, 0.405, 0.5, 0.595, 0.69, 0.785, 0.88],0.99,7.69,9.40,'rect')  # front floor 3
    W((14.11,11.39),(-11.60,11.39),[0.12, 0.31, 0.5, 0.69, 0.88],0.95,7.69,9.40,'rect')  # rear floor 3 (documented rhythm)
    W((14.11,-6.83),(14.11,11.39),[0.12, 0.31, 0.5, 0.69, 0.88],0.95,7.69,9.40,'rect')  # side E floor 3
    W((-11.60,11.39),(-11.60,-6.83),[0.12, 0.31, 0.5, 0.69, 0.88],0.95,7.69,9.40,'rect')  # side W floor 3
    W((-11.60,-6.83),(14.11,-6.83),[0.12, 0.215, 0.31, 0.405, 0.5, 0.595, 0.69, 0.785, 0.88],0.99,10.86,12.58,'rect')  # front floor 4
    W((14.11,11.39),(-11.60,11.39),[0.12, 0.31, 0.5, 0.69, 0.88],0.95,10.86,12.58,'rect')  # rear floor 4 (documented rhythm)
    W((14.11,-6.83),(14.11,11.39),[0.12, 0.31, 0.5, 0.69, 0.88],0.95,10.86,12.58,'rect')  # side E floor 4
    W((-11.60,11.39),(-11.60,-6.83),[0.12, 0.31, 0.5, 0.69, 0.88],0.95,10.86,12.58,'rect')  # side W floor 4
    W((-11.60,-6.83),(14.11,-6.83),[0.12, 0.215, 0.31, 0.405, 0.5, 0.595, 0.69, 0.785, 0.88],0.99,14.04,15.75,'rect')  # front floor 5
    W((14.11,11.39),(-11.60,11.39),[0.12, 0.31, 0.5, 0.69, 0.88],0.95,14.04,15.75,'rect')  # rear floor 5 (documented rhythm)
    W((14.11,-6.83),(14.11,11.39),[0.12, 0.31, 0.5, 0.69, 0.88],0.95,14.04,15.75,'rect')  # side E floor 5
    W((-11.60,11.39),(-11.60,-6.83),[0.12, 0.31, 0.5, 0.69, 0.88],0.95,14.04,15.75,'rect')  # side W floor 5
    W((-11.60,-6.83),(14.11,-6.83),[0.12, 0.215, 0.31, 0.405, 0.5, 0.595, 0.69, 0.785, 0.88],0.99,17.21,18.93,'gothic')  # front floor 6 Gothic terra-cotta surrounds
    W((14.11,11.39),(-11.60,11.39),[0.12, 0.31, 0.5, 0.69, 0.88],0.95,17.21,18.93,'rect')  # rear floor 6 (documented rhythm)
    W((14.11,-6.83),(14.11,11.39),[0.12, 0.31, 0.5, 0.69, 0.88],0.95,17.21,18.93,'rect')  # side E floor 6
    W((-11.60,11.39),(-11.60,-6.83),[0.12, 0.31, 0.5, 0.69, 0.88],0.95,17.21,18.93,'rect')  # side W floor 6
    W((-11.60,-6.83),(14.11,-6.83),[0.5],1.12,0.45,3.10,'door')  # main entrance front centre
    s.walls(-11.60,14.11,-6.99,-6.83,18.80,20.05,sides='S')  # front parapet
    s.box(-2.86,5.37,-7.02,-6.82,20.00,20.55,mat='trim')  # raised central parapet/scroll panel
    s.box(5.37,10.52,-7.47,-6.83,0.45,3.60,mat='wall')  # projecting front bay
    W((5.37,-7.47),(10.52,-7.47),[0.25,0.5,0.75],0.95,1.05,2.9,'rect')  # bay windows
    s.band(-11.60,14.11,-6.83,11.39,19.08,19.42,mat='trim',off=0.07)  # cornice/frieze band
    s.band(-11.60,14.11,-6.83,11.39,3.47,3.65,mat='trim',off=0.055)  # stringcourse floor 2
    s.band(-11.60,14.11,-6.83,11.39,6.64,6.82,mat='trim',off=0.055)  # stringcourse floor 3
    s.band(-11.60,14.11,-6.83,11.39,9.81,9.99,mat='trim',off=0.055)  # stringcourse floor 4
    s.band(-11.60,14.11,-6.83,11.39,12.99,13.17,mat='trim',off=0.055)  # stringcourse floor 5
    s.band(-11.60,14.11,-6.83,11.39,16.17,16.35,mat='trim',off=0.055)  # stringcourse floor 6
    s.box(-11.77,-11.43,-6.99,-6.68,0.45,19.50,mat='trim')  # corner quoin/pilaster
    s.box(13.94,14.29,-6.99,-6.68,0.45,19.50,mat='trim')  # corner quoin/pilaster
    s.box(-11.77,-11.43,11.24,11.55,0.45,19.50,mat='trim')  # corner quoin/pilaster
    s.box(13.94,14.29,11.24,11.55,0.45,19.50,mat='trim')  # corner quoin/pilaster
    s.band(-11.60,14.11,-6.83,11.39,0.95,1.18,mat='trim',off=0.06)  # sill/string band
    s.box(-6.46,8.97,-7.02,-6.89,4.60,5.30,mat='accent')  # sign/marquee band (lettering not modelled)
    s.brackets(((-11.60,-6.83),(14.11,-6.83)),19.45,n=18)  # eave brackets/dentils front
    # stage-5: projecting central pavilion, terra-cotta slanted bays, stepped parapet
    s.walls(-3.00,5.50,-7.45,-6.83,0.45,19.50)  # central pavilion
    s.box(-8.50,-5.00,-7.35,-6.83,3.60,16.50,mat='trim')  # slanted bay W
    s.box(7.50,11.00,-7.35,-6.83,3.60,16.50,mat='trim')  # slanted bay E
    W((-8.50,-7.42),(-5.00,-7.42),[0.5],1.40,5.00,15.50,'rect')  # bay window stack
    W((7.50,-7.42),(11.00,-7.42),[0.5],1.40,5.00,15.50,'rect')  # bay window stack
    s.box(-7.00,9.50,-7.10,-6.80,20.55,21.15,mat='wall')  # stepped parapet step
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 19.5 m, total 21.5 m from Section 7 story count/dimensions + photo proportion; Overture height 14.867287635803223 (ML, checked not blindly used).",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
