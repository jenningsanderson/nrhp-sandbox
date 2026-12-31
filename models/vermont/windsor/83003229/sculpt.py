#!/usr/bin/env python3
"""Aiken Stand Complex (83003229), Barnard, Windsor County, VT.
Evidence: Aiken Stand: c.1805 stagecoach tavern, 2.5-story Federal clapboard, central chimney, five-bay facade, 30x24ft five-by-two-bay plan (Section 7).
Evidence: c.1835 1.5-story five-bay Cape/Classic Cottage auxiliary, asbestos shingles; small outbuildings non-contributing.
Evidence: Sheet-metal gable roof, rubble stone foundation, paired gable windows. Photos viewed.
Match: weak reassigned by exact name: 672804a9 'Aiken Stand Complex' 53m; nearer 317m2 footprint is barn/auxiliary cluster, rejected as principal. Chosen 672804a9-76b8-446b-8b68-525c341858bc score 25.0 dist 53.0m.
Footprint problem: assumptive-flagged; footprint 11x10.6m larger than documented tavern 9.1x7.3m, auxiliary not modelled, flagged
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -89.3 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1 massing, stage-2 identity/openings,
stage-3 candidate judged HELD; stage-5 fix round applied
(pending independent re-judge, no self-score)."""
import sys
from pathlib import Path
REF="83003229"; NAME='Aiken Stand Complex'; GERS="672804a9-76b8-446b-8b68-525c341858bc"
ANG=-89.3; EAVE=6.2; TOTAL=9.2
WALL=[0.92, 0.9, 0.85]; ROOF=[0.45, 0.47, 0.46]; ACCENT=[0.55, 0.3, 0.22]; TEXTURE="clapboard"
ANCHOR=(-72.59067242500001, 43.73301435)
FOOTPRINTS=[
 {'gersId': '672804a9-76b8-446b-8b68-525c341858bc', 'version': 1, 'outline': [[-72.5906073, 43.7330645], [-72.5907392, 43.7330633], [-72.5907376, 43.7329642], [-72.5906056, 43.7329654], [-72.5906073, 43.7330645]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000d9918f82cc2552c0e6adba0ed5dd4540c61dcaabce2552c0ecb2a904d5dd45401f2114a5ce2552c0c4115ac5d1dd454068356e7bcc2552c0be0c6bcfd1dd4540d9918f82cc2552c0e6adba0ed5dd4540",-72.59067242500001,43.73301435)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # massing (footprint-rooted)
    s.walls(-4.55,4.55,-5.3,2.0,0,6.2)
    s.roof_gable(-4.55,4.55,-5.3,2.0,6.2,9.2,axis='u')
    # openings / identity features
    W(((-4.55,-5.3),(4.55,-5.3)),[0.1, 0.3, 0.7, 0.9],0.95,1.0,3.0)
    W(((4.55,2.0),(-4.55,2.0)),[0.1, 0.3, 0.5, 0.7, 0.9],0.95,1.0,3.0)
    W(((-4.55,2.0),(-4.55,-5.3)),[0.28, 0.72],0.95,1.0,3.0)
    W(((4.55,-5.3),(4.55,2.0)),[0.28, 0.72],0.95,1.0,3.0)
    W(((-4.55,-5.3),(4.55,-5.3)),[0.1, 0.3, 0.5, 0.7, 0.9],0.95,3.9,5.9)
    W(((4.55,2.0),(-4.55,2.0)),[0.1, 0.3, 0.5, 0.7, 0.9],0.95,3.9,5.9)
    W(((-4.55,2.0),(-4.55,-5.3)),[0.38, 0.62],0.8,4.6,6.4)
    W(((4.55,-5.3),(4.55,2.0)),[0.38, 0.62],0.8,4.6,6.4)
    s.win(((-4.55,-5.3),(4.55,-5.3)),0.5,1.25,0.25,2.85,'door')
    s.chimney(0,-1.65,8.4,10.5,w=1.1,mat='accent')
    # materials / refinement
    s.band(-4.55,4.55,-5.3,2.0,5.7,6.2,mat='trim',off=0.09)

    # stage-5 fix: documented tavern plan + auxiliary cottage (massing and
    # fenestration of the tavern are re-specified in the replacements)
    for u in (-0.95,0.95): s.box(u-0.14,u+0.14,-5.58,-5.28,0,3.3,mat='trim')
    s.box(-1.25,1.25,-5.62,-5.26,3.3,3.62,mat='trim')
    s.win(((-4.55,-5.34),(4.55,-5.34)),0.5,1.2,2.85,3.65,'arch')
    s.band(-4.55,4.55,-5.3,2.0,0,0.6,mat='accent',off=0.1)
    s.walls(6.2,15.3,-4.6,1.4,0,3.3,mat='trim')
    s.roof_gable(6.2,15.3,-4.6,1.4,3.3,5.6,axis='u',gable='trim')
    for t in (0.12,0.32,0.68,0.88):
        s.win(((6.2,-4.62),(15.3,-4.62)),t,0.9,0.95,2.7)
        s.win(((15.3,1.42),(6.2,1.42)),t,0.9,0.95,2.7)
    s.win(((6.2,-4.62),(15.3,-4.62)),0.5,1.1,0.2,2.65,'door')
    s.win(((15.32,-4.6),(15.32,1.4)),0.5,0.85,3.7,4.9)
    s.chimney(10.75,-1.6,5.0,6.5,w=0.75,mat='accent')
    s.steps(((-2.0,-5.75),(2.0,-5.75)),0.5,w=2.0,top=0.45,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.2m/ridge 9.2m; Overture height 6.2m under-read.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
