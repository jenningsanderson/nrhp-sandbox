#!/usr/bin/env python3
"""Stone Warehouse (85000896), 119 Florence St. in rear, Casa Grande.
Evidence: Inventory form in Photos PDF (Text not digitized), photo looking northwest viewed: single-story rectangular random-field-stone warehouse, low-pitched corrugated-metal hipped roof with crimped gable, three square windows uniformly in east and west facades at tops of walls with original bars, entry flanked by two windows symmetrically at top of facade wall.
MATCH: Score 38.9 dist 1.1m area 461.7m2 30.5x15.2m, margin 24.2 over merged block; large footprint read as warehouse proper (photo long side + high windows), rear-of-Pioneer parcel shared with 85000919 but distinct GERS.
Frame: u at 55.6deg from east, v 90deg CCW; modelled walls/openings are explicit
segments inside the Overture footprint (never bbox openings). Anchor = footprint
ring vertex-mean, never NRHP point. No procedural generator; dimensions/features
above are hand-specified for this building."""
import math, sys
from pathlib import Path
REF="85000896"; NAME="Stone Warehouse"; GERS="d2f1e262-8437-4805-aa09-5da2ff3bd020"
ANG=55.6; EAVE=4.6; TOTAL=6.4
WALL=[0.66, 0.58, 0.48, 1]; ROOF=[0.6, 0.62, 0.64, 1]; ACCENT=[0.16, 0.18, 0.2, 1]; TEXTURE="stone"
ANCHOR=(-111.7551524,32.87668535); CENTER=(0, 0)
FOOTPRINTS=[
 {'gersId': 'd2f1e262-8437-4805-aa09-5da2ff3bd020', 'version': 1, 'outline': [[-111.7549933, 32.8767603], [-111.7551281, 32.8768372], [-111.7553115, 32.8766104], [-111.7551767, 32.8765335], [-111.7549933, 32.8767603]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000be0c6bcf51f05bc0307777ae397040409972cf0454f05bc046f58c333c704040bcb20b0657f05bc0afaa03c534704040e14ca7d054f05bc0992cee3f32704040be0c6bcf51f05bc0307777ae39704040",-111.7551524,32.87668535)
T,_th=uv_transform(ANG)
F=((-15.2,-7.6),(15.2,-7.6)); Bk=((15.2,7.6),(-15.2,7.6)); Lf=((-15.2,7.6),(-15.2,-7.6)); Rt=((15.2,-7.6),(15.2,7.6))
def build():
    s=UVSculptor(PTS,T,_th); s.B.c=T(*CENTER)
    # Stage 1: massing (u=NE long axis, v=NW; front SE long side at v-)
    s.walls(-15.2,15.2,-7.6,7.6,0,4.6)
    s.roof_hip(-15.2,15.2,-7.6,7.6,4.6,6.4,inset=6.0,over=0.35)
    # Stage 2: high square windows + entry on modelled walls
    s.win(F,0.5,1.6,0.15,3.1,'door')
    for t in (0.36,0.64):
        s.win(F,t,1.15,3.15,4.25)
    for t in (0.14,0.86):
        s.win(F,t,1.15,3.15,4.25)
    for seg in (Lf,Rt):
        for t in (0.22,0.5,0.78):
            s.win(seg,t,1.15,3.15,4.25)  # three square high windows, east/west ends
    for t in (0.2,0.5,0.8):
        s.win(Bk,t,1.15,3.15,4.25)
    # Stage 3: crimped gable vent + bars/band
    s.box(-1.6,1.6,-0.5,0.5,6.15,6.75,mat='roof')  # crimped gable cap at ridge
    s.win(F,0.5,0.9,5.0,5.9)
    s.band(-15.2,15.2,-7.6,7.6,4.35,4.6,mat='trim',off=0.05)
    for t in (0.14,0.36,0.64,0.86):
        s.box(-15.2+30.4*t-0.55,-15.2+30.4*t+0.55,-7.85,-7.6,3.1,4.3,mat='accent')  # window bars read
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.6m/total 6.4m from nomination form stories + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
