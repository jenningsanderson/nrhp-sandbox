#!/usr/bin/env python3
"""20th Century Club (335 W. First St., Reno).
Evidence: 1925 20th Century Club, Prairie/Classical brick clubhouse: taller central facade section with projecting cornice wrapping parapet, shorter wings, paired 6/1 windows in wings, central entrance flanked by paired arched 10/1 windows under fanlights, split ramped entry, hip/shed roofs masked by parapet, small vented cupola at rear (Section 7; photo south elevation).
MATCH: ACCEPT top by distance: 20.2 m, 1032 m2 bbox32x50 merged northward beyond 70x100 ft parcel; model clubhouse on south portion, footprintProblem merged-footprint, anchor unverified.
Frame u at 7 deg from east (facade-parallel), v 90 deg CCW, front -v;
anchor = footprint ring vertex-mean, never the NRHP point.
No procedural generator; explicit dimensions from evidence above.
Stage 3 of 3 (1 massing, 2 openings/features, 3 materials candidate)."""
import math, sys
from pathlib import Path
REF="83001113"; NAME="20th Century Club"; GERS="8569c60b-6965-4a4d-8b85-7a69ddb64227"
ANG=7; EAVE=4.6; TOTAL=6.2
WALL=[0.62, 0.32, 0.24, 1]; ROOF=[0.3, 0.28, 0.26, 1]; ACCENT=[0.16, 0.18, 0.2, 1]; TEXTURE="brick"
ANCHOR=(-119.8178866111111, 39.52505928888889)
FOOTPRINTS=[
 {'gersId': '8569c60b-6965-4a4d-8b85-7a69ddb64227', 'version': 3, 'outline': [[-119.81786, 39.5252429], [-119.8181398, 39.5251894], [-119.8180159, 39.5247874], [-119.817766, 39.524832], [-119.8177787, 39.5248719], [-119.8178505, 39.5250976], [-119.8178688, 39.5251548], [-119.8178573, 39.5251694], [-119.8178425, 39.5251882], [-119.81786, 39.5252429]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000a000000382d78d157f45dc065faca283bc34340952309675cf45dc05a9a006839c34340ea865c5f5af45dc02b2dc83b2cc34340f871344756f45dc078f2e9b12dc3434063f7787c56f45dc0718b9e002fc343401ba19fa957f45dc0a39aed6536c34340cd1a61f657f45dc031abc14538c34340df1225c657f45dc013ee3ac038c34340d9b1118857f45dc0609fef5d39c34340382d78d157f45dc065faca283bc34340",-119.8178866111111,39.52505928888889)
T,_th=uv_transform(ANG)
# Stage-5 fix (5772031a-b432-4d3e-9e80-e8765ca1ca58): Taller central parapet section, lower shed wings, paired 6/1 wing windows, arched pair + fanlight discs, split ramp, rear cupola on roof.

def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,k='rect'):
        for t in ts: s.win((p,q),t,w,h0,h1,k)

    # taller central section, shorter wings, on south portion of merged fp
    s.box(-11,11,-15,7,0,.45,mat='trim')
    s.walls(-4.5,4.5,-14.7,6.7,.45,5.6); s.roof_hip(-4.5,4.5,-14.7,6.7,5.6,6.9,inset=3.5,over=.3)  # central, hip masked by parapet
    s.walls(-11,-4.5,-14.7,6.7,.45,4.2); s.roof_shed_u(-11,-4.5,-14.7,6.7,4.2,5.0,over=.25)  # west wing
    s.walls(4.5,11,-14.7,6.7,.45,4.2); s.roof_shed_u(4.5,11,-14.7,6.7,5.0,4.2,over=.25)  # east wing
    s.walls(-11,11,-15,-14.7,4.2,5.15,sides='S'); s.box(-4.8,4.8,-15.05,-14.65,5.15,5.95,mat='trim')  # projecting cornice/parapet, taller centre
    s.brackets(((-11,-15),(11,-15)),5.1,n=14)
    W((-4.5,-14.7),(4.5,-14.7),[.18,.82],1.5,1.4,4.3,'arch')  # paired arched 10/1 flanking entry
    W((-4.5,-14.75),(4.5,-14.75),[.18,.82],.9,4.35,5.0,'disc')  # fanlights
    W((-4.5,-14.7),(4.5,-14.7),[.5],1.8,.45,3.4,'door')
    for seg in [((-11,-14.7),(-4.5,-14.7)),((4.5,-14.7),(11,-14.7))]:
        W(seg[0],seg[1],[.3,.42,.58,.7],.95,1.5,3.8)  # paired 6/1 wing windows
    for seg in [((11,-14.7),(11,6.7)),((-11,6.7),(-11,-14.7)),((11,6.7),(-11,6.7))]:
        W(seg[0],seg[1],[.25,.5,.75],1.2,1.5,3.8)
    s.box(-.9,.9,3.8,5.6,6.2,7.4,mat='trim'); s.pyramid(0,4.7,1.15,1.15,7.4,8.1)  # vented cupola at rear
    s.box(-3.2,-.4,-16.6,-14.7,0,.45,mat='trim'); s.box(.4,3.2,-16.6,-14.7,0,.45,mat='trim')  # split ramped entry
    s.steps(((-4.5,-16.6),(4.5,-16.6)),.5,w=2.2,top=.45,n=3)

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.6 m, total 6.2 m from Section 7 story count/dimensions + photo proportion; Overture height 8.401327133178711 (ML, checked not blindly used).",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",extras={"held":True,"heldReason":"stage-5 fix applied; pending independent re-judge","judgeScores":[2.5, 2.5, 2.5, 3, 2.5],"stage":5}))
if __name__=="__main__":
    main()
