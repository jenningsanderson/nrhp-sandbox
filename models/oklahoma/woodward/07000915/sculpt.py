#!/usr/bin/env python3
"""Woodward Federal Courthouse and Post Office (07000915), 1023 10th St., Woodward.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF. 1921 two-story yellow-brick Renaissance Revival federal courthouse/post office on basement, flat-topped hipped roof (slate replaced asphalt), south main facade symmetrical seven bays with five round-arch first-floor openings (center double entry + sidelights/transom/fanlight, flanking mimicking window bays), 6/6 and 8/8 wood sash flat lintels, belt course basement/first floor, west five 8/8 first / four + paired louvered vents second, north loading-dock projection 16x9.5ft flat roof + large courtroom/post-office windows, east secondary entry five bays, large brick chimney rear slope, flagpole SW corner, radio tower center roof. Photos 1-2 viewed.
MATCH: score 90.0 point-in-footprint, margin 73.9; 29.8x19.5m rectangle, long axis E-W paralleling Main St per text. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0deg from east, v perpendicular. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="07000915"; NAME='Woodward Federal Courthouse and Post Office'; GERS="eb4b4c37-af46-4e52-8f27-e49e3c713273"
ANG=0; EAVE=8.7; TOTAL=12.0
WALL=[0.72, 0.56, 0.34, 1]; ROOF=[0.34, 0.32, 0.31, 1]; ACCENT=[0.2, 0.24, 0.3, 1]; TEXTURE="brick"
ANCHOR=(-99.39221650,36.43625100)
FOOTPRINTS=[
 {'gersId': 'eb4b4c37-af46-4e52-8f27-e49e3c713273', 'version': 1, 'outline': [[-99.39205, 36.436163], [-99.39205, 36.436339], [-99.392383, 36.436339], [-99.392383, 36.436163], [-99.39205, 36.436163]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000006519e25817d958c0d55c6e30d43742406519e25817d958c0137cd3f4d9374240682096cd1cd958c0137cd3f4d9374240682096cd1cd958c0d55c6e30d43742406519e25817d958c0d55c6e30d4374240",-99.39221650,36.43625100)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # massing
    s.walls(-14.9,14.9,-9.7,9.7,0,8.7)
    s.roof_hip(-14.9,14.9,-9.7,9.7,8.7,12.0,6.6,over=0.38)  # stage5: steeper flat-topped hip, no slab/diagonal swallow
    s.box(-2.45,2.45,9.7,12.6,0,3.6,mat='wall'); s.box(-2.65,2.65,9.55,12.8,3.6,3.9,mat='trim')
    # openings/features
    for t in (0.07,0.93):
        s.win(((14.9,-9.7),(-14.9,-9.7)),t,1.15,1.5,4.1); s.win(((14.9,-9.7),(-14.9,-9.7)),t,1.15,5.4,7.9)
    for t in (0.24,0.38,0.62,0.76): s.win(((14.9,-9.7),(-14.9,-9.7)),t,2.15,0.95,5.15,'arch')  # stage5: five round-arch south openings, enlarged/regular
    s.win(((14.9,-9.7),(-14.9,-9.7)),0.5,2.45,0.75,5.15,'arch')
    for u in (-13.2,-9.6,-5.6,-1.8,1.8,5.6,9.6,13.2): s.box(u-0.3,u+0.3,-10.02,-9.68,0.9,8.35,mat='wall')  # bay pilasters between arches, seven-bay rhythm
    for t in (0.12,0.26,0.38,0.5,0.62,0.74,0.88): s.win(((14.9,-9.7),(-14.9,-9.7)),t,1.15,5.4,7.9)
    for t in (0.14,0.32,0.5,0.68,0.86):
        s.win(((-14.9,9.7),(-14.9,-9.7)),t,1.15,1.5,4.1)
        s.win(((14.9,-9.7),(14.9,9.7)),t,1.15,5.4,7.9)
    for t in (0.14,0.32,0.68,0.86): s.win(((-14.9,9.7),(-14.9,-9.7)),t,1.15,5.4,7.9)
    s.win(((14.9,-9.7),(14.9,9.7)),0.14,1.6,0.8,3.9,'door')
    for t in (0.38,0.62,0.86): s.win(((14.9,-9.7),(14.9,9.7)),t,1.2,1.5,4.1)  # east five-bay lower row
    for t in (0.2,0.38,0.62,0.8):
        s.win(((-14.9,9.7),(14.9,9.7)),t,2.25,1.25,4.5); s.win(((-14.9,9.7),(14.9,9.7)),t,2.25,5.05,8.25)  # large north courtroom/post-office windows
    # materials/refinement
    s.band(-14.9,14.9,-9.7,9.7,0,0.95,mat='accent',off=0.07)  # basement
    s.band(-14.9,14.9,-9.7,9.7,0.95,1.38,mat='trim',off=0.17); s.band(-14.9,14.9,-9.7,9.7,8.18,8.72,mat='trim',off=0.19)  # belt course + cornice
    s.chimney(6.5,5.5,10.1,12.7,1.1)
    s.column(-15.35,-10.15,0,9.5,0.08,mat='accent'); s.box(-15.7,-15.0,-10.5,-9.8,0,0.45,mat='trim')  # flagpole at SW corner with base
    s.column(0,0,11.9,15.8,0.09,mat='accent')
    s.steps(((14.9,-9.7),(-14.9,-9.7)),0.5,w=3.2,top=0.85,n=4)
    s.box(-2.0,2.0,12.55,12.8,0.4,3.2,mat='accent')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.7m/total 11.3m from nomination storeys + photo proportion; Overture height not used as truth.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
