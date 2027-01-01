#!/usr/bin/env python3
"""Sculpt Webster Building (84000857), 229 N. Main St., Gunnison.
Evidence (text+photos): Being three stories tall, the structure is a dominant ediface along Gunnison T s Main Street. It is abutted on the north by a single story commercial building and on the south by a low, two-story structure. Since the low horizontal form of these adjacent buildings extends to both ends of the block, the three story verticality of the Webster Building looms like a tower in the block*s center. It is constructed of red brick, probably locally made,l laid in a stretcher bond pattern^ on a foundation of coursed native sandstone and rubble. On the north, west, and south walls the brick is unadorned and broken with minimal, apparently utilitarian bays. The sides of the building are unremarkable, originally having been painted in bold black and white lettering, Dry Goods & Carpets. There were originally two chimney pots on each side opening upon a flat roof.
MATCH: score 90.0 dist 0.0m area 289m2 margin 52.4; chosen GERS 4004deb1-cf91-45fc-a888-45f9d787fdff v1. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 35.0m at 0.1deg, v depth 8.3m, front facade at +v (street side inference where not documented).
Form: 3-story flat roof, brick; commercial block cornice. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='84000857'; NAME='Webster Building'; GERS='4004deb1-cf91-45fc-a888-45f9d787fdff'
ANG=0.1; EAVE=9.9; TOTAL=14.1; W=35.0; D=8.3
WALL=[0.5, 0.3, 0.22, 1]; ROOF=[0.32, 0.3, 0.3, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='brick'
ANCHOR=(-106.9273396,38.545915083333334)
FOOTPRINTS=[{"gersId":'4004deb1-cf91-45fc-a888-45f9d787fdff',"version":1,"outline":[[-106.9273321, 38.5458781], [-106.9270997, 38.5458784], [-106.9270984, 38.5459506], [-106.9274942, 38.545952], [-106.9275067, 38.5459536], [-106.9275065, 38.5458778], [-106.9273321, 38.5458781]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000007000000fc81bc6859bb5ac0238d6555df45434069e8fa9955bb5ac0e1cbe957df454340220b879455bb5ac0a41d92b5e1454340b30ea2105cbb5ac0c89750c1e145434089d40f455cbb5ac01591bccee1454340f51439445cbb5ac0644ee152df454340fc81bc6859bb5ac0238d6555df454340',-106.9273396,38.545915083333334)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.prism([(-W2,-D2),(W2,-D2),(W2,D2),(-W2,D2)],EAVE,TOTAL,mat='roof',cap='roof')  # parapet/flat roof
    s.box(-1.6,1.6,D2-3.2,D2,0,EAVE+2.6,mat='wall')  # tower/steeple/cupola per evidence
    s.pyramid(0,D2-1.6,1.85,1.85,EAVE+2.6,TOTAL,mat='roof')
    # Stage 2: openings/features
    s.win(F,0.056,1.05,0.9,2.8,'rect')
    s.win(Bk,0.056,1.0,0.9,2.8,'rect')
    s.win(F,0.167,1.05,0.9,2.8,'rect')
    s.win(Bk,0.167,1.0,0.9,2.8,'rect')
    s.win(F,0.278,1.05,0.9,2.8,'rect')
    s.win(Bk,0.278,1.0,0.9,2.8,'rect')
    s.win(F,0.389,1.05,0.9,2.8,'rect')
    s.win(Bk,0.389,1.0,0.9,2.8,'rect')
    s.win(F,0.5,1.5,0.12,2.75,'door')
    s.win(Bk,0.5,1.0,0.9,2.8,'rect')
    s.win(F,0.611,1.05,0.9,2.8,'rect')
    s.win(Bk,0.611,1.0,0.9,2.8,'rect')
    s.win(F,0.722,1.05,0.9,2.8,'rect')
    s.win(Bk,0.722,1.0,0.9,2.8,'rect')
    s.win(F,0.833,1.05,0.9,2.8,'rect')
    s.win(Bk,0.833,1.0,0.9,2.8,'rect')
    s.win(F,0.944,1.05,0.9,2.8,'rect')
    s.win(Bk,0.944,1.0,0.9,2.8,'rect')
    s.win(Lf,0.25,1.0,0.9,2.8,'rect'); s.win(Rt,0.25,1.0,0.9,2.8,'rect')
    s.win(Lf,0.75,1.0,0.9,2.8,'rect'); s.win(Rt,0.75,1.0,0.9,2.8,'rect')
    s.win(F,0.056,1.05,4.05,5.95,'rect')
    s.win(Bk,0.056,1.0,4.05,5.95,'rect')
    s.win(F,0.167,1.05,4.05,5.95,'rect')
    s.win(Bk,0.167,1.0,4.05,5.95,'rect')
    s.win(F,0.278,1.05,4.05,5.95,'rect')
    s.win(Bk,0.278,1.0,4.05,5.95,'rect')
    s.win(F,0.389,1.05,4.05,5.95,'rect')
    s.win(Bk,0.389,1.0,4.05,5.95,'rect')
    s.win(F,0.5,1.05,4.05,5.95,'rect')
    s.win(Bk,0.5,1.0,4.05,5.95,'rect')
    s.win(F,0.611,1.05,4.05,5.95,'rect')
    s.win(Bk,0.611,1.0,4.05,5.95,'rect')
    s.win(F,0.722,1.05,4.05,5.95,'rect')
    s.win(Bk,0.722,1.0,4.05,5.95,'rect')
    s.win(F,0.833,1.05,4.05,5.95,'rect')
    s.win(Bk,0.833,1.0,4.05,5.95,'rect')
    s.win(F,0.944,1.05,4.05,5.95,'rect')
    s.win(Bk,0.944,1.0,4.05,5.95,'rect')
    s.win(Lf,0.25,1.0,4.05,5.95,'rect'); s.win(Rt,0.25,1.0,4.05,5.95,'rect')
    s.win(Lf,0.75,1.0,4.05,5.95,'rect'); s.win(Rt,0.75,1.0,4.05,5.95,'rect')
    s.win(F,0.056,1.05,7.2,9.1,'rect')
    s.win(Bk,0.056,1.0,7.2,9.1,'rect')
    s.win(F,0.167,1.05,7.2,9.1,'rect')
    s.win(Bk,0.167,1.0,7.2,9.1,'rect')
    s.win(F,0.278,1.05,7.2,9.1,'rect')
    s.win(Bk,0.278,1.0,7.2,9.1,'rect')
    s.win(F,0.389,1.05,7.2,9.1,'rect')
    s.win(Bk,0.389,1.0,7.2,9.1,'rect')
    s.win(F,0.5,1.05,7.2,9.1,'rect')
    s.win(Bk,0.5,1.0,7.2,9.1,'rect')
    s.win(F,0.611,1.05,7.2,9.1,'rect')
    s.win(Bk,0.611,1.0,7.2,9.1,'rect')
    s.win(F,0.722,1.05,7.2,9.1,'rect')
    s.win(Bk,0.722,1.0,7.2,9.1,'rect')
    s.win(F,0.833,1.05,7.2,9.1,'rect')
    s.win(Bk,0.833,1.0,7.2,9.1,'rect')
    s.win(F,0.944,1.05,7.2,9.1,'rect')
    s.win(Bk,0.944,1.0,7.2,9.1,'rect')
    s.win(Lf,0.25,1.0,7.2,9.1,'rect'); s.win(Rt,0.25,1.0,7.2,9.1,'rect')
    s.win(Lf,0.75,1.0,7.2,9.1,'rect'); s.win(Rt,0.75,1.0,7.2,9.1,'rect')
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.45,EAVE,mat='trim',off=0.09)  # cornice/eave band
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat='trim',off=0.07)  # foundation/watertable
    s.band(-W2,W2,-D2,D2,3.5,3.75,mat='trim',off=0.05)  # stringcourse
    s.chimney(9.8,0,EAVE-0.4,TOTAL+0.55,0.75)
    s.steps(F,0.5,w=2.3,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 9.9m/total 14.1m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
