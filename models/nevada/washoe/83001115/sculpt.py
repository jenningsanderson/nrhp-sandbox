#!/usr/bin/env python3
"""First United Methodist Church (W. 1st and West Sts., Reno).
Evidence: 1925-26 Gothic Revival poured-concrete cathedral, modified-U complex with parish house/connecting wing, large gabled nave, cross gable north, tower with two upper tiers of open arches ~four stories at inside corner, heavy corner piers, south arched entry under three stained-glass panels in pointed arch, east tall arched stained-glass panels over aisle (Section 7; photo south elevation). Model cathedral+wing massing only.
MATCH: ACCEPT top: score 108.6, point-in, name match, 869 m2 complex footprint.
Frame u at 12 deg from east (facade-parallel), v 90 deg CCW, front -v;
anchor = footprint ring vertex-mean, never the NRHP point.
No procedural generator; explicit dimensions from evidence above.
Stage 3 of 3 (1 massing, 2 openings/features, 3 materials candidate)."""
import math, sys
from pathlib import Path
REF="83001115"; NAME="First United Methodist Church"; GERS="31b4fe39-6bff-4038-a519-d551ee52ecb1"
ANG=12; EAVE=11.0; TOTAL=16.5
WALL=[0.78, 0.72, 0.62, 1]; ROOF=[0.3, 0.28, 0.26, 1]; ACCENT=[0.35, 0.3, 0.42, 1]; TEXTURE="ashlar"
ANCHOR=(-119.81593243809523, 39.52530710952381)
FOOTPRINTS=[
 {'gersId': '31b4fe39-6bff-4038-a519-d551ee52ecb1', 'version': 1, 'outline': [[-119.8159419, 39.5254615], [-119.816249, 39.5254028], [-119.8161945, 39.5252339], [-119.8161583, 39.5252408], [-119.8161502, 39.5252159], [-119.8160356, 39.5252379], [-119.8160524, 39.5252899], [-119.816015, 39.525297], [-119.8160229, 39.5253213], [-119.8159184, 39.5253413], [-119.8159106, 39.5253171], [-119.8158945, 39.5253173], [-119.8158631, 39.5252197], [-119.8158299, 39.5252261], [-119.815827, 39.5252171], [-119.8157434, 39.5252331], [-119.8157463, 39.5252421], [-119.8157133, 39.5252484], [-119.8157768, 39.5254455], [-119.815762, 39.5254484], [-119.8157761, 39.5254922], [-119.8159419, 39.5254615]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000016000000e9fb5f6438f45dc04fe78a5242c343402219726c3df45dc0099d216640c34340342bdb873cf45dc012a04bdd3ac34340f9b605f03bf45dc02f432d173bc34340ed670cce3bf45dc06beb4c463ac34340cb9761ed39f45dc0538fd9fe3ac34340a174d8333af45dc0a5b50eb33cc34340e882fa9639f45dc0edd79dee3cc343405f121db839f45dc034b275ba3dc34340190dcf0138f45dc07b5e3b623ec343406cdd17e137f45dc0c9433a973dc343401f9f909d37f45dc0f2c2e7983dc34340d820dd1937f45dc0835b2d663ac3434055e69c8e36f45dc0b840dd9b3ac34340670c738236f45dc065e65d503ac34340623bce2335f45dc06ba395d63ac343405015f82f35f45dc0befd14223bc34340629a8ea534f45dc05f23ee563bc343407935e5af35f45dc0492a53cc41c3434074d4d17135f45dc026dea6e441c34340f096f5ac35f45dc0cca6125443c34340e9fb5f6438f45dc04fe78a5242c34340",-119.81593243809523,39.52530710952381)
T,_th=uv_transform(ANG)
# Stage-5 fix (5772031a-b432-4d3e-9e80-e8765ca1ca58): Nave + north cross gable + lower parish wing + inside-corner tower with two open-arch tiers, pointed-arch entry/3 stained panels, east tall panels, corner piers.

def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,k='rect'):
        for t in ts: s.win((p,q),t,w,h0,h1,k)

    # nave + cross gable + inside-corner tower + parish wing (was 39x27 3-floor slab)
    s.box(-16,10,-13,13,0,.45,mat='trim')
    s.walls(-15.7,2,-12.7,12.7,.45,10.5); s.roof_gable(-15.7,2,-12.7,12.7,10.5,14.2,axis='v',over=.45)  # gabled nave
    s.walls(-15.7,6,6,12.7,.45,10.0); s.roof_gable(-15.7,6,6,12.7,10.0,13.4,axis='u',over=.45)  # cross gable north
    s.walls(2,12,-12.7,2,.45,7.5); s.roof_gable(2,12,-12.7,2,7.5,10.0,axis='v',over=.4)  # parish/connecting wing, lower
    s.walls(2,7,2,7,.45,15.5)  # tower at inside corner, ~4 stories
    s.box(1.8,7.2,1.8,7.2,15.5,16.0,mat='trim'); s.pyramid(4.5,4.5,2.2,2.2,16.0,17.6)
    for h in (10.8,13.2):  # two upper tiers of open arches
        W((2,2),(7,2),[.3,.7],1.0,h,h+1.9,'gothic'); W((7,2),(7,7),[.3,.7],1.0,h,h+1.9,'gothic')
    W((-15.7,-12.7),(2,-12.7),[.5],2.2,.45,4.2,'gothic')  # south arched entry
    W((-15.7,-12.75),(2,-12.75),[.38,.5,.62],1.1,4.6,8.6,'gothic')  # three stained panels in pointed arch
    W((2,-12.7),(2,12.7),[.2,.4,.6,.8],1.6,2.2,8.8,'gothic')  # east tall stained panels over aisle
    W((-15.7,12.7),(-15.7,-12.7),[.25,.5,.75],1.5,2.2,8.8,'gothic')
    W((2,-12.7),(12,-12.7),[.3,.7],1.3,1.2,3.6,'gothic'); W((2,-12.7),(12,-12.7),[.3,.7],1.3,4.6,6.8,'gothic')
    for (u,v) in [(-15.7,-12.7),(2,-12.7),(-15.7,12.7),(6,12.7)]:  # heavy corner piers/buttresses
        s.box(u-.55,u+.55,v-.55,v+.55,.45,9.5,mat='wall')
    s.steps(((-15.7,-12.7),(2,-12.7)),.5,w=3.4,top=.45,n=4)

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 11.0 m, total 16.5 m from Section 7 story count/dimensions + photo proportion; Overture height None (ML, checked not blindly used).",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",extras={"held":True,"heldReason":"stage-5 fix applied; pending independent re-judge","judgeScores":[2, 2, 2.5, 3, 2.5],"stage":5}))
if __name__=="__main__":
    main()
