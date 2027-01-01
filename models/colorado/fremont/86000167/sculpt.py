#!/usr/bin/env python3
"""Sculpt US Post Office and Federal Building--Canon City Main (86000167), Fifth St. and Macon Ave., Canon City.
Evidence (text+photos): DESCRIBE THE PRESENT AND ORIGINAL (IF KNOWN) PHYSICAL APPEARANCE The Canon City Main Post Office is a rectangular box with Renaissance Revival detailing. The one and one-half story building is constructed of reinforced concrete and hollow tile with a facing of terracotta. The floor plan is roughly rectangular with its main entrance and lobby facing to the south. Features of note include: the front arched windows and entrance with simple pilasters, medallions between the arches, large bases with a balustrade, and oversized keystones, oversize iron lanterns flanking the main entrance, large windows with molded sills supported by corbels and triangular pedimented heads, a wide cornice with dentils, and a tile roof. In plan and elevation, the structure represents the Supervising Architect's classical box: a one and one-half story section in front and a one story section in the rear.
MATCH: score 33.2 dist 6.8m area 535m2 margin 17.2; chosen GERS 6c1ccad7-24b5-4fce-9d61-66c41e642154 v2. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 25.4m at 30.8deg, v depth 21.1m, front facade at +v (street side inference where not documented).
Form: 1-story hip roof, brick/terra cotta; arched windows, tile hip. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='86000167'; NAME='US Post Office and Federal Building--Canon City Main'; GERS='6c1ccad7-24b5-4fce-9d61-66c41e642154'
ANG=30.8; EAVE=3.6; TOTAL=9.9; W=25.4; D=21.1
WALL=[0.72, 0.6, 0.46, 1]; ROOF=[0.5, 0.28, 0.2, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='brick/terra cotta'
ANCHOR=(-105.24121350833333,38.441713541666665)
FOOTPRINTS=[{"gersId":'6c1ccad7-24b5-4fce-9d61-66c41e642154',"version":2,"outline":[[-105.2413503, 38.4416307], [-105.2412742, 38.4415314], [-105.240986, 38.441667], [-105.2410643, 38.4417691], [-105.2411109, 38.4417471], [-105.2411432, 38.4417892], [-105.2411954, 38.4417647], [-105.2412293, 38.4418089], [-105.2413101, 38.4417709], [-105.2412755, 38.4417257], [-105.2413283, 38.4417009], [-105.2412946, 38.4416569], [-105.2413503, 38.4416307]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000d0000004e588748724f5ac06db4d25a8738434097975709714f5ac01c94d51984384340cf328b506c4f5ac0795c548b88384340ec2ef5986d4f5ac01271cee38b384340628d695c6e4f5ac02acd412b8b384340c769e3e36e4f5ac0eedc6a8c8c38434085bcd4be6f4f5ac07d83e5be8b3843409195044d704f5ac0764aac318d38434073ecea9f714f5ac089e9e7f28b384340de74cb0e714f5ac0bfa6bd778a3843405b0641ec714f5ac0900eb4a789384340e4ece75e714f5ac0c0c69a36883843404e588748724f5ac06db4d25a87384340',-105.24121350833333,38.441713541666665)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_hip(-W2,W2,-D2,D2,EAVE,TOTAL,9.7,over=0.45)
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
    s.win(Lf,0.083,1.0,0.9,2.8,'arch'); s.win(Rt,0.083,1.0,0.9,2.8,'arch')
    s.win(Lf,0.25,1.0,0.9,2.8,'arch'); s.win(Rt,0.25,1.0,0.9,2.8,'arch')
    s.win(Lf,0.417,1.0,0.9,2.8,'arch'); s.win(Rt,0.417,1.0,0.9,2.8,'arch')
    s.win(Lf,0.583,1.0,0.9,2.8,'arch'); s.win(Rt,0.583,1.0,0.9,2.8,'arch')
    s.win(Lf,0.75,1.0,0.9,2.8,'arch'); s.win(Rt,0.75,1.0,0.9,2.8,'arch')
    s.win(Lf,0.917,1.0,0.9,2.8,'arch'); s.win(Rt,0.917,1.0,0.9,2.8,'arch')
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.45,EAVE,mat='trim',off=0.09)  # cornice/eave band
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat='trim',off=0.07)  # foundation/watertable
    s.steps(F,0.5,w=2.3,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 9.9m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
