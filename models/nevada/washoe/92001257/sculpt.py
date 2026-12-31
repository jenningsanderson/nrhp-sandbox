#!/usr/bin/env python3
"""California Building (1000 Cowan Dr., Idlewild Park, Reno).
Evidence: 1927 Mission Revival California Building, rectangular 150 ft E-W x 50 ft N-S, beige stucco, gable roof eaves 18 ft ridge 22 ft red Spanish clay tile exposed rafters, arched openings/bell-arch entry accentuated north facade with piers (Section 7; photo north arcade).
MATCH: ACCEPT top: score 115, point-in, name match, 867 m2 vs documented 697 m2 (porch/arcade).
Frame u at 160 deg from east (facade-parallel), v 90 deg CCW, front -v;
anchor = footprint ring vertex-mean, never the NRHP point.
No procedural generator; explicit dimensions from evidence above.
Stage 5 fix (1 massing, 2 openings/features, 3 materials candidate, 4 judge gate, 5 fix)."""
import math, sys
from pathlib import Path
REF="92001257"; NAME="California Building"; GERS="755db039-5378-45e3-b197-84518b83494e"
ANG=160; EAVE=5.5; TOTAL=6.7
WALL=[0.92, 0.88, 0.78, 1]; ROOF=[0.62, 0.3, 0.2, 1]; ACCENT=[0.7, 0.45, 0.3, 1]; TEXTURE="stucco"
ANCHOR=(-119.83448388571428, 39.52197318571428)
FOOTPRINTS=[
 {'gersId': '755db039-5378-45e3-b197-84518b83494e', 'version': 3, 'outline': [[-119.8346759, 39.5221348], [-119.8347563, 39.5219859], [-119.834739, 39.5219804], [-119.8344083, 39.521874], [-119.8342369, 39.5218189], [-119.8341565, 39.5219677], [-119.8344143, 39.5220506], [-119.8346759, 39.5221348]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000008000000995077546bf55dc0400d2950d5c243405128b0a56cf55dc08fbc186fd0c24340876c205d6cf55dc09593f540d0c24340b40012f266f55dc0fc5069c4ccc2434073a72a2364f55dc0a4f732f6cac24340bccff1d162f55dc0bf886cd6cfc2434025743c0b67f55dc0b8edd68dd2c24340995077546bf55dc0400d2950d5c24340",-119.83448388571428,39.52197318571428)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)
    s.box(-24.23,20.07,-8.69,6.31,0,0.45,mat='trim')  # foundation/plinth
    s.walls(-24.00,19.84,-8.49,6.11,0.45,5.5)  # main block rooted in footprint
    s.roof_gable(-24.00,19.84,-8.49,6.11,5.5,6.7,axis='u',over=0.4)
    W((-24.00,-8.49),(19.84,-8.49),[0.12, 0.247, 0.373, 0.5, 0.627, 0.753, 0.88],1.52,1.86,4.59,'arch')  # front floor 1
    W((19.84,6.11),(-24.00,6.11),[0.12, 0.88],1.33,1.86,4.59,'arch')  # rear floor 1 (documented rhythm)
    W((19.84,-8.49),(19.84,6.11),[0.12, 0.88],1.09,1.86,4.59,'arch')  # side E floor 1
    W((-24.00,6.11),(-24.00,-8.49),[0.12, 0.88],1.09,1.86,4.59,'arch')  # side W floor 1
    W((-24.00,-8.49),(19.84,-8.49),[0.5],1.71,0.45,3.10,'door')  # main entrance front centre
    W((-15.67,-8.53),(-7.78,-8.53),[0.5],3.04,0.45,4.20,'arch')  # arcade arch 1
    W((-6.02,-8.53),(1.86,-8.53),[0.5],3.04,0.45,4.20,'arch')  # arcade arch 2
    W((3.62,-8.53),(11.51,-8.53),[0.5],3.04,0.45,4.20,'arch')  # arcade arch 3
    s.walls(-24.00,19.84,-8.71,-8.49,4.80,6.05,sides='S')  # front parapet
    s.box(-9.09,4.93,-8.76,-8.48,6.00,6.55,mat='trim')  # raised central parapet/scroll panel
    s.steps(((-24.00,-8.49),(19.84,-8.49)),0.5,w=2.85,top=0.45,n=4)
    s.band(-24.00,19.84,-8.49,6.11,5.08,5.42,mat='trim',off=0.07)  # cornice/frieze band
    s.brackets(((-24.00,-8.49),(19.84,-8.49)),5.45,n=20)  # eave brackets/dentils front
    # stage-5: north arcade piers and bell-arch entry (photo)
    for _u in (-20.00,-12.00,-4.00,4.00,12.00,18.00):
        s.box(_u-0.45,_u+0.45,-8.85,-8.25,0.45,5.50,mat='trim')  # arcade pier
    W((-4.00,-8.92),(4.00,-8.92),[0.5],2.60,0.45,5.10,'arch')  # bell-arch entry
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.5 m, total 6.7 m from Section 7 story count/dimensions + photo proportion; Overture height 7.019012928009033 (ML, checked not blindly used).",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
