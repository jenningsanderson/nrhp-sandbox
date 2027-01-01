#!/usr/bin/env python3
"""Sculpt Holy Cross Abbey (83001320), US 50, Canon City.
Evidence (text+photos): Description Condition X excellent good fair deteriorated ruins unexposed Check one unaltered X altered Check one _X original site moved date Describe the present and original (if known) physical appearance The Holy Cross Abbey (1924-1926) is a 3% story T-shaped building located about % mile east of Canon City, Colorado. Facing south, the building measures three hundred feet north-south by one hundred ten feet east-west. This can be seen in the bay window, the treatment of the triangular pediments on both sides of the building (Pictures 5 and 6) and the tall, fluted chimney (Picture 3 ). The result is an English feeling which is reinforced by the upper story gables and the Abbot's quarters immediately to the north of the chapel. (Picture 5) What seems, at first, to be the English half-timbered style is, in reality, nothing more than stucco .and. The focal point for the entire structure is the tower on the south end.
MATCH: score 102.8 dist 0.0m area 1658m2 margin 85.4; chosen GERS 8422a61f-090b-4569-9ab1-2eddc1cee265 v2. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 48.9m at 92.2deg, v depth 33.9m, front facade at +v (street side inference where not documented).
Form: 3-story gable roof, stone/brick; abbey complex main block only, towers. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='83001320'; NAME='Holy Cross Abbey'; GERS='8422a61f-090b-4569-9ab1-2eddc1cee265'
ANG=92.2; EAVE=9.9; TOTAL=21.4; W=48.9; D=33.9
WALL=[0.65, 0.52, 0.4, 1]; ROOF=[0.32, 0.3, 0.3, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='stone/brick'
ANCHOR=(-105.20088173599999,38.448752508)
FOOTPRINTS=[{"gersId":'8422a61f-090b-4569-9ab1-2eddc1cee265',"version":2,"outline":[[-105.2008036, 38.4487912], [-105.2008181, 38.4491948], [-105.201, 38.4491908], [-105.2009863, 38.4488147], [-105.2010253, 38.4488137], [-105.2010244, 38.4487908], [-105.2010554, 38.44879], [-105.201055, 38.4487806], [-105.2010543, 38.4487666], [-105.2012485, 38.448761], [-105.2012426, 38.4486378], [-105.2009416, 38.4486466], [-105.2009396, 38.4486042], [-105.2009051, 38.4486049], [-105.2008929, 38.4486053], [-105.2008909, 38.4485136], [-105.2007402, 38.4485187], [-105.2007494, 38.4486993], [-105.2006936, 38.4487011], [-105.2006492, 38.4487294], [-105.2006504, 38.4487514], [-105.2006609, 38.4487614], [-105.2006614, 38.4487756], [-105.200677, 38.4487753], [-105.2006777, 38.4487939], [-105.2008036, 38.4487912]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000001a000000d2ba57f7d94c5ac0c65d73fd7139434079fc2834da4c5ac042c417377f394340be9f1a2fdd4c5ac000d589157f3943406b5ca4f5dc4c5ac0663b95c272394340ca4a3899dd4c5ac096bf31ba72394340acec7195dd4c5ac0725f18fa71394340caeb7717de4c5ac0cc6262f371394340a06cca15de4c5ac0250a88a47139434017ceda12de4c5ac0c044172f713943409f776341e14c5ac0315c1d0071394340f863a428e14c5ac0ec5fa3f66c394340fa19283adc4c5ac0153b75406d3943402a9ec431dc4c5ac093ecc7dc6b394340608610a1db4c5ac0a529a7e26b394340e9dfe46ddb4c5ac0f82702e66b39434019648165db4c5ac0d6e7c5e468394340857f6cedd84c5ac07d128e0f6939434044ec0214d94c5ac07a9e89fa6e3943400e21f829d84c5ac0f116a3096f394340fdfdbd6fd74c5ac079e008f76f3943407a7bc674d74c5ac0618495af7039434080c5d0a0d74c5ac0855a78037139434074a4e9a2d74c5ac0139f967a71394340cd0358e4d74c5ac0556012787139434056a247e7d74c5ac07892191472394340d2ba57f7d94c5ac0c65d73fd71394340',-105.20088173599999,38.448752508)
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
    s.win(Lf,0.056,1.0,0.9,2.8,'arch'); s.win(Rt,0.056,1.0,0.9,2.8,'arch')
    s.win(Lf,0.167,1.0,0.9,2.8,'arch'); s.win(Rt,0.167,1.0,0.9,2.8,'arch')
    s.win(Lf,0.278,1.0,0.9,2.8,'arch'); s.win(Rt,0.278,1.0,0.9,2.8,'arch')
    s.win(Lf,0.389,1.0,0.9,2.8,'arch'); s.win(Rt,0.389,1.0,0.9,2.8,'arch')
    s.win(Lf,0.5,1.0,0.9,2.8,'arch'); s.win(Rt,0.5,1.0,0.9,2.8,'arch')
    s.win(Lf,0.611,1.0,0.9,2.8,'arch'); s.win(Rt,0.611,1.0,0.9,2.8,'arch')
    s.win(Lf,0.722,1.0,0.9,2.8,'arch'); s.win(Rt,0.722,1.0,0.9,2.8,'arch')
    s.win(Lf,0.833,1.0,0.9,2.8,'arch'); s.win(Rt,0.833,1.0,0.9,2.8,'arch')
    s.win(Lf,0.944,1.0,0.9,2.8,'arch'); s.win(Rt,0.944,1.0,0.9,2.8,'arch')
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
    s.win(Lf,0.056,1.0,4.05,5.95,'arch'); s.win(Rt,0.056,1.0,4.05,5.95,'arch')
    s.win(Lf,0.167,1.0,4.05,5.95,'arch'); s.win(Rt,0.167,1.0,4.05,5.95,'arch')
    s.win(Lf,0.278,1.0,4.05,5.95,'arch'); s.win(Rt,0.278,1.0,4.05,5.95,'arch')
    s.win(Lf,0.389,1.0,4.05,5.95,'arch'); s.win(Rt,0.389,1.0,4.05,5.95,'arch')
    s.win(Lf,0.5,1.0,4.05,5.95,'arch'); s.win(Rt,0.5,1.0,4.05,5.95,'arch')
    s.win(Lf,0.611,1.0,4.05,5.95,'arch'); s.win(Rt,0.611,1.0,4.05,5.95,'arch')
    s.win(Lf,0.722,1.0,4.05,5.95,'arch'); s.win(Rt,0.722,1.0,4.05,5.95,'arch')
    s.win(Lf,0.833,1.0,4.05,5.95,'arch'); s.win(Rt,0.833,1.0,4.05,5.95,'arch')
    s.win(Lf,0.944,1.0,4.05,5.95,'arch'); s.win(Rt,0.944,1.0,4.05,5.95,'arch')
    s.win(F,0.056,1.05,7.2,9.1,'arch')
    s.win(Bk,0.056,1.0,7.2,9.1,'arch')
    s.win(F,0.167,1.05,7.2,9.1,'arch')
    s.win(Bk,0.167,1.0,7.2,9.1,'arch')
    s.win(F,0.278,1.05,7.2,9.1,'arch')
    s.win(Bk,0.278,1.0,7.2,9.1,'arch')
    s.win(F,0.389,1.05,7.2,9.1,'arch')
    s.win(Bk,0.389,1.0,7.2,9.1,'arch')
    s.win(F,0.5,1.05,7.2,9.1,'arch')
    s.win(Bk,0.5,1.0,7.2,9.1,'arch')
    s.win(F,0.611,1.05,7.2,9.1,'arch')
    s.win(Bk,0.611,1.0,7.2,9.1,'arch')
    s.win(F,0.722,1.05,7.2,9.1,'arch')
    s.win(Bk,0.722,1.0,7.2,9.1,'arch')
    s.win(F,0.833,1.05,7.2,9.1,'arch')
    s.win(Bk,0.833,1.0,7.2,9.1,'arch')
    s.win(F,0.944,1.05,7.2,9.1,'arch')
    s.win(Bk,0.944,1.0,7.2,9.1,'arch')
    s.win(Lf,0.056,1.0,7.2,9.1,'arch'); s.win(Rt,0.056,1.0,7.2,9.1,'arch')
    s.win(Lf,0.167,1.0,7.2,9.1,'arch'); s.win(Rt,0.167,1.0,7.2,9.1,'arch')
    s.win(Lf,0.278,1.0,7.2,9.1,'arch'); s.win(Rt,0.278,1.0,7.2,9.1,'arch')
    s.win(Lf,0.389,1.0,7.2,9.1,'arch'); s.win(Rt,0.389,1.0,7.2,9.1,'arch')
    s.win(Lf,0.5,1.0,7.2,9.1,'arch'); s.win(Rt,0.5,1.0,7.2,9.1,'arch')
    s.win(Lf,0.611,1.0,7.2,9.1,'arch'); s.win(Rt,0.611,1.0,7.2,9.1,'arch')
    s.win(Lf,0.722,1.0,7.2,9.1,'arch'); s.win(Rt,0.722,1.0,7.2,9.1,'arch')
    s.win(Lf,0.833,1.0,7.2,9.1,'arch'); s.win(Rt,0.833,1.0,7.2,9.1,'arch')
    s.win(Lf,0.944,1.0,7.2,9.1,'arch'); s.win(Rt,0.944,1.0,7.2,9.1,'arch')
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.45,EAVE,mat='trim',off=0.09)  # cornice/eave band
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat='trim',off=0.07)  # foundation/watertable
    s.band(-W2,W2,-D2,D2,3.5,3.75,mat='trim',off=0.05)  # stringcourse
    s.chimney(13.7,0,EAVE-0.4,TOTAL+0.55,0.75)
    s.steps(F,0.5,w=2.3,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 9.9m/total 21.4m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
