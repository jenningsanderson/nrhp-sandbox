#!/usr/bin/env python3
"""Neveda-California-Oregon Railway Locomotive House and Machine Shop (401 E. 4th St., Reno).
Evidence: 1889 one-story locomotive house/machine shop originally ~35x143 ft, rubble stone foundation, common-bond brick (east wall wood, later brick addition), gable slate roof formerly monitor skylights/clerestory removed, 8 vertical windows west elevation, south boarded vertical window + later horizontal window/glass door (Section 7; photo front facade looking north).
MATCH: ACCEPT top by distance: 7.9 m, 399 m2 'Lead Dog Brewery' vs documented ~465 m2; east addition is separate candidate, not modelled.
Frame u at 14 deg from east (facade-parallel), v 90 deg CCW, front -v;
anchor = footprint ring vertex-mean, never the NRHP point.
No procedural generator; explicit dimensions from evidence above.
Stage 3 of 3 (1 massing, 2 openings/features, 3 materials candidate)."""
import math, sys
from pathlib import Path
REF="83001120"; NAME="Neveda-California-Oregon Railway Locomotive House and Machine Shop"; GERS="5d3c8d15-f332-4c2e-853e-98d63afff10f"
ANG=14; EAVE=5.2; TOTAL=8.0
WALL=[0.62, 0.32, 0.24, 1]; ROOF=[0.24, 0.26, 0.3, 1]; ACCENT=[0.42, 0.4, 0.38, 1]; TEXTURE="brick"
ANCHOR=(-119.80851545, 39.5315882)
FOOTPRINTS=[
 {'gersId': '5d3c8d15-f332-4c2e-853e-98d63afff10f', 'version': 2, 'outline': [[-119.8083997, 39.5314583], [-119.8084943, 39.531745], [-119.8086312, 39.5317181], [-119.8085366, 39.5314314], [-119.8083997, 39.5314583]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000286618d2bcf35dc008d858d306c443402860e05ebef35dc0e0675c3810c443409da1139dc0f35dc07b18b5560fc443409ea74b10bff35dc0a488b1f105c44340286618d2bcf35dc008d858d306c44340",-119.80851545,39.5315882)
T,_th=uv_transform(ANG)
# Stage-5 fix (5772031a-b432-4d3e-9e80-e8765ca1ca58): Lengthened in footprint, 8 west windows only, east fewer, south boarded/horizontal/glass-door, rubble foundation, slate roof; generic features removed.

def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,k='rect'):
        for t in ts: s.win((p,q),t,w,h0,h1,k)

    # 35ft wide, lengthened toward documented 143ft within 399m2 fp; slate gable
    s.box(-5.6,5.6,-19,19,0,.7,mat='accent')  # rubble stone foundation
    s.walls(-5.35,5.35,-18.7,18.7,.7,5.2); s.roof_gable(-5.35,5.35,-18.7,18.7,5.2,8.0,axis='v',over=.4)
    W((-5.35,18.7),(-5.35,-18.7),[.08,.2,.32,.44,.56,.68,.8,.92],1.15,1.78,4.35)  # 8 vertical windows, west only
    W((5.35,-18.7),(5.35,18.7),[.2,.5,.8],1.15,1.78,4.35)  # east wall fewer (later brick)
    W((-5.35,-18.7),(5.35,-18.7),[.28],1.2,1.6,4.2)  # south boarded vertical window
    W((-5.35,-18.7),(5.35,-18.7),[.62],1.9,2.6,3.7)  # later horizontal window
    W((-5.35,-18.7),(5.35,-18.7),[.85],1.1,.7,3.1,'door')  # glass door
    W((5.35,18.7),(-5.35,18.7),[.3,.7],1.15,1.78,4.35)
    W((-5.35,-18.7),(5.35,-18.7),[.5],.9,5.9,7.1,'disc')  # gable vent; no chimney/quoins/bands/brackets

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.2 m, total 8.0 m from Section 7 story count/dimensions + photo proportion; Overture height None (ML, checked not blindly used).",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",extras={"held":True,"heldReason":"stage-5 fix applied; pending independent re-judge","judgeScores":[3, 2.5, 2.5, 3, 3],"stage":5}))
if __name__=="__main__":
    main()
