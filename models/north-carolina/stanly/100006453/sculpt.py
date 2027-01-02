#!/usr/bin/env python3
"""Hall, Julius Clegg, House and Grounds (100006453), 343 North Second St., Albemarle.
Evidence: 1912-13 Colonial Revival brick house facing east: symmetrical three-bay two-story-with-attic main block, classically detailed entrance porch, modillion-block cornice, one-story south sun porch/parlor and one-story-with-attic rear ell (modelled as west ell mass; south porch resolved as glazed one-story projection in stage-5 fix). NPS PDFs are 1965-byte placeholders (not digitized); NC HPO nomination summary extract read, no photo viewed; dormers/chimneys inferred.
MATCH: Score 90.0 point-in-footprint, 258.8m2, margin 71.7 over neighbour. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0deg; rects/windows/features hand-specified below. No procedural generator."""
import math, sys
from pathlib import Path
REF="100006453"; NAME='Hall, Julius Clegg, House and Grounds'; GERS="19660b01-84a3-4ada-acc3-1a12f7cce32f"
ANG=0; EAVE=6.9; TOTAL=10.2
WALL=[0.58, 0.34, 0.27, 1]; ROOF=[0.32, 0.32, 0.34, 1]; ACCENT=[0.9, 0.88, 0.82, 1]; TEXTURE="brick"
ANCHOR=(-80.19810043,35.35560248)
FOOTPRINTS=[
 {'gersId': '19660b01-84a3-4ada-acc3-1a12f7cce32f', 'version': 4, 'outline': [[-80.1981122, 35.3555157], [-80.1980024, 35.3555121], [-80.1979941, 35.3556825], [-80.1981911, 35.3556888], [-80.198195, 35.3556093], [-80.1981078, 35.3556065], [-80.1981122, 35.3555157]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000700000012fccadead0c54c0765bd88981ad4140e3214212ac0c54c0886aa56b81ad4140431372efab0c54c038a1100187ad4140ee36b929af0c54c0d9c6e93587ad4140c4ce143aaf0c54c0a4d3049b84ad4140488556ccad0c54c05ddf878384ad414012fccadead0c54c0765bd88981ad4140",-80.19810043,35.35560248)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing (hand-specified rects from footprint plan)
    s.walls(-3,9.4,-6.0,9.2,0,6.9)  # main block; south strip is the sun porch
    s.roof_hip(-3,9.4,-6.0,9.2,6.9,9.6,inset=3.2,over=0.35)
    # Documented one-story south sun porch/parlor: glazed projection within
    # the original plan extent, shed roof below the upper south wall.
    s.walls(-1.5,9.4,-8.5,-6.0,0,3.35)
    s.roof_shed_v(-1.5,9.4,-8.7,-5.85,3.35,3.85,over=0.12)
    s.walls(-8.4,-3,-6,6,0,3.6)
    s.roof_gable(-8.4,-3,-6,6,3.6,5.6,axis='u',over=0.35)
    # Stage 2: openings / bay rhythm
    s.win(((9.4,-8.5),(9.4,9.2)),0.18,1.05,1.0,3.1,'rect')
    s.win(((9.4,-8.5),(9.4,9.2)),0.82,1.05,1.0,3.1,'rect')
    s.win(((9.4,-8.5),(9.4,9.2)),0.18,1.05,4.2,6.4,'rect')
    s.win(((9.4,-8.5),(9.4,9.2)),0.5,1.05,4.2,6.4,'rect')
    s.win(((9.4,-8.5),(9.4,9.2)),0.82,1.05,4.2,6.4,'rect')
    s.win(((9.4,-8.5),(9.4,9.2)),0.5,1.4,0.25,3.1,'door')
    for t in (0.2,0.5,0.8): s.win(((-1.5,-8.5),(9.4,-8.5)),t,2.2,0.7,3.0,'rect')  # sun-porch glazing
    s.win(((-1.5,-8.5),(-1.5,-6.0)),0.5,1.4,0.7,3.0,'rect')  # sun-porch west end
    s.win(((-3,-6.0),(9.4,-6.0)),0.3,1.0,4.2,6.4,'rect')  # upper south, above porch roof
    s.win(((-3,-6.0),(9.4,-6.0)),0.7,1.0,4.2,6.4,'rect')
    s.win(((-3,9.2),(9.4,9.2)),0.3,1.0,4.2,6.4,'rect')
    s.win(((-3,9.2),(9.4,9.2)),0.7,1.0,4.2,6.4,'rect')
    s.win(((-3,9.2),(9.4,9.2)),0.3,1.0,1.0,3.1,'rect')  # north ground row
    s.win(((-3,9.2),(9.4,9.2)),0.7,1.0,1.0,3.1,'rect')
    s.win(((-8.4,-6),(-8.4,6)),0.3,0.95,1.0,2.9,'rect')
    s.win(((-8.4,-6),(-8.4,6)),0.7,0.95,1.0,2.9,'rect')
    s.win(((-8.4,6),(-3,6)),0.5,0.95,1.0,2.9,'rect')  # rear ell side windows
    s.win(((-8.4,-6),(-3,-6)),0.5,0.95,1.0,2.9,'rect')
    # Stage 3: materials / documented features / refinement
    s.box(9.4,11.6,-2.4,2.4,3.4,3.62,mat='roof')  # classically detailed entrance porch roof
    [s.column(11.3,v,0,3.4,0.13) for v in (-2.1,-0.7,0.7,2.1)]
    s.band(-3,9.4,-6.0,9.2,6.55,6.9,mat='trim',off=0.09)  # modillion-block cornice
    s.dormer(3.2,7.6,'N',7.6,w=1.2,h=1.4); s.dormer(3.2,-5.0,'S',7.6,w=1.2,h=1.4)  # attic dormers inferred
    s.chimney(0,5,8.2,10.2,0.85,mat='wall'); s.chimney(0,-5,8.2,10.2,0.85,mat='wall')  # brick, not pale accent
    s.steps(((9.4,-8.5),(9.4,9.2)),0.5,w=2.4,top=0.45,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Heights from documented stories + footprint/Overture height where present; inference flagged in README.",photo_credit="No NPS photo viewed (not digitized); see README evidence")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
