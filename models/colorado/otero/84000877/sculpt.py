#!/usr/bin/env python3
"""Sculpt Finney, Dr. Frank, House (84000877), 608 Belleview Ave., La Junta.
Evidence (text+photos): The 2^ story brick Edwardian vernacular building was constructed in 1899 with elaborate Colonial Revival detailing. The house, asymmetrical with a side? gable roof, has as the most dominant features a two-story portico extending across the front facade, and a corner tower at the north end of the front wall. In addition to the classical elements, other trim that adds to the richness of the exterior include stone sills and lintels for most of the bays. On the south, the upper half of the two-story wrap-around porch has been enclosed. Just west of the porch is a round arched window with stained glass in the lunette and stone arch with keystone. The remaining windows on the wall are square with stone lintels and sills.
MATCH: score 37.2 dist 2.8m area 172m2 margin 7.6; chosen GERS 9d9d8187-2458-4dc8-b56b-85644fb41330 v4. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 21.0m at 1.3deg, v depth 8.2m, front facade at +v (street side inference where not documented).
Form: 2-story gable roof, brick; corner tower, two-story portico. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='84000877'; NAME='Finney, Dr. Frank, House'; GERS='9d9d8187-2458-4dc8-b56b-85644fb41330'
ANG=1.3; EAVE=6.8; TOTAL=11.0; W=21.0; D=8.2
WALL=[0.5, 0.26, 0.2, 1]; ROOF=[0.32, 0.3, 0.3, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='brick'
ANCHOR=(-103.54743566666667,37.98227408333333)
FOOTPRINTS=[{"gersId":'9d9d8187-2458-4dc8-b56b-85644fb41330',"version":4,"outline":[[-103.5475582, 37.9822292], [-103.5472955, 37.9822339], [-103.5472979, 37.9823155], [-103.5474519, 37.9823127], [-103.5474509, 37.9822776], [-103.5475596, 37.9822756], [-103.5475582, 37.9822292]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000007000000066a8c310be359c08f96b9afb9fd4240df6fb4e306e359c0e2c226d7b9fd4240d96ac5ed06e359c04c6da983bcfd424084a8b17309e359c005792c6cbcfd42409cea7f6f09e359c0f4cbbb45bbfd424018a76b370be359c053d4f434bbfd4240066a8c310be359c08f96b9afb9fd4240',-103.54743566666667,37.98227408333333)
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
    s.win(Lf,0.25,1.0,0.9,2.8,'arch'); s.win(Rt,0.25,1.0,0.9,2.8,'arch')
    s.win(Lf,0.75,1.0,0.9,2.8,'arch'); s.win(Rt,0.75,1.0,0.9,2.8,'arch')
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
    s.win(Lf,0.25,1.0,4.05,5.95,'arch'); s.win(Rt,0.25,1.0,4.05,5.95,'arch')
    s.win(Lf,0.75,1.0,4.05,5.95,'arch'); s.win(Rt,0.75,1.0,4.05,5.95,'arch')
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.45,EAVE,mat='trim',off=0.09)  # cornice/eave band
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat='trim',off=0.07)  # foundation/watertable
    s.band(-W2,W2,-D2,D2,3.5,3.75,mat='trim',off=0.05)  # stringcourse
    s.prism([(-5.8,D2),(5.8,D2),(5.8,D2+1.9),(-5.8,D2+1.9)],2.95,3.18,mat='roof',cap='roof')  # porch roof
    s.prism([(-5.8,D2),(5.8,D2),(5.8,D2+1.9),(-5.8,D2+1.9)],0.25,0.45,mat='trim',cap='trim')  # porch deck
    s.column(-5.55,D2+1.65,0.45,2.95,0.12)
    s.column(0,D2+1.65,0.45,2.95,0.12)
    s.column(5.55,D2+1.65,0.45,2.95,0.12)
    s.chimney(5.9,0,EAVE-0.4,TOTAL+0.55,0.75)
    s.steps(F,0.5,w=2.3,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.8m/total 11.0m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
