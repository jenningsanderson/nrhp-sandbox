#!/usr/bin/env python3
"""Grace Episcopal Church (72000966), Lake View Dr. and Weber St., Trenton.
Evidence: cache-shared NPS PDFs are not-digitized placeholders. Substitute: nomination
building description via historic-structures.com extract + NC HPO Trenton district text.
1885 small rectangular board-and-batten Carpenter Gothic frame church on low brick
foundation, gable roof topped by steeple. South main gable: central entrance (diagonally
sheathed double door, blind triangular arch) flanked by triangular-headed diamond-paned
stained-glass windows, triangular louvered vent in gable centre, molded hoods/scalloped
bargeboards. East/west sides three bays, triangular-headed window per bay. Heavy scalloped
cornice returning on gables, corbel-table frieze. North rear gable central triangular
stained-glass window. Square board-and-batten steeple above south gable in three stages:
base, louvered second stage, splayed pyramidal imbricated-shingle spire, wooden cross.
Colours inferred (no photos viewed); stained glass shown amber accent.
MATCH: score 25.3, dist 14.7m, area 209.1m2 (10.2x20.3m, long axis NNE, 3-bay sides fit).
Rejected 21.6/18.4m/307.2m2 (13.3x23.0m) as the larger Grace parish house at same corner
(Trenton district text places both church and parish house NW corner Lakeview/Weber;
'small' church fits 209m2 candidate). Assumptive <=25m match, identity flagged.
u at 68deg NNE, south front at -u end. Anchor = ring vertex-mean.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="72000966"; NAME="Grace Episcopal Church"; GERS="db8438a0-c49c-4277-9ade-2c02c94e54a3"
ANG=68.0; EAVE=4.3; TOTAL=11.9
WALL=[0.93, 0.91, 0.85, 1]; ROOF=[0.36, 0.37, 0.38, 1]; ACCENT=[0.55, 0.42, 0.2, 1]; TEXTURE="wood"
ANCHOR=(-77.35379715,35.06211435)
FOOTPRINTS=[
 {'gersId': 'db8438a0-c49c-4277-9ade-2c02c94e54a3', 'version': 2, 'outline': [[-77.3537031, 35.0621821], [-77.3538074, 35.0622166], [-77.3538912, 35.0620466], [-77.3537869, 35.0620121], [-77.3537031, 35.0621821]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000009bbf5312a35653c0c4f24295f58741404c05cbc7a45653c05822abb6f6874140e7954627a65653c0fce99a24f18741403550cf71a45653c067ba3203f08741409bbf5312a35653c0c4f24295f5874140",-77.35379715,35.06211435)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-10.15,10.15,-5.1,5.1,0.4,EAVE)  # small rectangular nave, south front -u
    s.roof_gable(-10.15,10.15,-5.1,5.1,EAVE,7.6,axis="u",over=0.35)
    s.box(-10.3,10.3,-5.25,5.25,0,0.4,mat='trim')  # low brick foundation
    s.box(-9.75,-7.55,-1.1,1.1,4.3,7.9,mat='wall')  # steeple stage 1 (base)
    s.box(-9.6,-7.7,-0.95,0.95,7.9,9.3,mat='wall')  # steeple stage 2 (louvered)
    s.pyramid(-8.65,0,1.25,1.25,9.3,11.2,mat='roof')  # splayed pyramidal spire
    Fr=((-10.15,5.1),(-10.15,-5.1)); Rr=((10.15,-5.1),(10.15,5.1))
    E=((-10.15,5.1),(10.15,5.1)); Wd=((10.15,-5.1),(-10.15,-5.1))
    s.win(Fr,0.5,1.5,0.4,2.9,'door')  # central double entrance
    for t in (0.2,0.8): s.win(Fr,t,0.95,1.5,3.6,'gothic')  # triangular stained glass
    s.win(Fr,0.5,0.8,4.9,6.1,'gothic')  # gable louvered vent
    for seg in (E,Wd):
        for t in (0.22,0.5,0.78): s.win(seg,t,1.0,1.4,3.7,'gothic')  # three bays/side
    s.win(Rr,0.5,1.1,1.6,3.9,'gothic')  # rear chancel window
    for seg in (((-9.6,-0.95),(-9.6,0.95)),((-7.7,0.95),(-7.7,-0.95)),
                ((-9.6,0.95),(-7.7,0.95)),((-7.7,-0.95),(-9.6,-0.95))):
        s.win(seg,0.5,0.55,8.25,9.05,'gothic')  # steeple louvers, each face
    s.band(-10.15,10.15,-5.1,5.1,3.95,4.3,mat='trim',off=0.12)  # scalloped cornice/frieze
    s.box(-9.9,-7.4,-1.25,1.25,7.7,7.95,mat='trim')  # steeple stage cornices
    s.box(-9.75,-7.55,-1.1,1.1,9.1,9.35,mat='trim')
    s.box(-8.72,-8.58,-0.07,0.07,11.15,11.9,mat='trim')  # wooden cross
    s.box(-8.9,-8.4,-0.06,0.06,11.55,11.68,mat='trim')
    s.steps(((-10.15,5.1),(-10.15,-5.1)),0.5,w=2.4,top=0.4,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.3m, roof ridge 7.6m, steeple spire/cross top 11.9m inferred from small Carpenter Gothic church with three-stage steeple; Overture height 4.57m not used as total.",photo_credit="Nomination description via historic-structures.com extract; NPS PDF not digitized, no photos viewed")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
