#!/usr/bin/env python3
"""Elmwood Plantation (72000963), E of Gatesville near jct. of SR 1400 and NC 37, Gatesville.
Evidence: c.1822 two-story three-bay Federal frame house, side-hall plan, two-story two-bay rectangular side wing; separate gambrel-roof frame kitchen not modelled. NPS PDFs not digitized; web text extract only, no photo viewed; porch/chimneys/colors inferred.
MATCH: Only candidate, 27.7m from NRHP point, score 12.3, 367.8m2; published coordinates 36.394167,-76.699444 fall at this footprint, and plan size fits main block+wing. Reassigned by coordinate/size convergence despite >25m point offset. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at -15deg; rects/windows/features hand-specified below. No procedural generator."""
import math, sys
from pathlib import Path
REF="72000963"; NAME='Elmwood Plantation'; GERS="e1e7cca6-dfc0-48bc-a545-319e097e76c1"
ANG=-15; EAVE=6.2; TOTAL=9.0
WALL=[0.94, 0.92, 0.85, 1]; ROOF=[0.38, 0.37, 0.36, 1]; ACCENT=[0.55, 0.35, 0.28, 1]; TEXTURE="wood"
ANCHOR=(-76.69955200,36.39411780)
FOOTPRINTS=[
 {'gersId': 'e1e7cca6-dfc0-48bc-a545-319e097e76c1', 'version': 4, 'outline': [[-76.69942, 36.394049], [-76.699385, 36.394157], [-76.69955, 36.394192], [-76.699552, 36.394185], [-76.6997, 36.394217], [-76.699731, 36.394123], [-76.699591, 36.394093], [-76.699602, 36.39406], [-76.699499, 36.394038], [-76.69949, 36.394064], [-76.69942, 36.394049]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b000000c68a1a4cc32c53c0c10298327032424008944db9c22c53c0a73e90bc73324240adfa5c6dc52c53c0232c2ae2743242407d76c075c52c53c071c971a774324240b84082e2c72c53c07c43e1b375324240d53f8864c82c53c0fbcc599f72324240dc645419c62c53c0904ab1a371324240d68d7747c62c53c0b554de8e703242406c257497c42c53c0cdb051d66f3242404278b471c42c53c0f6436cb070324240c68a1a4cc32c53c0c102983270324240",-76.69955200,36.39411780)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing (hand-specified rects from footprint plan)
    s.walls(-14,6,-6,6,0,6.2)
    s.roof_gable(-14,6,-6,6,6.2,9.0,axis='u',over=0.35)
    s.walls(6,15,-5,5,0,6.2)
    s.roof_gable(6,15,-5,5,6.2,8.6,axis='u',over=0.35)
    # Stage 2: openings / bay rhythm
    s.win(((-14,-6),(6,-6)),0.2,1.0,1.0,3.0,'rect')
    s.win(((-14,-6),(6,-6)),0.5,1.0,1.0,3.0,'rect')
    s.win(((-14,-6),(6,-6)),0.8,1.0,1.0,3.0,'rect')
    s.win(((-14,-6),(6,-6)),0.2,1.0,3.9,5.8,'rect')
    s.win(((-14,-6),(6,-6)),0.5,1.0,3.9,5.8,'rect')
    s.win(((-14,-6),(6,-6)),0.8,1.0,3.9,5.8,'rect')
    s.win(((6,-5),(15,-5)),0.3,1.0,1.0,3.0,'rect')
    s.win(((6,-5),(15,-5)),0.7,1.0,1.0,3.0,'rect')
    s.win(((6,-5),(15,-5)),0.3,1.0,3.9,5.8,'rect')
    s.win(((6,-5),(15,-5)),0.7,1.0,3.9,5.8,'rect')
    s.win(((-14,6),(6,6)),0.25,1.0,1.0,3.0,'rect')
    s.win(((-14,6),(6,6)),0.5,1.0,1.0,3.0,'rect')
    s.win(((-14,6),(6,6)),0.75,1.0,1.0,3.0,'rect')
    s.win(((15,-5),(15,5)),0.5,0.9,3.9,5.8,'rect')
    # Stage 3: materials / documented features / refinement
    s.box(-9,-1,-8.0,-6,3.2,3.38,mat='roof')  # front porch, inferred
    [s.column(u,-7.7,0,3.2,0.09) for u in (-8.6,-5,-1.4)]
    s.chimney(-13.2,0,6.0,9.4,0.9,mat='accent'); s.chimney(14.2,0,6.0,9.0,0.9,mat='accent')  # end chimneys inferred
    s.band(-14,6,-6,6,5.95,6.2,mat='trim',off=0.05)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Heights from documented stories + footprint/Overture height where present; inference flagged in README.",photo_credit="No NPS photo viewed (not digitized); see README evidence")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
