#!/usr/bin/env python3
"""Sculpt Crystal Mill (85001493), Cty. Rd. 3, 7 mi. SE of Marble, Crystal.
Evidence (text+photos): Description___________________________ Condition __ excellent __ good __ fair XX deteriorated __ ruins __ unexposed Check one Check one __ unaltered XX altered XX^ original site __ moved date ____________________ Describe the present and original (if known) physical appearance The Crystal Mill is a log and frame structure built in 1892 originally as a powerhouse. The compressor house is hand peeled round log construction, V-notched at the corner joints. It is 20 ? by 50 f * with board and batten gabled ends. The south wall, only sections of which'remain, probably contained no openings The north wall has a window in the gable and an open portal into the gear house. The small one-story gear house is board and batten with gabled ends, the pitch of its roof matching that of the compressor house. The structure was once supported by the penstock posts on the water side and the bottom log of the compressor equipment house on the land side.
MATCH: score 26.8 dist 13.2m area 92m2 margin 26.8; chosen GERS ddf6b345-ca10-42de-a9df-38acb5876dba v4. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 14.7m at 133.3deg, v depth 6.2m, front facade at +v (street side inference where not documented).
Form: 3-story gable roof, wood; mill tower over falls, modelled massing only. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='85001493'; NAME='Crystal Mill'; GERS='ddf6b345-ca10-42de-a9df-38acb5876dba'
ANG=133.3; EAVE=9.9; TOTAL=14.1; W=14.7; D=6.2
WALL=[0.5, 0.42, 0.34, 1]; ROOF=[0.32, 0.3, 0.3, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='wood'
ANCHOR=(-107.10443115000001,39.058960275000004)
FOOTPRINTS=[{"gersId":'ddf6b345-ca10-42de-a9df-38acb5876dba',"version":4,"outline":[[-107.1044629, 39.0590278], [-107.1045158, 39.0589894], [-107.1043994, 39.0588927], [-107.1043465, 39.0589312], [-107.1044629, 39.0590278]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000050000004dc92885afc65ac0054713398e87434094ba0963b0c65ac0c4e7f3f68c874340362ed27aaec65ac0903cc6cb89874340ef3cf19cadc65ac0665bbc0e8b8743404dc92885afc65ac0054713398e874340',-107.10443115000001,39.058960275000004)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_gable(-W2,W2,-D2,D2,EAVE,TOTAL,axis='u',over=0.45)
    s.box(-1.6,1.6,D2-3.2,D2,0,EAVE+2.6,mat='wall')  # tower/steeple/cupola per evidence
    s.pyramid(0,D2-1.6,1.85,1.85,EAVE+2.6,TOTAL,mat='roof')
    # Stage 2: openings/features
    s.win(F,0.125,1.05,0.9,2.8,'rect')
    s.win(Bk,0.125,1.0,0.9,2.8,'rect')
    s.win(F,0.375,1.5,0.12,2.75,'door')
    s.win(Bk,0.375,1.0,0.9,2.8,'rect')
    s.win(F,0.625,1.5,0.12,2.75,'door')
    s.win(Bk,0.625,1.0,0.9,2.8,'rect')
    s.win(F,0.875,1.05,0.9,2.8,'rect')
    s.win(Bk,0.875,1.0,0.9,2.8,'rect')
    s.win(Lf,0.25,1.0,0.9,2.8,'rect'); s.win(Rt,0.25,1.0,0.9,2.8,'rect')
    s.win(Lf,0.75,1.0,0.9,2.8,'rect'); s.win(Rt,0.75,1.0,0.9,2.8,'rect')
    s.win(F,0.125,1.05,4.05,5.95,'rect')
    s.win(Bk,0.125,1.0,4.05,5.95,'rect')
    s.win(F,0.375,1.05,4.05,5.95,'rect')
    s.win(Bk,0.375,1.0,4.05,5.95,'rect')
    s.win(F,0.625,1.05,4.05,5.95,'rect')
    s.win(Bk,0.625,1.0,4.05,5.95,'rect')
    s.win(F,0.875,1.05,4.05,5.95,'rect')
    s.win(Bk,0.875,1.0,4.05,5.95,'rect')
    s.win(Lf,0.25,1.0,4.05,5.95,'rect'); s.win(Rt,0.25,1.0,4.05,5.95,'rect')
    s.win(Lf,0.75,1.0,4.05,5.95,'rect'); s.win(Rt,0.75,1.0,4.05,5.95,'rect')
    s.win(F,0.125,1.05,7.2,9.1,'rect')
    s.win(Bk,0.125,1.0,7.2,9.1,'rect')
    s.win(F,0.375,1.05,7.2,9.1,'rect')
    s.win(Bk,0.375,1.0,7.2,9.1,'rect')
    s.win(F,0.625,1.05,7.2,9.1,'rect')
    s.win(Bk,0.625,1.0,7.2,9.1,'rect')
    s.win(F,0.875,1.05,7.2,9.1,'rect')
    s.win(Bk,0.875,1.0,7.2,9.1,'rect')
    s.win(Lf,0.25,1.0,7.2,9.1,'rect'); s.win(Rt,0.25,1.0,7.2,9.1,'rect')
    s.win(Lf,0.75,1.0,7.2,9.1,'rect'); s.win(Rt,0.75,1.0,7.2,9.1,'rect')
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.45,EAVE,mat='trim',off=0.09)  # cornice/eave band
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat='trim',off=0.07)  # foundation/watertable
    s.band(-W2,W2,-D2,D2,3.5,3.75,mat='trim',off=0.05)  # stringcourse
    s.steps(F,0.5,w=2.3,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 9.9m/total 14.1m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
