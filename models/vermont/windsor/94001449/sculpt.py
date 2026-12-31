#!/usr/bin/env python3
"""Marsh, Charles, Law Office (94001449), Woodstock, Windsor County, VT.
Evidence: Modest one-story clapboard vernacular law office: 3x1-bay main block c.27x18ft, 3-bay-deep ell c.12x20ft, 3x2-bay wing c.16x16ft (Section 7).
Evidence: Hip roof cedar boards asphalt shingles, three-bay south facade entrance left bay, gabled hood on outriggers, one-bay east/west facades centered window.
Evidence: c.1920 shiplap garage rear separate. Photos viewed.
Match: weak reassigned by size: e22c9295 (111m2) matches documented blocks; top 1252m2 footprint is merged neighbours, rejected. Chosen e22c9295-7b2c-43af-9703-d835a4cc86b5 score 17.0 dist 23.0m.
Footprint problem: assumptive-flagged reassignment (score 17.0, 23m); plan steps modelled, flagged
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 84.2 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1 massing, stage-2 identity/openings,
stage-3 candidate judged HELD; stage-5 fix round applied
(pending independent re-judge, no self-score)."""
import sys
from pathlib import Path
REF="94001449"; NAME='Marsh, Charles, Law Office'; GERS="e22c9295-7b2c-43af-9703-d835a4cc86b5"
ANG=84.2; EAVE=3.6; TOTAL=5.8
WALL=[0.92, 0.9, 0.85]; ROOF=[0.34, 0.33, 0.32]; ACCENT=[0.16, 0.2, 0.24]; TEXTURE="clapboard"
ANCHOR=(-72.50606499999999, 43.62657066666667)
FOOTPRINTS=[
 {'gersId': 'e22c9295-7b2c-43af-9703-d835a4cc86b5', 'version': 1, 'outline': [[-72.50613, 43.626502], [-72.50603, 43.626495], [-72.506022, 43.626555], [-72.506057, 43.626557], [-72.506043, 43.626655], [-72.506108, 43.62666], [-72.50613, 43.626502]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000070000009161156f642052c07670b03731d04540df32a7cb622052c0c30df8fc30d045409e4319aa622052c0991249f432d045405c3ae63c632052c0390a100533d04540aad72d02632052c0fc6f253b36d045409d0fcf12642052c00edb166536d045409161156f642052c07670b03731d04540",-72.50606499999999,43.62657066666667)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # massing (footprint-rooted)
    s.walls(-8.1,0.1,-3.7,1.8,0,3.4)
    s.roof_hip(-8.1,0.1,-3.7,1.8,3.4,5.0,2.0)
    s.walls(0.1,3.8,-1.7,4.4,0,3.1,mat='trim')
    s.roof_gable(0.1,3.8,-1.7,4.4,3.1,4.7,axis='v',gable='trim')
    s.walls(4.6,9.5,-0.8,4.1,0,3.2)
    s.roof_hip(4.6,9.5,-0.8,4.1,3.2,4.9,1.8)
    # openings / identity features
    W(((-8.1,-3.7),(0.1,-3.7)),[0.5, 0.833],0.95,1.0,2.9)
    W(((0.1,1.8),(-8.1,1.8)),[0.2, 0.5, 0.8],0.95,1.0,2.9)
    W(((-8.1,1.8),(-8.1,-3.7)),[0.5],0.95,1.0,2.9)
    W(((0.1,-3.7),(0.1,1.8)),[0.5],0.95,1.0,2.9)
    W(((4.6,-0.8),(9.5,-0.8)),[0.28, 0.72],0.95,1.0,2.8)
    W(((9.5,4.1),(4.6,4.1)),[0.28, 0.72],0.95,1.0,2.8)
    W(((0.1,4.4),(3.8,4.4)),[0.5],0.9,1.0,2.75)
    W(((9.5,-0.8),(9.5,4.1)),[0.5],0.95,1.0,2.8)
    s.win(((-8.1,-3.7),(0.1,-3.7)),0.167,1.2,0.25,2.85,'door')
    s.chimney(1.95,1.35,4.2,5.7,w=0.6,mat='accent')
    # materials / refinement
    s.band(-8.1,0.1,-3.7,1.8,3.05,3.4,mat='trim',off=0.07)

    # stage-5 fix: documented blocks (replacements), hood on outriggers
    s.roof_gable(-7.55,-5.15,-4.85,-3.7,3.05,3.95,axis='v',gable='trim',over=0.1)
    for i in range(3):
        for u in (-7.35,-5.35):
            s.box(u-0.09,u+0.09,-4.75+i*0.32,-4.55+i*0.32,2.35+i*0.24,2.58+i*0.24,mat='trim')
    s.band(-8.1,0.1,-3.7,1.8,0,0.5,mat='accent',off=0.09)
    for u,v in ((-8.1,-3.7),(0.1,-3.7),(-8.1,1.8),(0.1,1.8)):
        s.box(u-0.13,u+0.13,v-0.13,v+0.13,0,3.4,mat='trim')
    s.steps(((-7.6,-5.0),(-5.1,-5.0)),0.5,w=1.9,top=0.45,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 3.6m/hip 5.8m one story; Overture height 4.6m.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
