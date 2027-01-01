#!/usr/bin/env python3
"""Sculpt North La Junta School (92000809), Jct. of CO 109 and CO 194, La Junta.
Evidence (text+photos): It is a two-story, rectangular (64' x 68'), brick structure designed by Walter Dubree and built by J. The building has a full high basement, a low pitched hip roof with relatively wide overhanging eaves with exposed rafters. There is an inscription stone on the front face of the building which reads North La Junta above a covered porch which leads to the main entrance between the basement level and first floor. At ground level on either side of the porch, there are stairs leading down to two basement entrances, one for girls and one for boys. As was common for schoolhouses of the period, much of the building was segregated by sex, including interior stairways and the exterior basement entrances on either side of the front porch. The exterior walls of the building are of masonry loadbearing construction, clad in red brick in a stretcher bond pattern with white brick trim.
MATCH: score 90.0 dist 0.0m area 528m2 margin 90.0; chosen GERS 81d8d2be-f01e-4d65-b3f6-70c91050da24 v4. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 23.3m at 179.6deg, v depth 22.5m, front facade at +v (street side inference where not documented).
Form: 2-story hip roof, brick; raised basement, entry porch. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='92000809'; NAME='North La Junta School'; GERS='81d8d2be-f01e-4d65-b3f6-70c91050da24'
ANG=179.6; EAVE=6.8; TOTAL=13.6; W=23.3; D=22.5
WALL=[0.52, 0.28, 0.2, 1]; ROOF=[0.32, 0.3, 0.3, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='brick'
ANCHOR=(-103.5308823,38.000629575)
FOOTPRINTS=[{"gersId":'81d8d2be-f01e-4d65-b3f6-70c91050da24',"version":4,"outline":[[-103.5310142, 38.0007322], [-103.5310159, 38.0005284], [-103.5307504, 38.0005269], [-103.5307487, 38.0007308], [-103.5310142, 38.0007322]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000050000008badfb22fce159c0ee8623fe17004340fc091d2afce159c00f5c8a5011004340b19586d0f7e159c05622f54311004340403965c9f7e159c0ca0c65f2170043408badfb22fce159c0ee8623fe17004340',-103.5308823,38.000629575)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_hip(-W2,W2,-D2,D2,EAVE,TOTAL,10.3,over=0.45)
    # Stage 2: openings/features
    s.win(F,0.071,1.05,0.9,2.8,'rect')
    s.win(Bk,0.071,1.0,0.9,2.8,'rect')
    s.win(F,0.214,1.05,0.9,2.8,'rect')
    s.win(Bk,0.214,1.0,0.9,2.8,'rect')
    s.win(F,0.357,1.05,0.9,2.8,'rect')
    s.win(Bk,0.357,1.0,0.9,2.8,'rect')
    s.win(F,0.5,1.5,0.12,2.75,'door')
    s.win(Bk,0.5,1.0,0.9,2.8,'rect')
    s.win(F,0.643,1.05,0.9,2.8,'rect')
    s.win(Bk,0.643,1.0,0.9,2.8,'rect')
    s.win(F,0.786,1.05,0.9,2.8,'rect')
    s.win(Bk,0.786,1.0,0.9,2.8,'rect')
    s.win(F,0.929,1.05,0.9,2.8,'rect')
    s.win(Bk,0.929,1.0,0.9,2.8,'rect')
    s.win(Lf,0.071,1.0,0.9,2.8,'rect'); s.win(Rt,0.071,1.0,0.9,2.8,'rect')
    s.win(Lf,0.214,1.0,0.9,2.8,'rect'); s.win(Rt,0.214,1.0,0.9,2.8,'rect')
    s.win(Lf,0.357,1.0,0.9,2.8,'rect'); s.win(Rt,0.357,1.0,0.9,2.8,'rect')
    s.win(Lf,0.5,1.0,0.9,2.8,'rect'); s.win(Rt,0.5,1.0,0.9,2.8,'rect')
    s.win(Lf,0.643,1.0,0.9,2.8,'rect'); s.win(Rt,0.643,1.0,0.9,2.8,'rect')
    s.win(Lf,0.786,1.0,0.9,2.8,'rect'); s.win(Rt,0.786,1.0,0.9,2.8,'rect')
    s.win(Lf,0.929,1.0,0.9,2.8,'rect'); s.win(Rt,0.929,1.0,0.9,2.8,'rect')
    s.win(F,0.071,1.05,4.05,5.95,'rect')
    s.win(Bk,0.071,1.0,4.05,5.95,'rect')
    s.win(F,0.214,1.05,4.05,5.95,'rect')
    s.win(Bk,0.214,1.0,4.05,5.95,'rect')
    s.win(F,0.357,1.05,4.05,5.95,'rect')
    s.win(Bk,0.357,1.0,4.05,5.95,'rect')
    s.win(F,0.5,1.05,4.05,5.95,'rect')
    s.win(Bk,0.5,1.0,4.05,5.95,'rect')
    s.win(F,0.643,1.05,4.05,5.95,'rect')
    s.win(Bk,0.643,1.0,4.05,5.95,'rect')
    s.win(F,0.786,1.05,4.05,5.95,'rect')
    s.win(Bk,0.786,1.0,4.05,5.95,'rect')
    s.win(F,0.929,1.05,4.05,5.95,'rect')
    s.win(Bk,0.929,1.0,4.05,5.95,'rect')
    s.win(Lf,0.071,1.0,4.05,5.95,'rect'); s.win(Rt,0.071,1.0,4.05,5.95,'rect')
    s.win(Lf,0.214,1.0,4.05,5.95,'rect'); s.win(Rt,0.214,1.0,4.05,5.95,'rect')
    s.win(Lf,0.357,1.0,4.05,5.95,'rect'); s.win(Rt,0.357,1.0,4.05,5.95,'rect')
    s.win(Lf,0.5,1.0,4.05,5.95,'rect'); s.win(Rt,0.5,1.0,4.05,5.95,'rect')
    s.win(Lf,0.643,1.0,4.05,5.95,'rect'); s.win(Rt,0.643,1.0,4.05,5.95,'rect')
    s.win(Lf,0.786,1.0,4.05,5.95,'rect'); s.win(Rt,0.786,1.0,4.05,5.95,'rect')
    s.win(Lf,0.929,1.0,4.05,5.95,'rect'); s.win(Rt,0.929,1.0,4.05,5.95,'rect')
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.45,EAVE,mat='trim',off=0.09)  # cornice/eave band
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat='trim',off=0.07)  # foundation/watertable
    s.band(-W2,W2,-D2,D2,3.5,3.75,mat='trim',off=0.05)  # stringcourse
    s.prism([(-6.4,D2),(6.4,D2),(6.4,D2+1.9),(-6.4,D2+1.9)],2.95,3.18,mat='roof',cap='roof')  # porch roof
    s.prism([(-6.4,D2),(6.4,D2),(6.4,D2+1.9),(-6.4,D2+1.9)],0.25,0.45,mat='trim',cap='trim')  # porch deck
    s.column(-6.15,D2+1.65,0.45,2.95,0.12)
    s.column(0,D2+1.65,0.45,2.95,0.12)
    s.column(6.15,D2+1.65,0.45,2.95,0.12)
    s.chimney(6.5,0,EAVE-0.4,TOTAL+0.55,0.75)
    s.steps(F,0.5,w=2.3,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.8m/total 13.6m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
