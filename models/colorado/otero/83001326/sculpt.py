#!/usr/bin/env python3
"""Sculpt Rourke, Eugene, House (83001326), 619 Carson St., La Junta.
Evidence (text+photos): Description Condition excellent good deteriorated XX fair unexposed ruins Check one unaltered XX altered Check one _XX original site moved date Describe the present and original (iff known) physical appearance The Rourke House, constructed in 1898, is a two-story brick structure combining late Victorian with Colonial Revival elements. The residence sits on four corner lots (each lot 25 feet by 140 feet) on a lawn among many ash trees. On the alley, to the rear (east) of the house is a small building of around 1920 construction now used for storage,! The front (west) facade retains its original two-story portico which extends over the first and second floor central doorways. Above the two-story porch is a railing which runs across the later central gable. Originally the front section of the hipped roof displayed a double gable decorated with swags, which was later replaced with a single gable when the third floor was converted into an apartment.2 A door was placed in the gable, flanked by windows.
MATCH: score 34.0 dist 6.0m area 242m2 margin 11.0; chosen GERS 42d24e3c-8744-4006-b078-e5460e2d8bc3 v4. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 18.9m at 178.0deg, v depth 12.8m, front facade at +v (street side inference where not documented).
Form: 2-story hip roof, brick; two-story portico, turret. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='83001326'; NAME='Rourke, Eugene, House'; GERS='42d24e3c-8744-4006-b078-e5460e2d8bc3'
ANG=178.0; EAVE=6.8; TOTAL=11.0; W=18.9; D=12.8
WALL=[0.5, 0.26, 0.2, 1]; ROOF=[0.32, 0.3, 0.3, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='brick'
ANCHOR=(-103.54800126,37.98214934)
FOOTPRINTS=[{"gersId":'42d24e3c-8744-4006-b078-e5460e2d8bc3',"version":4,"outline":[[-103.5480083, 37.9820857], [-103.5480076, 37.9821026], [-103.5478977, 37.9820996], [-103.5478956, 37.9821482], [-103.5479546, 37.9821498], [-103.5479528, 37.9821899], [-103.5480091, 37.9821914], [-103.548008, 37.9822167], [-103.5481366, 37.9822202], [-103.5481423, 37.9820893], [-103.5480083, 37.9820857]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000b000000f19b679112e359c044aff5fbb4fd424068fd778e12e359c08528ba89b5fd42406ec383c110e359c014b58f70b5fd4240d4e7b4b810e359c0a2693f08b7fd424056ac2bb011e359c0f062ab15b7fd42401bf09ea811e359c0137b0d66b8fd4240449ac29412e359c0cbb4a272b8fd4240917c259012e359c0e30ade46b9fd424067af88ab14e359c03c3c3a64b9fd4240780371c314e359c032a0281ab5fd4240f19b679112e359c044aff5fbb4fd4240',-103.54800126,37.98214934)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_hip(-W2,W2,-D2,D2,EAVE,TOTAL,5.9,over=0.45)
    s.box(-1.6,1.6,D2-3.2,D2,0,EAVE+2.6,mat='wall')  # tower/steeple/cupola per evidence
    s.pyramid(0,D2-1.6,1.85,1.85,EAVE+2.6,TOTAL,mat='roof')
    # Stage 2: openings/features
    s.win(F,0.1,1.05,0.9,2.8,'rect')
    s.win(Bk,0.1,1.0,0.9,2.8,'rect')
    s.win(F,0.3,1.05,0.9,2.8,'rect')
    s.win(Bk,0.3,1.0,0.9,2.8,'rect')
    s.win(F,0.5,1.5,0.12,2.75,'door')
    s.win(Bk,0.5,1.0,0.9,2.8,'rect')
    s.win(F,0.7,1.05,0.9,2.8,'rect')
    s.win(Bk,0.7,1.0,0.9,2.8,'rect')
    s.win(F,0.9,1.05,0.9,2.8,'rect')
    s.win(Bk,0.9,1.0,0.9,2.8,'rect')
    s.win(Lf,0.125,1.0,0.9,2.8,'rect'); s.win(Rt,0.125,1.0,0.9,2.8,'rect')
    s.win(Lf,0.375,1.0,0.9,2.8,'rect'); s.win(Rt,0.375,1.0,0.9,2.8,'rect')
    s.win(Lf,0.625,1.0,0.9,2.8,'rect'); s.win(Rt,0.625,1.0,0.9,2.8,'rect')
    s.win(Lf,0.875,1.0,0.9,2.8,'rect'); s.win(Rt,0.875,1.0,0.9,2.8,'rect')
    s.win(F,0.1,1.05,4.05,5.95,'rect')
    s.win(Bk,0.1,1.0,4.05,5.95,'rect')
    s.win(F,0.3,1.05,4.05,5.95,'rect')
    s.win(Bk,0.3,1.0,4.05,5.95,'rect')
    s.win(F,0.5,1.05,4.05,5.95,'rect')
    s.win(Bk,0.5,1.0,4.05,5.95,'rect')
    s.win(F,0.7,1.05,4.05,5.95,'rect')
    s.win(Bk,0.7,1.0,4.05,5.95,'rect')
    s.win(F,0.9,1.05,4.05,5.95,'rect')
    s.win(Bk,0.9,1.0,4.05,5.95,'rect')
    s.win(Lf,0.125,1.0,4.05,5.95,'rect'); s.win(Rt,0.125,1.0,4.05,5.95,'rect')
    s.win(Lf,0.375,1.0,4.05,5.95,'rect'); s.win(Rt,0.375,1.0,4.05,5.95,'rect')
    s.win(Lf,0.625,1.0,4.05,5.95,'rect'); s.win(Rt,0.625,1.0,4.05,5.95,'rect')
    s.win(Lf,0.875,1.0,4.05,5.95,'rect'); s.win(Rt,0.875,1.0,4.05,5.95,'rect')
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.45,EAVE,mat='trim',off=0.09)  # cornice/eave band
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat='trim',off=0.07)  # foundation/watertable
    s.band(-W2,W2,-D2,D2,3.5,3.75,mat='trim',off=0.05)  # stringcourse
    s.prism([(-5.2,D2),(5.2,D2),(5.2,D2+1.9),(-5.2,D2+1.9)],2.95,3.18,mat='roof',cap='roof')  # porch roof
    s.prism([(-5.2,D2),(5.2,D2),(5.2,D2+1.9),(-5.2,D2+1.9)],0.25,0.45,mat='trim',cap='trim')  # porch deck
    s.column(-4.95,D2+1.65,0.45,2.95,0.12)
    s.column(0,D2+1.65,0.45,2.95,0.12)
    s.column(4.95,D2+1.65,0.45,2.95,0.12)
    s.chimney(5.3,0,EAVE-0.4,TOTAL+0.55,0.75)
    s.steps(F,0.5,w=2.3,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.8m/total 11.0m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
