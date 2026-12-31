#!/usr/bin/env python3
"""Emery Farm (100001621), 16 Emery Ln., Stratham.
Evidence: NPS nomination Section 7 + photos as noted. Emery Farm c.1740 farmhouse: 2.5-story side-gabled center-chimney, main approx 37x22ft + shallow 2-story rear (west) projection 8ft, 3-bay east facade to Emery Lane center 4-panel door sidelights hood, 6/6 sash upper smaller to eaves, north gable center openings + 1-story porch on stilts, south gable 2+1+attic windows, clapboards near ground stone/concrete foundation, sheet-metal gable roof large central brick chimney, offset southwest 2-story wing brick foundation flat-ish metal roof narrow chimney 2 upper + 2 lower front windows door by main block hip hood. Barn south separate. Text+embedded photos (Photos PDF placeholder).
MATCH: Polygon-overlap tie score30 all five. Chosen f757b639 area227.7 eastmost N-S merged house+wing footprint (facade east to lane, main+leanto+wing area) - ASSUMPTIVE identity_held. Rejected 717b8525/b9a505aa long E-W 22-25m gablefront barn forms west/southwest, b3aa65df shed, c6a47f91 12.8x8.9 h9.56 far-west block (possible neighbor/auxiliary; size alone fits main but west-of-fields position contradicts lane-front house). Rematch with full polygon census recommended.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 90deg from east.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="100001621"; NAME='Emery Farm'; GERS="f757b639-ff0e-4aaa-9204-7b365872a64d"
ANG=90; EAVE=5.6; TOTAL=8.7
WALL=[0.9, 0.87, 0.8, 1]; ROOF=[0.55, 0.57, 0.58, 1]; ACCENT=[0.45, 0.3, 0.24, 1]; TEXTURE="clapboard"
ANCHOR=(-70.9178549875, 43.0137211125)
FOOTPRINTS=[
 {'gersId': 'f757b639-ff0e-4aaa-9204-7b365872a64d', 'version': 4, 'outline': [[-70.9179366, 43.013737], [-70.9179056, 43.0137326], [-70.9179345, 43.013623], [-70.9178, 43.013604], [-70.9177646, 43.0137383], [-70.9177957, 43.0137427], [-70.9177842, 43.0137862], [-70.9179187, 43.0138051], [-70.9179366, 43.013737]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000090000004b332779bfba51c061df4e22c28145402d3421f7beba51c0ccf165fdc1814540b0575870bfba51c099bc0166be8145403411363cbdba51c0228c9fc6bd8145404c9bbba7bcba51c0f099362dc281454034fa2c2abdba51c085871f52c281454046f2f0f9bcba51c06c1107bfc3814540c238132ebfba51c04e82925dc48145404b332779bfba51c061df4e22c2814540",-70.9178549875,43.0137211125)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # stage-5: main at documented ~37x22 ft (11.3x6.7 m) inside merged footprint + 8 ft rear projection
    s.walls(-2.0,9.3,-6.0,0.7,0,5.6); s.roof_gable(-2.0,9.3,-6.0,0.7,5.6,8.7,axis='u',over=0.3)
    s.walls(0.5,7.0,0.7,3.1,0,5.0); s.roof_shed_v(0.5,7.0,0.7,3.1,5.35,4.85,over=0.25)
    s.walls(-12.5,-2.0,-5.0,3.0,0,5.0); s.roof_shed_v(-12.5,-2.0,-5.0,3.0,5.0,5.6,over=0.25)  # flat-ish metal wing roof
    s.band(-12.5,-2.0,-5.0,3.0,4.85,5.05,mat='trim',off=0.07)
    for u in (0.2,7.2):
        s.win(((-2.0,-6.0),(9.3,-6.0)),(u+2.0)/11.3,0.95,1.1,3.3); s.win(((-2.0,-6.0),(9.3,-6.0)),(u+2.0)/11.3,0.9,3.9,5.45)
    s.win(((-2.0,-6.0),(9.3,-6.0)),(3.7+2.0)/11.3,1.05,0.15,2.6,'door')
    s.win(((-2.0,-6.0),(9.3,-6.0)),(3.7+2.0)/11.3,0.9,3.9,5.45)
    for t in (0.30,0.70):
        s.win(((9.3,-6.0),(9.3,0.7)),t,0.9,1.1,3.3)
    s.win(((9.3,-6.0),(9.3,0.7)),0.5,0.85,3.9,5.3); s.win(((9.3,-6.0),(9.3,0.7)),0.5,0.6,6.5,7.4)
    for u in (2.0,5.5):  # rear/west openings (were blank)
        s.win(((7.0,3.1),(0.5,3.1)),(7.0-u)/6.5,0.9,1.1,3.2); s.win(((7.0,3.1),(0.5,3.1)),(7.0-u)/6.5,0.85,3.7,4.9)
    s.win(((0.5,0.7),(-2.0,0.7)),0.5,0.9,1.1,3.2); s.win(((9.3,0.7),(7.0,0.7)),0.5,0.9,1.1,3.2)
    s.win(((9.3,0.7),(7.0,0.7)),0.5,0.85,3.9,5.3)
    for t in (0.3,0.7): s.win(((-12.5,3.0),(-12.5,-5.0)),t,0.9,1.1,3.1)
    # north gable 1-story porch on stilts (protrudes beyond footprint outline, flagged)
    s.box(9.3,11.0,-4.6,0.1,0.85,1.02,mat='trim')
    for v in (-4.35,-2.25,-0.15): s.column(10.8,v,0,3.15,0.09)
    s.roof_shed_u(9.3,11.1,-4.7,0.2,3.55,3.15,over=0.15)
    for u in (-10.5,-6.5):
        s.win(((-12.5,-5.0),(-2.0,-5.0)),(u+12.5)/10.5,0.9,1.0,3.0); s.win(((-12.5,-5.0),(-2.0,-5.0)),(u+12.5)/10.5,0.85,3.6,4.9)
    s.win(((-12.5,-5.0),(-2.0,-5.0)),0.88,1.0,0.15,2.5,'door')
    s.chimney(3.7,-2.65,7.4,9.8,1.15,mat='accent')  # centre of documented-depth main block
    s.chimney(-7.0,-1.0,6.0,7.8,0.65,mat='accent')
    s.box(2.7,4.7,-6.7,-5.95,2.75,2.92,mat='trim')  # door hood
    s.steps(((-2.0,-6.0),(9.3,-6.0)),(3.7+2.0)/11.3,w=1.8,top=0.4,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 5.6/total 8.7m 2.5-story center-chimney form; identity assumptive, see match.',photo_credit="NRHP nomination Photos/Text PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
