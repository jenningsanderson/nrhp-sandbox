#!/usr/bin/env python3
"""Snugs, Isaiah Wilson, House, and Marks House (95000190), 112 N. Third St., Albemarle.
Evidence: Isaiah Wilson Snuggs House: two-story three-bay frame dwelling (1852 log core, second story mid-1880s), two-room kitchen/dining ell, c.1874-replica front porch built 1975; Freeman-Marks House behind it is second contributing house, not modelled in this footprint. NPS PDFs not digitized; county museum + web extracts read, no photo viewed; west front inferred (faces N Third St).
MATCH: Rejected point-in-footprint 230.3m2 north (score 90) as wrong building: Overture names this 162.0m2 footprint 'Snuggs House' and adjacent 83.7m2 'Freeman-Marks House' behind it, matching documented two-house lot. Name convergence overrides erroneous NRHP point 30.1m north. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0deg; rects/windows/features hand-specified below. No procedural generator."""
import math, sys
from pathlib import Path
REF="95000190"; NAME='Snugs, Isaiah Wilson, House, and Marks House'; GERS="fba60030-a4a3-448c-9bbb-0f33c96314ff"
ANG=0; EAVE=6.2; TOTAL=9.4
WALL=[0.94, 0.92, 0.85, 1]; ROOF=[0.36, 0.36, 0.38, 1]; ACCENT=[0.58, 0.37, 0.3, 1]; TEXTURE="wood"
ANCHOR=(-80.19603138,35.35075685)
FOOTPRINTS=[
 {'gersId': 'fba60030-a4a3-448c-9bbb-0f33c96314ff', 'version': 4, 'outline': [[-80.1959631, 35.3508126], [-80.1961292, 35.3508148], [-80.1961313, 35.3507093], [-80.1960006, 35.3507076], [-80.1959998, 35.3507486], [-80.1959643, 35.3507482], [-80.1959631, 35.3508126]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000426ed0a88a0c54c02a03626de7ac41409af27c618d0c54c0f579d67fe7ac414035ce4b6a8d0c54c097f3d60ae4ac4140c5bf19468b0c54c0b53a94fce3ac414071c1be428b0c54c0140f8354e5ac4140bfebd8ad8a0c54c0c0102851e5ac4140426ed0a88a0c54c02a03626de7ac4140",-80.19603138,35.35075685)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing (hand-specified rects from footprint plan)
    s.walls(-9,6.2,-5.4,6.4,0,6.2)
    s.roof_gable(-9,6.2,-5.4,6.4,6.2,8.8,axis='u',over=0.35)
    # Stage 2: openings / bay rhythm
    s.win(((-9,-5.4),(-9,6.4)),0.22,1.0,1.0,3.0,'rect')
    s.win(((-9,-5.4),(-9,6.4)),0.5,1.0,1.0,3.0,'rect')
    s.win(((-9,-5.4),(-9,6.4)),0.78,1.0,1.0,3.0,'rect')
    s.win(((-9,-5.4),(-9,6.4)),0.22,1.0,3.9,5.8,'rect')
    s.win(((-9,-5.4),(-9,6.4)),0.5,1.0,3.9,5.8,'rect')
    s.win(((-9,-5.4),(-9,6.4)),0.78,1.0,3.9,5.8,'rect')
    s.win(((-9,-5.4),(-9,6.4)),0.5,1.2,0.25,2.95,'door')
    s.win(((-9,-5.4),(6.2,-5.4)),0.3,0.95,1.0,3.0,'rect')
    s.win(((-9,-5.4),(6.2,-5.4)),0.65,0.95,1.0,3.0,'rect')
    s.win(((-9,6.4),(6.2,6.4)),0.3,0.95,3.9,5.8,'rect')
    s.win(((-9,6.4),(6.2,6.4)),0.65,0.95,3.9,5.8,'rect')
    s.win(((6.2,-5.4),(6.2,6.4)),0.35,0.95,1.0,3.0,'rect')
    s.win(((6.2,-5.4),(6.2,6.4)),0.65,0.95,1.0,3.0,'rect')
    # Stage 3: materials / documented features / refinement
    s.box(-11.2,-9,-4.6,4.6,3.25,3.45,mat='roof')  # c.1874-replica front porch (west)
    [s.column(-10.9,v,0,3.25,0.09) for v in (-4.2,-1.4,1.4,4.2)]
    s.chimney(4.5,0,7.2,9.4,0.85,mat='accent'); s.chimney(-6,0,7.2,9.4,0.85,mat='accent')  # chimneys inferred
    s.steps(((-9,-5.4),(-9,6.4)),0.5,w=2.0,top=0.4,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Heights from documented stories + footprint/Overture height where present; inference flagged in README.",photo_credit="No NPS photo viewed (not digitized); see README evidence")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
