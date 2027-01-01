#!/usr/bin/env python3
"""Sculpt Ertel Funeral Home (95001248), 42 N. Market St., Cortez.
Evidence (text+photos): The one-story building has textured, tan stucco walls that contrast with the red brick accents and red roof tile. Smooth stucco is shaped into lintels and lug sills that contain the multi-light windows. The irregularly shaped structure has multiple roof lines comprised of flat sections behind parapets, shed roof extensions and a gabled projection. The red ceramic Mission tile covers the sloped roofs and caps the parapet walls. The focal point of the building is the gabled projection which is reminiscent of a campanario. Flanked by a wrought iron railing, three steps lead to a platform and the slightly projecting gabled entrance bay.
MATCH: score 39.0 dist 1.0m area 420m2 margin 11.7; chosen GERS 6cc129d0-1a3e-40f5-9ef6-dc9718df8691 v3. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 22.8m at 0.3deg, v depth 18.4m, front facade at +v (street side inference where not documented).
Form: 1-story hip roof, stucco; mission revival arched entry, tile roof. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='95001248'; NAME='Ertel Funeral Home'; GERS='6cc129d0-1a3e-40f5-9ef6-dc9718df8691'
ANG=0.3; EAVE=3.6; TOTAL=9.1; W=22.8; D=18.4
WALL=[0.82, 0.74, 0.62, 1]; ROOF=[0.55, 0.3, 0.2, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='stucco'
ANCHOR=(-108.58481219999999,37.3494397)
FOOTPRINTS=[{"gersId":'6cc129d0-1a3e-40f5-9ef6-dc9718df8691',"version":3,"outline":[[-108.584684, 37.349475], [-108.584745, 37.349475], [-108.584746, 37.34955], [-108.584992, 37.349549], [-108.584992, 37.349439], [-108.584871, 37.349439], [-108.584871, 37.349384], [-108.584769, 37.349384], [-108.584769, 37.349351], [-108.584683, 37.349351], [-108.584684, 37.349475]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000b000000a59f70766b255bc082e2c798bbac4240f8df4a766c255bc082e2c798bbac4240e09d7c7a6c255bc08d28ed0dbeac4240fc1a498270255bc0bdac8905beac4240fc1a498270255bc03579ca6abaac42403f58c6866e255bc03579ca6abaac42403f58c6866e255bc072df6a9db8ac4240bcadf4da6c255bc072df6a9db8ac4240bcadf4da6c255bc096e99788b7ac4240bde13e726b255bc096e99788b7ac4240a59f70766b255bc082e2c798bbac4240',-108.58481219999999,37.3494397)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_hip(-W2,W2,-D2,D2,EAVE,TOTAL,8.5,over=0.45)
    s.box(-1.6,1.6,D2-3.2,D2,0,EAVE+2.6,mat='wall')  # tower/steeple/cupola per evidence
    s.pyramid(0,D2-1.6,1.85,1.85,EAVE+2.6,TOTAL,mat='roof')
    # Stage 2: openings/features
    s.win(F,0.071,1.05,0.9,2.8,'arch')
    s.win(Bk,0.071,1.0,0.9,2.8,'arch')
    s.win(F,0.214,1.05,0.9,2.8,'arch')
    s.win(Bk,0.214,1.0,0.9,2.8,'arch')
    s.win(F,0.357,1.05,0.9,2.8,'arch')
    s.win(Bk,0.357,1.0,0.9,2.8,'arch')
    s.win(F,0.5,1.5,0.12,2.75,'door')
    s.win(Bk,0.5,1.0,0.9,2.8,'arch')
    s.win(F,0.643,1.05,0.9,2.8,'arch')
    s.win(Bk,0.643,1.0,0.9,2.8,'arch')
    s.win(F,0.786,1.05,0.9,2.8,'arch')
    s.win(Bk,0.786,1.0,0.9,2.8,'arch')
    s.win(F,0.929,1.05,0.9,2.8,'arch')
    s.win(Bk,0.929,1.0,0.9,2.8,'arch')
    s.win(Lf,0.1,1.0,0.9,2.8,'arch'); s.win(Rt,0.1,1.0,0.9,2.8,'arch')
    s.win(Lf,0.3,1.0,0.9,2.8,'arch'); s.win(Rt,0.3,1.0,0.9,2.8,'arch')
    s.win(Lf,0.5,1.0,0.9,2.8,'arch'); s.win(Rt,0.5,1.0,0.9,2.8,'arch')
    s.win(Lf,0.7,1.0,0.9,2.8,'arch'); s.win(Rt,0.7,1.0,0.9,2.8,'arch')
    s.win(Lf,0.9,1.0,0.9,2.8,'arch'); s.win(Rt,0.9,1.0,0.9,2.8,'arch')
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.45,EAVE,mat='trim',off=0.09)  # cornice/eave band
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat='trim',off=0.07)  # foundation/watertable
    s.chimney(6.4,0,EAVE-0.4,TOTAL+0.55,0.75)
    s.steps(F,0.5,w=2.3,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 9.1m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
