#!/usr/bin/env python3
"""US Post Office--Reno Main (50 S. Virginia St., Reno).
Evidence: 1933 three-story terra-cotta Art Deco/Starved Classical post office on raised basement platform, symmetrical horizontal, nine two-story window bays anchored by massive entry salients near corners, fretwork course, third story squat thirteen bays, terra-cotta eagles, zigzag/sunburst panels, light green terra-cotta walls dark green ornament (Section 7; photo south facade).
MATCH: ACCEPT top: score 90, point-in, 1459 m2.
Frame u at 18 deg from east (facade-parallel), v 90 deg CCW, front -v;
anchor = footprint ring vertex-mean, never the NRHP point.
No procedural generator; explicit dimensions from evidence above.
Stage 5 fix (1 massing, 2 openings/features, 3 materials candidate, 4 judge gate, 5 fix)."""
import math, sys
from pathlib import Path
REF="90000135"; NAME="US Post Office--Reno Main"; GERS="d4680dd2-094f-4623-b725-3f344f891bc8"
ANG=18; EAVE=11.5; TOTAL=13.0
WALL=[0.78, 0.82, 0.74, 1]; ROOF=[0.3, 0.28, 0.26, 1]; ACCENT=[0.3, 0.42, 0.36, 1]; TEXTURE="ashlar"
ANCHOR=(-119.811627, 39.52482855)
FOOTPRINTS=[
 {'gersId': 'd4680dd2-094f-4623-b725-3f344f891bc8', 'version': 3, 'outline': [[-119.8114734, 39.5249932], [-119.8120795, 39.5248389], [-119.8119823, 39.5246117], [-119.8113762, 39.524766], [-119.8113866, 39.5247903], [-119.811464, 39.5249712], [-119.8114734, 39.5249932]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000bba4202eeff35dc0aa4f28fa32c3434021904b1cf9f35dc09595cbeb2dc3434093db9b84f7f35dc0ab4ce77926c343402df07096edf35dc0c00644882bc3434069da0fc2edf35dc007e11b542cc343406878b306eff35dc0c3ab9b4132c34340bba4202eeff35dc0aa4f28fa32c34340",-119.811627,39.52482855)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)
    s.box(-33.11,14.86,-11.29,11.16,0,0.45,mat='trim')  # foundation/plinth
    s.walls(-32.88,14.63,-11.07,10.94,0.45,11.5)  # main block rooted in footprint
    s.box(-33.05,14.80,-11.23,11.10,11.5,13.0,mat='trim')  # parapet/flat roof cap
    W((-32.88,-11.07),(14.63,-11.07),[0.12, 0.215, 0.31, 0.405, 0.5, 0.595, 0.69, 0.785, 0.88],1.47,0.90,3.47,'rect')  # front floor 1
    W((14.63,10.94),(-32.88,10.94),[0.12, 0.5, 0.88],1.29,0.90,3.47,'rect')  # rear floor 1 (documented rhythm)
    W((14.63,-11.07),(14.63,10.94),[0.12, 0.5, 0.88],1.23,0.90,3.47,'rect')  # side E floor 1
    W((-32.88,10.94),(-32.88,-11.07),[0.12, 0.5, 0.88],1.23,0.90,3.47,'rect')  # side W floor 1
    W((-32.88,-11.07),(14.63,-11.07),[0.12, 0.215, 0.31, 0.405, 0.5, 0.595, 0.69, 0.785, 0.88],1.47,5.16,7.15,'rect')  # front floor 2
    W((14.63,10.94),(-32.88,10.94),[0.12, 0.5, 0.88],1.29,5.16,7.15,'rect')  # rear floor 2 (documented rhythm)
    W((14.63,-11.07),(14.63,10.94),[0.12, 0.5, 0.88],1.23,5.16,7.15,'rect')  # side E floor 2
    W((-32.88,10.94),(-32.88,-11.07),[0.12, 0.5, 0.88],1.23,5.16,7.15,'rect')  # side W floor 2
    W((-32.88,-11.07),(14.63,-11.07),[0.12, 0.215, 0.31, 0.405, 0.5, 0.595, 0.69, 0.785, 0.88],1.47,8.85,10.84,'rect')  # front floor 3
    W((14.63,10.94),(-32.88,10.94),[0.12, 0.5, 0.88],1.29,8.85,10.84,'rect')  # rear floor 3 (documented rhythm)
    W((14.63,-11.07),(14.63,10.94),[0.12, 0.5, 0.88],1.23,8.85,10.84,'rect')  # side E floor 3
    W((-32.88,10.94),(-32.88,-11.07),[0.12, 0.5, 0.88],1.23,8.85,10.84,'rect')  # side W floor 3
    W((-32.88,-11.07),(14.63,-11.07),[0.5],1.66,0.45,3.10,'door')  # main entrance front centre
    s.walls(-32.88,14.63,-11.32,-11.07,10.80,12.05,sides='S')  # front parapet
    s.box(-16.73,-1.52,-11.37,-11.05,12.00,12.55,mat='trim')  # raised central parapet/scroll panel
    s.steps(((-32.88,-11.07),(14.63,-11.07)),0.5,w=2.76,top=0.45,n=4)
    s.band(-32.88,14.63,-11.07,10.94,11.08,11.42,mat='trim',off=0.07)  # cornice/frieze band
    s.band(-32.88,14.63,-11.07,10.94,3.97,4.15,mat='trim',off=0.055)  # stringcourse floor 2
    s.band(-32.88,14.63,-11.07,10.94,7.66,7.84,mat='trim',off=0.055)  # stringcourse floor 3
    s.box(-33.14,-32.63,-11.32,-10.82,0.45,11.50,mat='trim')  # corner quoin/pilaster
    s.box(14.38,14.89,-11.32,-10.82,0.45,11.50,mat='trim')  # corner quoin/pilaster
    s.box(-33.14,-32.63,10.69,11.19,0.45,11.50,mat='trim')  # corner quoin/pilaster
    s.box(14.38,14.89,10.69,11.19,0.45,11.50,mat='trim')  # corner quoin/pilaster
    s.band(-32.88,14.63,-11.07,10.94,0.95,1.18,mat='trim',off=0.06)  # sill/string band
    s.brackets(((-32.88,-11.07),(14.63,-11.07)),11.45,n=23)  # eave brackets/dentils front
    # stage-5: nine tall two-story bays, thirteen squat third-story bays, entry salients
    W((-32.88,-11.14),(14.63,-11.14),[0.14,0.23,0.32,0.41,0.50,0.59,0.68,0.77,0.86],2.20,1.10,7.90,'rect')  # tall bays
    W((-32.88,-11.14),(14.63,-11.14),[0.10,0.17,0.24,0.31,0.38,0.45,0.52,0.59,0.66,0.73,0.80,0.87,0.94],1.30,8.85,10.84,'rect')  # 13 third-story bays
    s.box(-31.50,-27.50,-11.70,-11.00,0.45,11.50,mat='wall')  # entry salient W
    s.box(9.50,13.50,-11.70,-11.00,0.45,11.50,mat='wall')  # entry salient E
    W((-31.50,-11.78),(-27.50,-11.78),[0.5],1.10,9.60,10.90,'disc')  # terra-cotta eagle medallion
    W((9.50,-11.78),(13.50,-11.78),[0.5],1.10,9.60,10.90,'disc')  # terra-cotta eagle medallion
    s.band(-32.88,14.63,-11.07,10.94,8.15,8.45,mat='accent',off=0.06)  # fretwork course
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 11.5 m, total 13.0 m from Section 7 story count/dimensions + photo proportion; Overture height 10.285030364990234 (ML, checked not blindly used).",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
