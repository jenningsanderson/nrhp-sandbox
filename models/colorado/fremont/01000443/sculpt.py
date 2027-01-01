#!/usr/bin/env python3
"""Sculpt Deputy Warden's House (01000443), 105 Main, Canon City.
Evidence (text+photos): There is a low stone wall of quarry faced ashlar on the east and a concrete driveway immediately behind the building on the north. The imposing stone wall of the prison, four-foot thick reaching 20 feet in height and capped with barbed wire, marks the western edge of the property. A stone walkway, sunken into the lawn and almost obscured from view, meanders along the east side of the house. A brick-lined furrow (only a few inches wide and deep), which once served for irrigation, encircles the house. The two-story Queen Anne home has an irregular plan and its asymmetrical fa9ade is marked with an oriel window and a tall, oversized, round tower with a domed roof. There is a beveled bay window and an enclosed flat roof porch on the east side.
MATCH: score 38.2 dist 1.8m area 245m2 margin 24.4; chosen GERS 6a92377d-1660-4b8f-8ca9-721d07ec10ee v2. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 20.4m at 122.8deg, v depth 12.0m, front facade at +v (street side inference where not documented).
Form: 2-story hip roof, stucco; house with round tower, porch. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='01000443'; NAME="Deputy Warden's House"; GERS='6a92377d-1660-4b8f-8ca9-721d07ec10ee'
ANG=122.8; EAVE=6.8; TOTAL=11.0; W=20.4; D=12.0
WALL=[0.8, 0.72, 0.6, 1]; ROOF=[0.32, 0.3, 0.3, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='stucco'
ANCHOR=(-105.24637982142858,38.43818867142857)
FOOTPRINTS=[{"gersId":'6a92377d-1660-4b8f-8ca9-721d07ec10ee',"version":2,"outline":[[-105.2463904, 38.438265], [-105.2464165, 38.4382969], [-105.2465033, 38.4382532], [-105.2464834, 38.4382289], [-105.2465034, 38.4382188], [-105.2464085, 38.438103], [-105.246383, 38.4381158], [-105.2463636, 38.4380921], [-105.2462878, 38.4381302], [-105.2463099, 38.4381572], [-105.246301, 38.4381617], [-105.2462966, 38.4381686], [-105.2462957, 38.4381769], [-105.2463744, 38.4382731], [-105.2463904, 38.438265]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000f00000018833ddcc44f5ac0a0fd481119384340772cb649c54f5ac016b8e11c1a384340caf6c6b5c64f5ac005af4cae1838434071804f62c64f5ac0bed474e217384340945632b6c64f5ac0063fbb8d17384340363d2828c54f5ac0c6a354c21338434095d233bdc44f5ac0316eb42d14384340303bd56bc44f5ac06711e56613384340d899e72dc34f5ac0ea3180a614384340964b998ac34f5ac0e340fe881538434037fe4465c34f5ac00deebdae153843406c87d052c34f5ac02a919fe8153843404f290a4fc34f5ac06cae3f2e1638434095a42199c44f5ac0b89b3b551938434018833ddcc44f5ac0a0fd481119384340',-105.24637982142858,38.43818867142857)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_hip(-W2,W2,-D2,D2,EAVE,TOTAL,5.5,over=0.45)
    s.box(-1.6,1.6,D2-3.2,D2,0,EAVE+2.6,mat='wall')  # tower/steeple/cupola per evidence
    s.pyramid(0,D2-1.6,1.85,1.85,EAVE+2.6,TOTAL,mat='roof')
    # Stage 2: openings/features
    s.win(F,0.083,1.05,0.9,2.8,'arch')
    s.win(Bk,0.083,1.0,0.9,2.8,'arch')
    s.win(F,0.25,1.05,0.9,2.8,'arch')
    s.win(Bk,0.25,1.0,0.9,2.8,'arch')
    s.win(F,0.417,1.5,0.12,2.75,'door')
    s.win(Bk,0.417,1.0,0.9,2.8,'arch')
    s.win(F,0.583,1.5,0.12,2.75,'door')
    s.win(Bk,0.583,1.0,0.9,2.8,'arch')
    s.win(F,0.75,1.05,0.9,2.8,'arch')
    s.win(Bk,0.75,1.0,0.9,2.8,'arch')
    s.win(F,0.917,1.05,0.9,2.8,'arch')
    s.win(Bk,0.917,1.0,0.9,2.8,'arch')
    s.win(Lf,0.167,1.0,0.9,2.8,'arch'); s.win(Rt,0.167,1.0,0.9,2.8,'arch')
    s.win(Lf,0.5,1.0,0.9,2.8,'arch'); s.win(Rt,0.5,1.0,0.9,2.8,'arch')
    s.win(Lf,0.833,1.0,0.9,2.8,'arch'); s.win(Rt,0.833,1.0,0.9,2.8,'arch')
    s.win(F,0.083,1.05,4.05,5.95,'arch')
    s.win(Bk,0.083,1.0,4.05,5.95,'arch')
    s.win(F,0.25,1.05,4.05,5.95,'arch')
    s.win(Bk,0.25,1.0,4.05,5.95,'arch')
    s.win(F,0.417,1.05,4.05,5.95,'arch')
    s.win(Bk,0.417,1.0,4.05,5.95,'arch')
    s.win(F,0.583,1.05,4.05,5.95,'arch')
    s.win(Bk,0.583,1.0,4.05,5.95,'arch')
    s.win(F,0.75,1.05,4.05,5.95,'arch')
    s.win(Bk,0.75,1.0,4.05,5.95,'arch')
    s.win(F,0.917,1.05,4.05,5.95,'arch')
    s.win(Bk,0.917,1.0,4.05,5.95,'arch')
    s.win(Lf,0.167,1.0,4.05,5.95,'arch'); s.win(Rt,0.167,1.0,4.05,5.95,'arch')
    s.win(Lf,0.5,1.0,4.05,5.95,'arch'); s.win(Rt,0.5,1.0,4.05,5.95,'arch')
    s.win(Lf,0.833,1.0,4.05,5.95,'arch'); s.win(Rt,0.833,1.0,4.05,5.95,'arch')
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.45,EAVE,mat='trim',off=0.09)  # cornice/eave band
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat='trim',off=0.07)  # foundation/watertable
    s.band(-W2,W2,-D2,D2,3.5,3.75,mat='trim',off=0.05)  # stringcourse
    s.prism([(-5.6,D2),(5.6,D2),(5.6,D2+1.9),(-5.6,D2+1.9)],2.95,3.18,mat='roof',cap='roof')  # porch roof
    s.prism([(-5.6,D2),(5.6,D2),(5.6,D2+1.9),(-5.6,D2+1.9)],0.25,0.45,mat='trim',cap='trim')  # porch deck
    s.column(-5.35,D2+1.65,0.45,2.95,0.12)
    s.column(0,D2+1.65,0.45,2.95,0.12)
    s.column(5.35,D2+1.65,0.45,2.95,0.12)
    s.chimney(5.7,0,EAVE-0.4,TOTAL+0.55,0.75)
    s.steps(F,0.5,w=2.3,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.8m/total 11.0m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
