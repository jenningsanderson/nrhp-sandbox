#!/usr/bin/env python3
"""Reid's Grove School (11000621), 931 Main St., Gatesville.
Evidence: 1927 Rosenwald school: one-story side-gable frame school with prominent projecting single-bay gabled wing; vinyl siding, asphalt roof, brick/concrete foundation (NARA nomination text extract). NPS PDFs not digitized; no photo viewed, window rhythm inferred from Rosenwald type + footprint wing.
MATCH: Nearest 21.0m, score 19.0, 293.2m2, footprint plan (main block + projecting wing) matches documented form; 203m2 neighbour rejected (no wing). Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0deg; rects/windows/features hand-specified below. No procedural generator."""
import math, sys
from pathlib import Path
REF="11000621"; NAME="Reid's Grove School"; GERS="a4e340a4-3de1-4d4c-aa08-a66fa9da827a"
ANG=0; EAVE=3.9; TOTAL=6.6
WALL=[0.92, 0.91, 0.86, 1]; ROOF=[0.3, 0.3, 0.32, 1]; ACCENT=[0.2, 0.25, 0.3, 1]; TEXTURE="wood"
ANCHOR=(-76.75763526,36.41836922)
FOOTPRINTS=[
 {'gersId': 'a4e340a4-3de1-4d4c-aa08-a66fa9da827a', 'version': 2, 'outline': [[-76.7575691, 36.4184169], [-76.757574, 36.4184739], [-76.7576576, 36.4184692], [-76.7576546, 36.4184122], [-76.7577215, 36.4184082], [-76.7577224, 36.4183703], [-76.7577342, 36.4183711], [-76.7577283, 36.4183117], [-76.7577146, 36.4183117], [-76.7577185, 36.4182698], [-76.7575288, 36.4182722], [-76.7575347, 36.418337], [-76.7576055, 36.4183362], [-76.7576084, 36.4183647], [-76.7575416, 36.4183655], [-76.7575504, 36.4184169], [-76.7575691, 36.4184169]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000011000000733d1b037c3053c0fecb5aaf8e3542403293a8177c3053c0635d818d9035424037644d767d3053c00f311466903542407e2ab8697d3053c0ab9fed878e354240787e51827e3053c06ab05f668e35424096dc17867e3053c0110f72288d354240e30396b77e3053c0b80b282f8d3542403cf0d69e7e3053c05f84df3c8b354240e9ac60657e3053c05f84df3c8b354240bf44bc757e3053c0c5f363dd89354240cd71135a7b3053c0b9e985f1893542407385d2727b3053c077da1a118c3542404371c79b7c3053c0d0dd640a8c354240314bf1a77c3053c0822678f98c3542400257c38f7b3053c029232e008d3542409744acb47b3053c0fecb5aaf8e354240733d1b037c3053c0fecb5aaf8e354240",-76.75763526,36.41836922)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing (hand-specified rects from footprint plan)
    s.walls(-8.6,9.2,-10.8,-0.4,0,3.9)
    s.roof_gable(-8.6,9.2,-10.8,-0.4,3.9,6.4,axis='u',over=0.35)
    s.walls(-2,5.6,-0.4,11.4,0,3.9)
    s.roof_gable(-2,5.6,-0.4,11.4,3.9,6.6,axis='v',over=0.35)
    # Stage 2: openings / bay rhythm
    s.win(((-8.6,-10.8),(9.2,-10.8)),0.12,1.15,1.1,3.3,'rect')
    s.win(((-8.6,-10.8),(9.2,-10.8)),0.3,1.15,1.1,3.3,'rect')
    s.win(((-8.6,-10.8),(9.2,-10.8)),0.7,1.15,1.1,3.3,'rect')
    s.win(((-8.6,-10.8),(9.2,-10.8)),0.88,1.15,1.1,3.3,'rect')
    s.win(((-8.6,-10.8),(9.2,-10.8)),0.5,1.3,0.2,2.9,'door')
    s.win(((9.2,-10.8),(9.2,-0.4)),0.3,1.1,1.1,3.3,'rect')
    s.win(((9.2,-10.8),(9.2,-0.4)),0.7,1.1,1.1,3.3,'rect')
    s.win(((-8.6,-10.8),(-8.6,-0.4)),0.3,1.1,1.1,3.3,'rect')
    s.win(((-8.6,-10.8),(-8.6,-0.4)),0.7,1.1,1.1,3.3,'rect')
    s.win(((5.6,-0.4),(5.6,11.4)),0.25,1.15,1.1,3.3,'rect')
    s.win(((5.6,-0.4),(5.6,11.4)),0.5,1.15,1.1,3.3,'rect')
    s.win(((5.6,-0.4),(5.6,11.4)),0.75,1.15,1.1,3.3,'rect')
    s.win(((-2,-0.4),(-2,11.4)),0.25,1.15,1.1,3.3,'rect')
    s.win(((-2,-0.4),(-2,11.4)),0.5,1.15,1.1,3.3,'rect')
    s.win(((-2,-0.4),(-2,11.4)),0.75,1.15,1.1,3.3,'rect')
    s.win(((-2,11.4),(5.6,11.4)),0.5,1.0,1.4,3.2,'rect')
    # Stage 3: materials / documented features / refinement
    s.box(-1.2,1.2,-12.2,-10.8,2.95,3.12,mat='roof')  # entry hood, inferred
    [s.column(u,-12.0,0,2.95,0.08) for u in (-1.0,1.0)]
    s.band(-8.6,9.2,-10.8,-0.4,3.65,3.9,mat='trim',off=0.05)
    s.chimney(7.5,-5,5.2,7.0,0.7)  # brick chimney, inferred position
    s.steps(((-8.6,-10.8),(9.2,-10.8)),0.5,w=2.0,top=0.4,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Heights from documented stories + footprint/Overture height where present; inference flagged in README.",photo_credit="No NPS photo viewed (not digitized); see README evidence")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
