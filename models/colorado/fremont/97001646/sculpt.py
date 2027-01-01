#!/usr/bin/env python3
"""Sculpt Mount Saint Scholastica Academy, East Building (97001646), 615 Pike Ave., Canon City.
Evidence (text+photos): Benches of handhewn stone and concrete are next to the building. The 62 by 72 foot, East Building is two stories with a raised basement and an attic story, creating four floors of useable space. The building has red brick walls and a locally quarried, rock-faced sandstone foundation. The hipped roof, covered with asphalt shingles, has a plain, boxed cornice with dentilling below. On each slope of the roof is a centrally located, small, hipped roof dormer faced with wooden fishscale shingles. Three brick chimneys with corbelled caps pierce the roof—two on the north slope and one on the west.
MATCH: score 90.0 dist 0.0m area 527m2 margin 69.5; chosen GERS c4a8de22-692e-4951-864e-8db650e937b1 v3. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 27.6m at 1.4deg, v depth 19.1m, front facade at +v (street side inference where not documented).
Form: 2-story hip roof, stone/brick; academy cupola, porch. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='97001646'; NAME='Mount Saint Scholastica Academy, East Building'; GERS='c4a8de22-692e-4951-864e-8db650e937b1'
ANG=1.4; EAVE=6.8; TOTAL=12.5; W=27.6; D=19.1
WALL=[0.62, 0.5, 0.4, 1]; ROOF=[0.32, 0.3, 0.3, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='stone/brick'
ANCHOR=(-105.2421505625,38.447135162500004)
FOOTPRINTS=[{"gersId":'c4a8de22-692e-4951-864e-8db650e937b1',"version":3,"outline":[[-105.2420919, 38.447223], [-105.2423806, 38.4472176], [-105.2423751, 38.4470347], [-105.2420881, 38.44704], [-105.2420906, 38.4471218], [-105.2420435, 38.4471227], [-105.2420447, 38.4471612], [-105.24209, 38.4471603], [-105.2420919, 38.447223]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000090000001948066f7e4f5ac06f826f9a3e394340d58beb29834f5ac00a19236d3e39434058f7d912834f5ac0ae56dc6e383943400d10165f7e4f5ac07e00529b38394340d16a92697e4f5ac0112a82493b394340662d05a47d4f5ac04de60e513b394340e3aa0da97d4f5ac0220505943c394340132c0e677e4f5ac0e748788c3c3943401948066f7e4f5ac06f826f9a3e394340',-105.2421505625,38.447135162500004)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_hip(-W2,W2,-D2,D2,EAVE,TOTAL,8.8,over=0.45)
    s.box(-1.6,1.6,D2-3.2,D2,0,EAVE+2.6,mat='wall')  # tower/steeple/cupola per evidence
    s.pyramid(0,D2-1.6,1.85,1.85,EAVE+2.6,TOTAL,mat='roof')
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
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.45,EAVE,mat='trim',off=0.09)  # cornice/eave band
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat='trim',off=0.07)  # foundation/watertable
    s.band(-W2,W2,-D2,D2,3.5,3.75,mat='trim',off=0.05)  # stringcourse
    s.prism([(-7.6,D2),(7.6,D2),(7.6,D2+1.9),(-7.6,D2+1.9)],2.95,3.18,mat='roof',cap='roof')  # porch roof
    s.prism([(-7.6,D2),(7.6,D2),(7.6,D2+1.9),(-7.6,D2+1.9)],0.25,0.45,mat='trim',cap='trim')  # porch deck
    s.column(-7.35,D2+1.65,0.45,2.95,0.12)
    s.column(0,D2+1.65,0.45,2.95,0.12)
    s.column(7.35,D2+1.65,0.45,2.95,0.12)
    s.chimney(7.7,0,EAVE-0.4,TOTAL+0.55,0.75)
    s.dormer(-6.9,D2*0.55,'N',EAVE+0.25,w=1.15,h=1.35,depth=1.25)
    s.dormer(6.9,D2*0.55,'N',EAVE+0.25,w=1.15,h=1.35,depth=1.25)
    s.steps(F,0.5,w=2.3,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.8m/total 12.5m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
