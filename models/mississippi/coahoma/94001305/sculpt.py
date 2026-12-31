#!/usr/bin/env python3
"""Prairie Plantation House (94001305), 1545 Old River Rd., Clarksdale.
Evidence: C.1848 one-story single-pile two-room/centre-hall hipped-roof brick house, inside-end chimneys, original west facade central double-leaf door flanked by two windows each side, 1911 Neo-Classical porch central bay with six Tuscan columns, flat roof, denticulated cornice, small bracketed roof gable, corbeled chimneys; 1851 wood-frame rear ell with cross-hall south entrance and similar six-column porch/pergolas, late-19th-c. kitchen/dining wing perpendicular at east end and master bedroom wing north (wings beyond chosen core footprint, flagged).
MATCH: Nearest footprint, score 27.3, dist 12.7m, 116.8m2, 15.4x9.0m: original brick core only. 90.6m2 footprint 26.3m away rejected as dependency; 213.7m2 footprint 64.8m away not claimed without convergence. Ell/wings not in footprint, flagged.
Frame: u width 15.4m at 90deg, v depth 9.0m, front facade at +v.
Anchor = footprint ring vertex-mean, never NRHP point. No procedural generator;
explicit dimensions from evidence above. Status held; stage-5 fix round pending re-judge."""
import math, sys
from pathlib import Path
REF="94001305"; NAME="Prairie Plantation House"; GERS="d0c0ca29-2611-4f13-9699-bedc4d415241"
ANG=90; EAVE=4.8; TOTAL=7.6; W=15.4; D=9.0
WALL=[0.6, 0.4, 0.3, 1]; ROOF=[0.42, 0.42, 0.44, 1]; ACCENT=[0.9, 0.88, 0.82, 1]; TEXTURE="brick"
ANCHOR=(-90.65372994, 34.30634622)
FOOTPRINTS=[
 {
  "gersId": "d0c0ca29-2611-4f13-9699-bedc4d415241",
  "version": 4,
  "outline": [
   [
    -90.6536908,
    34.3062897
   ],
   [
    -90.6536386,
    34.3063357
   ],
   [
    -90.6537233,
    34.3064014
   ],
   [
    -90.6537367,
    34.3063896
   ],
   [
    -90.6537738,
    34.3064183
   ],
   [
    -90.6538273,
    34.3063712
   ],
   [
    -90.6537517,
    34.3063126
   ],
   [
    -90.6537343,
    34.3063279
   ],
   [
    -90.6537101,
    34.3063091
   ],
   [
    -90.6537128,
    34.3063067
   ],
   [
    -90.6536908,
    34.3062897
   ]
  ]
 }
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b0000008decef11d6a956c0034d3a8034274140ce99fe36d5a956c0738c1a02362741408688409ad6a956c06c393c29382741407aac74d2d6a956c0d2ea3fc637274140d37e106ed7a956c0adb200b738274140d9ae754ed8a956c0d837e62b3727414015cd5e11d7a956c026ad53403527414080b163c8d6a956c01a2dacc0352741402724e362d6a956c0cd7bf72235274140803e366ed6a956c0d985d50e352741408decef11d6a956c0034d3a8034274140",-90.65372994,34.30634622)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-W2,W2,-D2,D2-2.2,0,EAVE)
    s.roof_hip(-W2,W2,-D2,D2-2.2,EAVE,TOTAL,3.6,over=.45)
    s.walls(-5,5,-D2-6,-D2,0,4.2)               # rear ell (indicative, beyond footprint)
    s.roof_gable(-5,5,-D2-6,-D2,4.2,6.4,axis='v',over=.3)
    Lf=((-W2,-D2),(-W2,D2-2.2)); Rt=((W2,D2-2.2),(W2,-D2))
    Fm=((-W2,D2-2.2),(W2,D2-2.2))
    for t in (.13,.31,.69,.87): s.win(Fm,t,1.05,1.3,3.9)
    s.win(Fm,.5,1.6,0,3.5,'door')
    for seg in (Lf,Rt):
        for t in (.35,.7): s.win(seg,t,.95,1.3,3.8)
    for t in (.3,.7): s.win(((-5,-D2-6),(5,-D2-6)),t,.95,1.3,3.7)
    s.box(-4.2,4.2,D2-2.2,D2+.6,4.15,4.45,mat='trim')   # Neo-Classical porch, flat roof
    for i in range(6): s.column(-3.8+i*1.52,D2+.3,0,4.15,.16)  # six Tuscan columns
    s.brackets(((-4.2,D2+.62),(4.2,D2+.62)),4.15,n=11)  # denticulated porch cornice
    s.roof_gable(-1.7,1.7,D2-3.1,D2+.45,5.35,6.75,axis='v',over=.16)  # bracketed roof gable
    s.brackets(((-1.7,D2+.45),(1.7,D2+.45)),5.35,n=5)
    s.win(((-1.7,D2+.45),(1.7,D2+.45)),.5,.85,5.5,6.25,'arch')
    # Documented ell wings, modelled with flagged indicative placement beyond
    # the core-only footprint (existence documented; exact placement inferred).
    s.walls(5,11.5,-D2-6,-D2-1.2,0,4.0)                 # kitchen/dining wing, perpendicular at ell end
    s.roof_gable(5,11.5,-D2-6,-D2-1.2,4.0,6.1,axis='u',over=.3)
    s.walls(-10.5,-5,-D2-5.2,-D2-.6,0,4.0)              # master bedroom wing
    s.roof_gable(-10.5,-5,-D2-5.2,-D2-.6,4.0,6.1,axis='u',over=.3)
    for seg in (((5,-D2-6),(11.5,-D2-6)),((-10.5,-D2-5.2),(-5,-D2-5.2))):
        for t in (.25,.5,.75): s.win(seg,t,.95,1.25,3.65)
    s.win(((-5,-D2-6),(5,-D2-6)),.5,1.5,0,3.4,'door')   # ell cross-hall south entrance
    for i in range(6): s.column(-3.8+i*1.52,-D2-6.55,0,3.55,.13)  # ell porch/pergola columns
    for i in range(7): s.box(-4.4+i*1.45,-4.15+i*1.45,-D2-7.0,-D2-5.9,3.55,3.72,mat='trim')  # pergola beams
    for u in (-W2+1.2,W2-1.2): s.chimney(u,-1,6.2,8.3,.75)
    s.band(-W2,W2,-D2,D2-2.2,4.5,4.8,mat='trim',off=.08)
    s.steps(((-4.2,D2+.6),(4.2,D2+.6)),.5,w=2.6,top=.45,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.8m/total 7.6m from nomination form/photo proportion/footprint; Overture height not relied on.",photo_credit="NRHP nomination Text/Photos PDF (see README evidence label)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
