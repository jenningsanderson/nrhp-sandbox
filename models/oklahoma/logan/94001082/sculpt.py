#!/usr/bin/env python3
"""Morris House (94001082), 221 Tolson Blvd., Langston.
Evidence: Text+photo: 1.5-story concrete-block National Folk gable-front house ~28x40ft semi-exposed basement, broken ashlar-faced blocks painted light green, wood-sided gable ends exposed rafter tails, west full-width hipped-roof porch paling skirt plain supports, paired gable windows, north/south two rows windows, no exterior chimney. Photo viewed.
MATCH: point-in-footprint score 90; footprint includes porch. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 1deg, modelled 12.7x12.1m at centre (-0.0,0.0), front W, eave 4.6m total 7.4m.
Gaps: porch depth within footprint; blocked windows not distinguished. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="94001082"; NAME='Morris House'; GERS="eadbc05c-29dc-41f3-8879-54099df6f73b"
ANG=1; EAVE=4.6; TOTAL=7.4; W=12.7; D=12.1; CU=-0.0; CV=0.0
WALL=[0.72, 0.76, 0.68, 1]; ROOF=[0.25, 0.24, 0.23, 1]; ACCENT=[0.92, 0.9, 0.84, 1]; TEXTURE="stone"
ANCHOR=(-97.255138,35.943876)
FOOTPRINTS=[{'gersId': 'eadbc05c-29dc-41f3-8879-54099df6f73b', 'version': 4, 'outline': [[-97.2552059, 35.94382], [-97.2550665, 35.9438236], [-97.2550709, 35.9439321], [-97.2552103, 35.9439284], [-97.2552059, 35.94382]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000c38f204b555058c0c6a70018cff8414088f37002535058c0b4983336cff84140536ae514535058c082925dc4d2f841408d06955d555058c0ffe153a5d2f84140c38f204b555058c0c6a70018cff84140",-97.255138,35.943876)
T,_th=uv_transform(ANG)
F=((-6.35, 6.05), (-6.35, -6.05)); Bk=((6.35, -6.05), (6.35, 6.05)); Lf=((6.35, -6.05), (-6.35, -6.05)); Rt=((-6.35, 6.05), (6.35, 6.05))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing/roof
    s.walls(-6.35,6.35,-6.05,6.05,0,4.6)
    s.roof_gable(-6.35,6.35,-6.05,6.05,4.6,7.4,axis='u',over=0.4)
    for t in (0.08, 0.92): s.win(F,t,0.9,0.95,2.55,'rect')
    for t in (0.08, 0.5, 0.92): s.win(Bk,t,0.9,0.95,2.55,'rect')
    for t in (0.08, 0.36, 0.64, 0.92): s.win(Lf,t,0.9,0.95,2.55,'rect'); s.win(Rt,t,0.9,0.95,2.55,'rect')
    s.win(F,0.5,1.6,0.15,2.75,'door')  # main entry
    s.box(-8.55,-6.35,-5.57,5.57,0.25,0.5,mat='trim')  # porch deck
    s.box(-8.55,-6.35,-5.57,5.57,3.10,3.32,mat='roof')  # porch roof
    s.column(-8.30,-5.32,0.5,3.10,0.11,mat='trim')
    s.column(-8.30,-3.19,0.5,3.10,0.11,mat='trim')
    s.column(-8.30,-1.06,0.5,3.10,0.11,mat='trim')
    s.column(-8.30,1.06,0.5,3.10,0.11,mat='trim')
    s.column(-8.30,3.19,0.5,3.10,0.11,mat='trim')
    s.column(-8.30,5.32,0.5,3.10,0.11,mat='trim')
    s.rail(((-8.55, -5.566), (-8.55, 5.566)),0.5,1.35,n=11)
    s.band(-6.35,6.35,-6.05,6.05,0,1.00,mat='accent',off=0.09)  # raised stone basement
    s.steps(((-6.35, 6.05), (-6.35, -6.05)),0.5,w=2.6,top=0.65,n=4)
    s.dormer(-5.25,0.00,'W',4.10,w=1.5,h=1.5,depth=1.4)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.6m/total 7.4m from nomination form, story count and photo proportion; see docstring.",photo_credit="NRHP nomination Photos PDF (see README evidence label)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
