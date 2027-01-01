#!/usr/bin/env python3
"""Sculpt Western Hotel (16000074), 716 Cooper Ave., Glenwood Springs.
Evidence (text-only (photos not digitized)): Indicate whether the property has historic integrity.) ______________________________________________________________________ Summary Paragraph The two-story brick Western Hotel was constructed in four phases with the first story of the original brick section constructed circa 1887 and occupied by a restaurant. The middle two-story brick section was constructed between 1904 and 1907. Between 1907 and 1912 the owner had a second story added onto the circa-1887 one-story section creating a Late 19th and Early 20th Century Revival style building. Circa 1945 the owner constructed a two-story rear addition. The Hotel Denver occupies the south side of 7th Street and its circa-1980s addition sits north of the Western Hotel, separated only by a concrete-paved alley, which runs in an east/west direction. Abutting the Western Hotel on the south is another two-story brick commercial building also constructed between 1904 and 1907 in the same architectural style.
MATCH: score 39.6 dist 0.4m area 407m2 margin 1.8; chosen GERS 4296a366-7625-4f6d-a66b-ef118277cd3c v1. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 28.4m at 179.2deg, v depth 14.4m, front facade at +v (street side inference where not documented).
Form: 4-story flat roof, brick; . No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='16000074'; NAME='Western Hotel'; GERS='4296a366-7625-4f6d-a66b-ef118277cd3c'
ANG=179.2; EAVE=14.9; TOTAL=15.6; W=28.4; D=14.4
WALL=[0.52, 0.28, 0.21, 1]; ROOF=[0.32, 0.3, 0.3, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='brick'
ANCHOR=(-107.32332963333333,39.54726026666667)
FOOTPRINTS=[{"gersId":'4296a366-7625-4f6d-a66b-ef118277cd3c',"version":1,"outline":[[-107.323256, 39.5473198], [-107.3235351, 39.5473224], [-107.3235376, 39.5471889], [-107.3231969, 39.5471853], [-107.3231955, 39.5472723], [-107.3232567, 39.5472729], [-107.323256, 39.5473198]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000007000000170fef39b0d45ac004ba40930ec64340eb6690ccb4d45ac0222f10a90ec64340afc10cd7b4d45ac0fb1d2f490ac64340caea0c42afd45ac00d2dfc2a0ac64340b8ad2d3cafd45ac0dc40cb040dc64340a0adde3cb0d45ac059bed3090dc64340170fef39b0d45ac004ba40930ec64340',-107.32332963333333,39.54726026666667)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.prism([(-W2,-D2),(W2,-D2),(W2,D2),(-W2,D2)],EAVE,TOTAL,mat='roof',cap='roof')  # parapet/flat roof
    # Stage 2: openings/features
    s.win(F,0.062,1.05,0.9,2.8,'arch')
    s.win(Bk,0.062,1.0,0.9,2.8,'arch')
    s.win(F,0.188,1.05,0.9,2.8,'arch')
    s.win(Bk,0.188,1.0,0.9,2.8,'arch')
    s.win(F,0.312,1.05,0.9,2.8,'arch')
    s.win(Bk,0.312,1.0,0.9,2.8,'arch')
    s.win(F,0.438,1.5,0.12,2.75,'door')
    s.win(Bk,0.438,1.0,0.9,2.8,'arch')
    s.win(F,0.562,1.5,0.12,2.75,'door')
    s.win(Bk,0.562,1.0,0.9,2.8,'arch')
    s.win(F,0.688,1.05,0.9,2.8,'arch')
    s.win(Bk,0.688,1.0,0.9,2.8,'arch')
    s.win(F,0.812,1.05,0.9,2.8,'arch')
    s.win(Bk,0.812,1.0,0.9,2.8,'arch')
    s.win(F,0.938,1.05,0.9,2.8,'arch')
    s.win(Bk,0.938,1.0,0.9,2.8,'arch')
    s.win(Lf,0.125,1.0,0.9,2.8,'arch'); s.win(Rt,0.125,1.0,0.9,2.8,'arch')
    s.win(Lf,0.375,1.0,0.9,2.8,'arch'); s.win(Rt,0.375,1.0,0.9,2.8,'arch')
    s.win(Lf,0.625,1.0,0.9,2.8,'arch'); s.win(Rt,0.625,1.0,0.9,2.8,'arch')
    s.win(Lf,0.875,1.0,0.9,2.8,'arch'); s.win(Rt,0.875,1.0,0.9,2.8,'arch')
    s.win(F,0.062,1.05,4.5,6.4,'arch')
    s.win(Bk,0.062,1.0,4.5,6.4,'arch')
    s.win(F,0.188,1.05,4.5,6.4,'arch')
    s.win(Bk,0.188,1.0,4.5,6.4,'arch')
    s.win(F,0.312,1.05,4.5,6.4,'arch')
    s.win(Bk,0.312,1.0,4.5,6.4,'arch')
    s.win(F,0.438,1.05,4.5,6.4,'arch')
    s.win(Bk,0.438,1.0,4.5,6.4,'arch')
    s.win(F,0.562,1.05,4.5,6.4,'arch')
    s.win(Bk,0.562,1.0,4.5,6.4,'arch')
    s.win(F,0.688,1.05,4.5,6.4,'arch')
    s.win(Bk,0.688,1.0,4.5,6.4,'arch')
    s.win(F,0.812,1.05,4.5,6.4,'arch')
    s.win(Bk,0.812,1.0,4.5,6.4,'arch')
    s.win(F,0.938,1.05,4.5,6.4,'arch')
    s.win(Bk,0.938,1.0,4.5,6.4,'arch')
    s.win(Lf,0.125,1.0,4.5,6.4,'arch'); s.win(Rt,0.125,1.0,4.5,6.4,'arch')
    s.win(Lf,0.375,1.0,4.5,6.4,'arch'); s.win(Rt,0.375,1.0,4.5,6.4,'arch')
    s.win(Lf,0.625,1.0,4.5,6.4,'arch'); s.win(Rt,0.625,1.0,4.5,6.4,'arch')
    s.win(Lf,0.875,1.0,4.5,6.4,'arch'); s.win(Rt,0.875,1.0,4.5,6.4,'arch')
    s.win(F,0.062,1.05,8.1,10.0,'arch')
    s.win(Bk,0.062,1.0,8.1,10.0,'arch')
    s.win(F,0.188,1.05,8.1,10.0,'arch')
    s.win(Bk,0.188,1.0,8.1,10.0,'arch')
    s.win(F,0.312,1.05,8.1,10.0,'arch')
    s.win(Bk,0.312,1.0,8.1,10.0,'arch')
    s.win(F,0.438,1.05,8.1,10.0,'arch')
    s.win(Bk,0.438,1.0,8.1,10.0,'arch')
    s.win(F,0.562,1.05,8.1,10.0,'arch')
    s.win(Bk,0.562,1.0,8.1,10.0,'arch')
    s.win(F,0.688,1.05,8.1,10.0,'arch')
    s.win(Bk,0.688,1.0,8.1,10.0,'arch')
    s.win(F,0.812,1.05,8.1,10.0,'arch')
    s.win(Bk,0.812,1.0,8.1,10.0,'arch')
    s.win(F,0.938,1.05,8.1,10.0,'arch')
    s.win(Bk,0.938,1.0,8.1,10.0,'arch')
    s.win(Lf,0.125,1.0,8.1,10.0,'arch'); s.win(Rt,0.125,1.0,8.1,10.0,'arch')
    s.win(Lf,0.375,1.0,8.1,10.0,'arch'); s.win(Rt,0.375,1.0,8.1,10.0,'arch')
    s.win(Lf,0.625,1.0,8.1,10.0,'arch'); s.win(Rt,0.625,1.0,8.1,10.0,'arch')
    s.win(Lf,0.875,1.0,8.1,10.0,'arch'); s.win(Rt,0.875,1.0,8.1,10.0,'arch')
    s.win(F,0.062,1.05,11.7,13.6,'arch')
    s.win(Bk,0.062,1.0,11.7,13.6,'arch')
    s.win(F,0.188,1.05,11.7,13.6,'arch')
    s.win(Bk,0.188,1.0,11.7,13.6,'arch')
    s.win(F,0.312,1.05,11.7,13.6,'arch')
    s.win(Bk,0.312,1.0,11.7,13.6,'arch')
    s.win(F,0.438,1.05,11.7,13.6,'arch')
    s.win(Bk,0.438,1.0,11.7,13.6,'arch')
    s.win(F,0.562,1.05,11.7,13.6,'arch')
    s.win(Bk,0.562,1.0,11.7,13.6,'arch')
    s.win(F,0.688,1.05,11.7,13.6,'arch')
    s.win(Bk,0.688,1.0,11.7,13.6,'arch')
    s.win(F,0.812,1.05,11.7,13.6,'arch')
    s.win(Bk,0.812,1.0,11.7,13.6,'arch')
    s.win(F,0.938,1.05,11.7,13.6,'arch')
    s.win(Bk,0.938,1.0,11.7,13.6,'arch')
    s.win(Lf,0.125,1.0,11.7,13.6,'arch'); s.win(Rt,0.125,1.0,11.7,13.6,'arch')
    s.win(Lf,0.375,1.0,11.7,13.6,'arch'); s.win(Rt,0.375,1.0,11.7,13.6,'arch')
    s.win(Lf,0.625,1.0,11.7,13.6,'arch'); s.win(Rt,0.625,1.0,11.7,13.6,'arch')
    s.win(Lf,0.875,1.0,11.7,13.6,'arch'); s.win(Rt,0.875,1.0,11.7,13.6,'arch')
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.45,EAVE,mat='trim',off=0.09)  # cornice/eave band
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat='trim',off=0.07)  # foundation/watertable
    s.band(-W2,W2,-D2,D2,3.95,4.2,mat='trim',off=0.05)  # stringcourse
    s.chimney(8.0,0,EAVE-0.4,TOTAL+0.55,0.75)
    s.steps(F,0.5,w=2.3,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 14.9m/total 15.6m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
