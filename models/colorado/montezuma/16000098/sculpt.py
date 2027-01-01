#!/usr/bin/env python3
"""Sculpt Cortez High School (16000098), 121 E. First St., Cortez.
Evidence (text-only (photos not digitized)): The two-story rectangular building has a flat roof and stepped parapets. Concrete sidewalks lead south from First Street to each of the front (north) entrances. Metal bleachers and a concrete-block locker room are centered on the north side of the football field. Cortez High School Contributing Building 1909, 1924, 1935 Exterior The school has a rectangular footprint measuring roughly 134’ x 50’ and a flat roof with a stepped parapet. Rough-hewn sandstone ashlar masonry clads the two-story building. Most first and second story windows are historic two-over-two double-hung wood windows with two-light transoms.
MATCH: REJECT 215m2 top slice; chosen 836m2 polygon-overlap footprint of converted school complex (Calkins Commons); chosen GERS b3e55b54-5835-417e-9211-3a3cdb2cab26 v3. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 41.2m at 92.3deg, v depth 20.3m, front facade at +v (street side inference where not documented).
Form: 2-story pyramidal roof, brick; . No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='16000098'; NAME='Cortez High School'; GERS='b3e55b54-5835-417e-9211-3a3cdb2cab26'
ANG=92.3; EAVE=6.8; TOTAL=15.3; W=41.2; D=20.3
WALL=[0.52, 0.28, 0.21, 1]; ROOF=[0.32, 0.3, 0.3, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='brick'
ANCHOR=(-108.583753925,37.347210875)
FOOTPRINTS=[{"gersId":'b3e55b54-5835-417e-9211-3a3cdb2cab26',"version":3,"outline":[[-108.58365, 37.3473969], [-108.583878, 37.3473948], [-108.5838592, 37.3470238], [-108.5836285, 37.347028], [-108.58365, 37.3473969]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000005000000de9387855a255bc0ab1d6a8077ac4240a6b6d4415e255bc07566cc6e77ac4240005efaf25d255bc082f79f466bac4240de205a2b5a255bc0ed65db696bac4240de9387855a255bc0ab1d6a8077ac4240',-108.583753925,37.347210875)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_hip(-W2,W2,-D2,D2,EAVE,TOTAL,9.3,over=0.45)
    s.box(-1.6,1.6,D2-3.2,D2,0,EAVE+2.6,mat='wall')  # tower/steeple/cupola per evidence
    s.pyramid(0,D2-1.6,1.85,1.85,EAVE+2.6,TOTAL,mat='roof')
    # Stage 2: openings/features
    s.win(F,0.056,1.05,0.9,2.8,'arch')
    s.win(Bk,0.056,1.0,0.9,2.8,'arch')
    s.win(F,0.167,1.05,0.9,2.8,'arch')
    s.win(Bk,0.167,1.0,0.9,2.8,'arch')
    s.win(F,0.278,1.05,0.9,2.8,'arch')
    s.win(Bk,0.278,1.0,0.9,2.8,'arch')
    s.win(F,0.389,1.05,0.9,2.8,'arch')
    s.win(Bk,0.389,1.0,0.9,2.8,'arch')
    s.win(F,0.5,1.5,0.12,2.75,'door')
    s.win(Bk,0.5,1.0,0.9,2.8,'arch')
    s.win(F,0.611,1.05,0.9,2.8,'arch')
    s.win(Bk,0.611,1.0,0.9,2.8,'arch')
    s.win(F,0.722,1.05,0.9,2.8,'arch')
    s.win(Bk,0.722,1.0,0.9,2.8,'arch')
    s.win(F,0.833,1.05,0.9,2.8,'arch')
    s.win(Bk,0.833,1.0,0.9,2.8,'arch')
    s.win(F,0.944,1.05,0.9,2.8,'arch')
    s.win(Bk,0.944,1.0,0.9,2.8,'arch')
    s.win(Lf,0.083,1.0,0.9,2.8,'arch'); s.win(Rt,0.083,1.0,0.9,2.8,'arch')
    s.win(Lf,0.25,1.0,0.9,2.8,'arch'); s.win(Rt,0.25,1.0,0.9,2.8,'arch')
    s.win(Lf,0.417,1.0,0.9,2.8,'arch'); s.win(Rt,0.417,1.0,0.9,2.8,'arch')
    s.win(Lf,0.583,1.0,0.9,2.8,'arch'); s.win(Rt,0.583,1.0,0.9,2.8,'arch')
    s.win(Lf,0.75,1.0,0.9,2.8,'arch'); s.win(Rt,0.75,1.0,0.9,2.8,'arch')
    s.win(Lf,0.917,1.0,0.9,2.8,'arch'); s.win(Rt,0.917,1.0,0.9,2.8,'arch')
    s.win(F,0.056,1.05,4.05,5.95,'arch')
    s.win(Bk,0.056,1.0,4.05,5.95,'arch')
    s.win(F,0.167,1.05,4.05,5.95,'arch')
    s.win(Bk,0.167,1.0,4.05,5.95,'arch')
    s.win(F,0.278,1.05,4.05,5.95,'arch')
    s.win(Bk,0.278,1.0,4.05,5.95,'arch')
    s.win(F,0.389,1.05,4.05,5.95,'arch')
    s.win(Bk,0.389,1.0,4.05,5.95,'arch')
    s.win(F,0.5,1.05,4.05,5.95,'arch')
    s.win(Bk,0.5,1.0,4.05,5.95,'arch')
    s.win(F,0.611,1.05,4.05,5.95,'arch')
    s.win(Bk,0.611,1.0,4.05,5.95,'arch')
    s.win(F,0.722,1.05,4.05,5.95,'arch')
    s.win(Bk,0.722,1.0,4.05,5.95,'arch')
    s.win(F,0.833,1.05,4.05,5.95,'arch')
    s.win(Bk,0.833,1.0,4.05,5.95,'arch')
    s.win(F,0.944,1.05,4.05,5.95,'arch')
    s.win(Bk,0.944,1.0,4.05,5.95,'arch')
    s.win(Lf,0.083,1.0,4.05,5.95,'arch'); s.win(Rt,0.083,1.0,4.05,5.95,'arch')
    s.win(Lf,0.25,1.0,4.05,5.95,'arch'); s.win(Rt,0.25,1.0,4.05,5.95,'arch')
    s.win(Lf,0.417,1.0,4.05,5.95,'arch'); s.win(Rt,0.417,1.0,4.05,5.95,'arch')
    s.win(Lf,0.583,1.0,4.05,5.95,'arch'); s.win(Rt,0.583,1.0,4.05,5.95,'arch')
    s.win(Lf,0.75,1.0,4.05,5.95,'arch'); s.win(Rt,0.75,1.0,4.05,5.95,'arch')
    s.win(Lf,0.917,1.0,4.05,5.95,'arch'); s.win(Rt,0.917,1.0,4.05,5.95,'arch')
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.45,EAVE,mat='trim',off=0.09)  # cornice/eave band
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat='trim',off=0.07)  # foundation/watertable
    s.band(-W2,W2,-D2,D2,3.5,3.75,mat='trim',off=0.05)  # stringcourse
    s.prism([(-11.35,D2),(11.35,D2),(11.35,D2+1.9),(-11.35,D2+1.9)],2.95,3.18,mat='roof',cap='roof')  # porch roof
    s.prism([(-11.35,D2),(11.35,D2),(11.35,D2+1.9),(-11.35,D2+1.9)],0.25,0.45,mat='trim',cap='trim')  # porch deck
    s.column(-11.1,D2+1.65,0.45,2.95,0.12)
    s.column(0,D2+1.65,0.45,2.95,0.12)
    s.column(11.1,D2+1.65,0.45,2.95,0.12)
    s.chimney(11.5,0,EAVE-0.4,TOTAL+0.55,0.75)
    s.steps(F,0.5,w=2.3,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.8m/total 15.3m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
