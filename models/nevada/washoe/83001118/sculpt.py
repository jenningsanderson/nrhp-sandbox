#!/usr/bin/env python3
"""Humphrey House (467 Ralston St., Reno).
Evidence: 1906 two-story stucco Mission Revival, rectangular, gabled roof, scrolled parapets above roof on all elevations with circular windows, paired dormer-like windows north, central parapet three arched windows behind second-floor balcony, square bays with three windows, arched corner entrance paired columns (Section 7; photo front east elevation).
MATCH: ACCEPT top: score 90, point-in, 186 m2.
Frame u at 276 deg from east (facade-parallel), v 90 deg CCW, front -v;
anchor = footprint ring vertex-mean, never the NRHP point.
No procedural generator; explicit dimensions from evidence above.
Stage 3 of 3 (1 massing, 2 openings/features, 3 materials candidate)."""
import math, sys
from pathlib import Path
REF="83001118"; NAME="Humphrey House"; GERS="a1bba2b5-4d26-423a-a680-f7db32ed0b94"
ANG=276; EAVE=6.8; TOTAL=9.0
WALL=[0.92, 0.88, 0.78, 1]; ROOF=[0.62, 0.3, 0.2, 1]; ACCENT=[0.55, 0.35, 0.25, 1]; TEXTURE="stucco"
ANCHOR=(-119.82146456666668, 39.529768133333334)
FOOTPRINTS=[
 {'gersId': 'a1bba2b5-4d26-423a-a680-f7db32ed0b94', 'version': 3, 'outline': [[-119.82133, 39.5297285], [-119.8213604, 39.5298313], [-119.8215266, 39.529802], [-119.8215192, 39.529777], [-119.8215371, 39.5297739], [-119.8215141, 39.5296961], [-119.82133, 39.5297285]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000514eb4ab90f45dc02ba1bb24cec34340b00e362b91f45dc0d6f21483d1c34340d2f24de493f45dc07dad4b8dd0c343404f4244c593f45dc0259694bbcfc34340d83c581094f45dc01f6393a1cfc34340fc2ce0af93f45dc0cd28f114cdc34340514eb4ab90f45dc02ba1bb24cec34340",-119.82146456666668,39.529768133333334)
T,_th=uv_transform(ANG)
# Stage-5 fix (5772031a-b432-4d3e-9e80-e8765ca1ca58): Scrolled parapets + circular windows all elevations, central 3 arches behind balcony, two square 3-window bays, arched corner entrance paired columns, paired north dormer windows.

def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,k='rect'):
        for t in ts: s.win((p,q),t,w,h0,h1,k)

    s.box(-5.85,7.32,-5.86,10.77,0,.45,mat='trim')
    s.walls(-5.6,7.07,-5.61,10.52,.45,6.8); s.roof_gable(-5.6,7.07,-5.61,10.52,6.8,8.6,axis='u',over=.35)
    # scrolled parapets above roof on ALL elevations + circular windows
    for (a,b,c,d,side) in [(-5.6,7.07,-5.9,-5.61,'S'),(-5.6,7.07,10.52,10.81,'N')]:
        s.walls(a,b,c,d,6.1,7.5,sides=side); s.box(-1.3,2.76,c-.06,d+.06,7.5,8.1,mat='trim')
        W((a,(c+d)/2),(b,(c+d)/2),[.5],.8,6.55,7.35,'disc')
    for (a,b) in [((-5.9,-5.61),(-5.9,10.52)),((7.36,10.52),(7.36,-5.61))]:
        s.seg(a,b,6.1,7.5,'wall'); W(a,b,[.5],.8,6.55,7.35,'disc')
    W((-5.6,-5.61),(7.07,-5.61),[.36,.5,.64],1.0,4.5,6.4,'arch')  # central three arched behind balcony
    s.box(-1.8,3.27,-6.96,-5.61,3.35,3.55,mat='trim'); s.rail(((-1.8,-6.96),(3.27,-6.96)),3.55,4.35,n=12)
    for u in (3.9,5.6):  # square bays, three windows each
        s.box(u-1.1,u+1.1,-6.7,-5.61,.45,6.4,mat='wall'); W((u-1.1,-6.7),(u+1.1,-6.7),[.25,.5,.75],.65,1.05,2.9,'arch')
        W((u-1.1,-6.7),(u+1.1,-6.7),[.25,.5,.75],.65,4.5,6.1,'arch')
    W((-5.6,-5.61),(7.07,-5.61),[.12],1.4,.9,3.05,'arch')
    for seg in [((7.07,-5.61),(7.07,10.52)),((-5.6,10.52),(-5.6,-5.61)),((7.07,10.52),(-5.6,10.52))]:
        W(seg[0],seg[1],[.25,.5,.75],1.3,.9,3.05,'arch'); W(seg[0],seg[1],[.25,.5,.75],1.3,4.51,6.23,'arch')
    W((-5.6,10.52),(7.07,10.52),[.4,.6],1.0,5.2,6.6,'arch')  # paired dormer-like windows north
    # arched corner entrance, paired columns
    W((-5.6,-5.61),(7.07,-5.61),[.06],1.3,.45,3.2,'arch'); s.column(-5.9,-6.3,.45,3.4,.14); s.column(-4.6,-6.3,.45,3.4,.14)
    s.roof_shed_v(-6.3,-4.2,-6.7,-5.5,3.6,3.9,over=.15); s.band(-5.6,7.07,-5.61,10.52,3.46,3.65,mat='trim',off=.055)

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.8 m, total 9.0 m from Section 7 story count/dimensions + photo proportion; Overture height 7.622514724731445 (ML, checked not blindly used).",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",extras={"held":True,"heldReason":"stage-5 fix applied; pending independent re-judge","judgeScores":[3, 3, 3, 3.5, 3.5],"stage":5}))
if __name__=="__main__":
    main()
