#!/usr/bin/env python3
"""Sculpt Battlement Mesa Schoolhouse (83001295), 7201 300 Rd., Battlement Mesa.
Evidence (text+photos): Description Condition excellent good X deteriorated fair unexposed ruins Check one X unaltered altered Check one X original site moved date Describe the present and original (if known) physical appearance The Battlement Mesa Schoolhaasa presently stands as a stone T-shaped structure with an attached front entry^ay (as the attached floor plan shows). The rear portion of the school is the original structure, constructed in 1897, with stone from a local quarry. An original photograph pictures this building with a hip roof, four windows on each side wall, two doors in front and two in the rear. The front portion of the building was constructed of stone from the same quarry ten years later, in 1907, also with a hip roof. The bell tower was relocated to rest on the gabled entry. Coal was stored under the west side of the front room for use in the school's two stoves.
MATCH: score 120.0 dist 0.0m area 250m2 margin 90.0; chosen GERS 1ca26e98-cd0d-4e7c-a666-72e9a0fefcb1 v1. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 22.0m at 2.5deg, v depth 11.3m, front facade at +v (street side inference where not documented).
Form: 1-story hip roof, stone; bell tower with spire pole. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='83001295'; NAME='Battlement Mesa Schoolhouse'; GERS='1ca26e98-cd0d-4e7c-a666-72e9a0fefcb1'
ANG=2.5; EAVE=3.6; TOTAL=7.8; W=22.0; D=11.3
WALL=[0.6, 0.5, 0.4, 1]; ROOF=[0.32, 0.3, 0.3, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='stone'
ANCHOR=(-108.02930479166668,39.43464948333334)
FOOTPRINTS=[{"gersId":'1ca26e98-cd0d-4e7c-a666-72e9a0fefcb1',"version":1,"outline":[[-108.0293798, 39.4347046], [-108.0293779, 39.4346717], [-108.0294147, 39.4346704], [-108.0294119, 39.434622], [-108.0293751, 39.4346233], [-108.0293732, 39.434589], [-108.0292659, 39.4345927], [-108.0292668, 39.4346096], [-108.0291217, 39.4346146], [-108.0291264, 39.4346963], [-108.0292716, 39.4346913], [-108.0292725, 39.4347083], [-108.0293798, 39.4347046]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000d0000006f0ad05be1015bc0dc357c66a4b7434069eed753e1015bc095ff7f52a3b7434063a131eee1015bc006459847a3b743403f2773e2e1015bc0a10f96b1a1b7434045741948e1015bc030ca7dbca1b743403f582140e1015bc0c619c39ca0b74340d5d8147edf015bc049caccbba0b74340f336db81df015bc08a439149a1b74340a7464321dd015bc09cae8273a1b74340d0dcf934dd015bc09a18dc20a4b74340e72cfd95df015bc088adeaf6a3b74340058bc399df015bc05ee68585a4b743406f0ad05be1015bc0dc357c66a4b74340',-108.02930479166668,39.43464948333334)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_hip(-W2,W2,-D2,D2,EAVE,TOTAL,5.2,over=0.45)
    s.box(-1.6,1.6,D2-3.2,D2,0,EAVE+2.6,mat='wall')  # tower/steeple/cupola per evidence
    s.pyramid(0,D2-1.6,1.85,1.85,EAVE+2.6,TOTAL,mat='roof')
    # Stage 2: openings/features
    s.win(F,0.083,1.05,0.9,2.8,'rect')
    s.win(Bk,0.083,1.0,0.9,2.8,'rect')
    s.win(F,0.25,1.05,0.9,2.8,'rect')
    s.win(Bk,0.25,1.0,0.9,2.8,'rect')
    s.win(F,0.417,1.5,0.12,2.75,'door')
    s.win(Bk,0.417,1.0,0.9,2.8,'rect')
    s.win(F,0.583,1.5,0.12,2.75,'door')
    s.win(Bk,0.583,1.0,0.9,2.8,'rect')
    s.win(F,0.75,1.05,0.9,2.8,'rect')
    s.win(Bk,0.75,1.0,0.9,2.8,'rect')
    s.win(F,0.917,1.05,0.9,2.8,'rect')
    s.win(Bk,0.917,1.0,0.9,2.8,'rect')
    s.win(Lf,0.167,1.0,0.9,2.8,'rect'); s.win(Rt,0.167,1.0,0.9,2.8,'rect')
    s.win(Lf,0.5,1.0,0.9,2.8,'rect'); s.win(Rt,0.5,1.0,0.9,2.8,'rect')
    s.win(Lf,0.833,1.0,0.9,2.8,'rect'); s.win(Rt,0.833,1.0,0.9,2.8,'rect')
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.45,EAVE,mat='trim',off=0.09)  # cornice/eave band
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat='trim',off=0.07)  # foundation/watertable
    s.chimney(6.2,0,EAVE-0.4,TOTAL+0.55,0.75)
    s.steps(F,0.5,w=2.3,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 7.8m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
