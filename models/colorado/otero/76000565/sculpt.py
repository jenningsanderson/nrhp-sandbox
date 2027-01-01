#!/usr/bin/env python3
"""Sculpt U.S. Post Office (76000565), 4th and Colorado Ave., La Junta.
Evidence (text+photos): The La Junta Post Office is a two story (plus basement) building designed in a modified Spanish Colonial style. The upper two floor walls are stucco over brick resting on dressed stone base (in which are located basement windows) and the roofing is red clay barrel tile in a modified hip style (flat on top). The main (east) facade and small returns on the north and south have highly decorative carved stone window and door trim—all beatftifully executed! The later small brick addition to the rear (west) detracts only slightly from its genial excellent appearance. There is no story in the newspaper in connection with the picture. Although at first glance the building might seem typical of many, further investigation will reveal exceptional detailing, both in stone and iron, which coupled with its graceful proportions lift it far above the norm.
MATCH: score 4.1 dist 35.9m area 660m2 margin 4.1; WEAK/assumptive match (nearest by far, next candidate 286.1m) flagged held-identity; chosen GERS dfc0cba0-7460-4827-a1ea-32b24ae0b23d v4. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 30.3m at 90.2deg, v depth 21.8m, front facade at +v (street side inference where not documented).
Form: 2-story hip roof, stucco; red clay tile hip, stone base. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='76000565'; NAME='U.S. Post Office'; GERS='dfc0cba0-7460-4827-a1ea-32b24ae0b23d'
ANG=90.2; EAVE=6.8; TOTAL=13.3; W=30.3; D=21.8
WALL=[0.85, 0.78, 0.66, 1]; ROOF=[0.55, 0.25, 0.16, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='stucco'
ANCHOR=(-103.54282073333333,37.985209483333335)
FOOTPRINTS=[{"gersId":'dfc0cba0-7460-4827-a1ea-32b24ae0b23d',"version":4,"outline":[[-103.5429614, 37.9851296], [-103.5429185, 37.9851297], [-103.5429182, 37.9850443], [-103.5427212, 37.9850448], [-103.5427215, 37.9851303], [-103.5426476, 37.9851304], [-103.5426481, 37.9852404], [-103.542809, 37.98524], [-103.5428096, 37.9853901], [-103.5428659, 37.9853899], [-103.5428656, 37.9853223], [-103.5429622, 37.985322], [-103.5429614, 37.9851296]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000d00000062ff2be1bfe259c029290bba18fe42402d793c2dbfe259c0bee8e1ba18fe4240ce59fa2bbfe259c03cce7eee15fe42402336b3f1bbe259c0248cb0f215fe42408255f5f2bbe259c03b66eabf18fe42402fd0ffbcbae259c0d025c1c018fe424023af18bfbae259c05759805b1cfe42405ebef561bde259c0035b25581cfe42401cfd7964bde259c0ada6464321fe424045a79d50bee259c08427994121fe4240e6875b4fbee259c07f42870a1ffe4240b6fd86e4bfe259c0c00303081ffe424062ff2be1bfe259c029290bba18fe4240',-103.54282073333333,37.985209483333335)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_hip(-W2,W2,-D2,D2,EAVE,TOTAL,10.0,over=0.45)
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
    s.steps(F,0.5,w=2.3,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.8m/total 13.3m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
