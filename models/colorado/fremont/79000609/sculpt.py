#!/usr/bin/env python3
"""Sculpt McClure House (79000609), 323-331 Main St., Canon City.
Evidence (text+photos): The three parts are the main section, a three-story building standing at the corner; the back section, an attached two story structure with a mansard roof, situated along 4th Street; and the west section, a two story structure attached to the main section on Main Street. The building material is brick set is courses of stretcher bond. The main or north facade has eighteen bays, the east facade eleven bays. The windows on the second and third stories are tall, narrow, two-sashed and double-hung. Those along the north facade have decorative treatment consisting of radiating voussoirs with keystone on the second story, and a flat arch with keystone on the third story. At the roof line both the main and west sections have an attractive decorative treatment in their corbelling and cornicework.
MATCH: score 26.1 dist 13.9m area 522m2 margin 5.6; chosen GERS 3f6c4b0a-c1c7-43ce-bd76-04bbe9930425 v1. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 27.2m at 30.8deg, v depth 19.2m, front facade at +v (street side inference where not documented).
Form: 3-story flat roof, brick/stone; commercial block arched windows. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='79000609'; NAME='McClure House'; GERS='3f6c4b0a-c1c7-43ce-bd76-04bbe9930425'
ANG=30.8; EAVE=9.9; TOTAL=10.6; W=27.2; D=19.2
WALL=[0.6, 0.48, 0.38, 1]; ROOF=[0.32, 0.3, 0.3, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='brick/stone'
ANCHOR=(-105.24244944,38.439981440000004)
FOOTPRINTS=[{"gersId":'3f6c4b0a-c1c7-43ce-bd76-04bbe9930425',"version":1,"outline":[[-105.2425064, 38.4400365], [-105.2426253, 38.4399779], [-105.2425113, 38.4398313], [-105.2422451, 38.4399567], [-105.2423591, 38.4401048], [-105.2425064, 38.4400365]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000600000086449039854f5ac0ed45b41d53384340a92b442c874f5ac03cbb213251384340459a1d4e854f5ac0eba05c644c384340718797f1804f5ac0fb134b8050384340d518becf824f5ac00468a55a5538434086449039854f5ac0ed45b41d53384340',-105.24244944,38.439981440000004)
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
    s.win(Lf,0.1,1.0,0.9,2.8,'arch'); s.win(Rt,0.1,1.0,0.9,2.8,'arch')
    s.win(Lf,0.3,1.0,0.9,2.8,'arch'); s.win(Rt,0.3,1.0,0.9,2.8,'arch')
    s.win(Lf,0.5,1.0,0.9,2.8,'arch'); s.win(Rt,0.5,1.0,0.9,2.8,'arch')
    s.win(Lf,0.7,1.0,0.9,2.8,'arch'); s.win(Rt,0.7,1.0,0.9,2.8,'arch')
    s.win(Lf,0.9,1.0,0.9,2.8,'arch'); s.win(Rt,0.9,1.0,0.9,2.8,'arch')
    s.win(F,0.062,1.05,4.05,5.95,'arch')
    s.win(Bk,0.062,1.0,4.05,5.95,'arch')
    s.win(F,0.188,1.05,4.05,5.95,'arch')
    s.win(Bk,0.188,1.0,4.05,5.95,'arch')
    s.win(F,0.312,1.05,4.05,5.95,'arch')
    s.win(Bk,0.312,1.0,4.05,5.95,'arch')
    s.win(F,0.438,1.05,4.05,5.95,'arch')
    s.win(Bk,0.438,1.0,4.05,5.95,'arch')
    s.win(F,0.562,1.05,4.05,5.95,'arch')
    s.win(Bk,0.562,1.0,4.05,5.95,'arch')
    s.win(F,0.688,1.05,4.05,5.95,'arch')
    s.win(Bk,0.688,1.0,4.05,5.95,'arch')
    s.win(F,0.812,1.05,4.05,5.95,'arch')
    s.win(Bk,0.812,1.0,4.05,5.95,'arch')
    s.win(F,0.938,1.05,4.05,5.95,'arch')
    s.win(Bk,0.938,1.0,4.05,5.95,'arch')
    s.win(Lf,0.1,1.0,4.05,5.95,'arch'); s.win(Rt,0.1,1.0,4.05,5.95,'arch')
    s.win(Lf,0.3,1.0,4.05,5.95,'arch'); s.win(Rt,0.3,1.0,4.05,5.95,'arch')
    s.win(Lf,0.5,1.0,4.05,5.95,'arch'); s.win(Rt,0.5,1.0,4.05,5.95,'arch')
    s.win(Lf,0.7,1.0,4.05,5.95,'arch'); s.win(Rt,0.7,1.0,4.05,5.95,'arch')
    s.win(Lf,0.9,1.0,4.05,5.95,'arch'); s.win(Rt,0.9,1.0,4.05,5.95,'arch')
    s.win(F,0.062,1.05,7.2,9.1,'arch')
    s.win(Bk,0.062,1.0,7.2,9.1,'arch')
    s.win(F,0.188,1.05,7.2,9.1,'arch')
    s.win(Bk,0.188,1.0,7.2,9.1,'arch')
    s.win(F,0.312,1.05,7.2,9.1,'arch')
    s.win(Bk,0.312,1.0,7.2,9.1,'arch')
    s.win(F,0.438,1.05,7.2,9.1,'arch')
    s.win(Bk,0.438,1.0,7.2,9.1,'arch')
    s.win(F,0.562,1.05,7.2,9.1,'arch')
    s.win(Bk,0.562,1.0,7.2,9.1,'arch')
    s.win(F,0.688,1.05,7.2,9.1,'arch')
    s.win(Bk,0.688,1.0,7.2,9.1,'arch')
    s.win(F,0.812,1.05,7.2,9.1,'arch')
    s.win(Bk,0.812,1.0,7.2,9.1,'arch')
    s.win(F,0.938,1.05,7.2,9.1,'arch')
    s.win(Bk,0.938,1.0,7.2,9.1,'arch')
    s.win(Lf,0.1,1.0,7.2,9.1,'arch'); s.win(Rt,0.1,1.0,7.2,9.1,'arch')
    s.win(Lf,0.3,1.0,7.2,9.1,'arch'); s.win(Rt,0.3,1.0,7.2,9.1,'arch')
    s.win(Lf,0.5,1.0,7.2,9.1,'arch'); s.win(Rt,0.5,1.0,7.2,9.1,'arch')
    s.win(Lf,0.7,1.0,7.2,9.1,'arch'); s.win(Rt,0.7,1.0,7.2,9.1,'arch')
    s.win(Lf,0.9,1.0,7.2,9.1,'arch'); s.win(Rt,0.9,1.0,7.2,9.1,'arch')
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.45,EAVE,mat='trim',off=0.09)  # cornice/eave band
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat='trim',off=0.07)  # foundation/watertable
    s.band(-W2,W2,-D2,D2,3.5,3.75,mat='trim',off=0.05)  # stringcourse
    s.chimney(7.6,0,EAVE-0.4,TOTAL+0.55,0.75)
    s.steps(F,0.5,w=2.3,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 9.9m/total 10.6m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
