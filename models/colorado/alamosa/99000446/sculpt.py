#!/usr/bin/env python3
"""American National Bank Building (99000446), 500 State Ave., Alamosa.
Evidence (text+photos): 1909 Italian Renaissance arcaded-block bank 25x75ft full two stories flat rubber roof stepped parapet metal cornice, pressed white brick west/north red south/east, arched recessed windows/doors transoms sandstone sills. Photo 1 viewed: white arched bank front.
MATCH: point-in score90; chosen GERS 97e6b56c-f259-4589-9841-d57a7f323d34 v1 score90.0 dist0.0m area198.8m2. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 26.6m at 179.3deg, v depth 7.5m, front facade at +v (street side inference where not documented).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='99000446'; NAME='American National Bank Building'; GERS='97e6b56c-f259-4589-9841-d57a7f323d34'
ANG=89.3; EAVE=7.8; TOTAL=8.6; W=7.5; D=26.6
WALL=[0.88, 0.82, 0.72, 1]; ROOF=[0.45, 0.22, 0.18, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='white/red brick'
ANCHOR=(-105.8651603, 37.468035959999995)
FOOTPRINTS=[{"gersId":'97e6b56c-f259-4589-9841-d57a7f323d34',"version":1,"outline":[[-105.8650594, 37.468008], [-105.8650358, 37.4680078], [-105.8650348, 37.4680752], [-105.8653352, 37.4680781], [-105.8653363, 37.4680107], [-105.8650594, 37.468008]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000060000003c061a225d775ac01822a7afe7bb4240a1b71dbf5c775ac0efa2f9ade7bb4240b9f9ebba5c775ac0ca085ee3e9bb4240f804e4a661775ac0a6bcb1fbe9bb4240aa2281ab61775ac0cb564dc6e7bb42403c061a225d775ac01822a7afe7bb4240',-105.8651603,37.468035959999995)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.prism([(-W2,-D2),(W2,-D2),(W2,D2),(-W2,D2)],EAVE,TOTAL,mat="roof",cap="roof")
    # Stage 2: openings/features
    s.win(F,0.12,1.25,0.9,3.45,"arch")
    s.win(F,0.5,1.7,0.12,2.90,"door")
    s.win(F,0.88,1.25,0.9,3.45,"arch")
    s.win(Bk,0.12,1.05,0.9,3.45,"arch")
    s.win(Bk,0.88,1.05,0.9,3.45,"arch")
    s.win(Lf,0.18,1.0,0.9,3.45,"arch"); s.win(Rt,0.18,1.0,0.9,3.45,"arch")
    s.win(Lf,0.82,1.0,0.9,3.45,"arch"); s.win(Rt,0.82,1.0,0.9,3.45,"arch")
    s.win(F,0.12,1.25,4.9,7.35,"arch")
    s.win(F,0.5,1.25,4.9,7.35,"arch")
    s.win(F,0.88,1.25,4.9,7.35,"arch")
    s.win(Bk,0.12,1.05,4.9,7.35,"arch")
    s.win(Bk,0.88,1.05,4.9,7.35,"arch")
    s.win(Lf,0.18,1.0,4.9,7.35,"arch"); s.win(Rt,0.18,1.0,4.9,7.35,"arch")
    s.win(Lf,0.82,1.0,4.9,7.35,"arch"); s.win(Rt,0.82,1.0,4.9,7.35,"arch")
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.55,EAVE,mat="trim",off=0.1)
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat="trim",off=0.07)  # foundation/watertable
    s.band(-W2,W2,-D2,D2,3.72,3.95,mat="trim",off=0.06)
    s.steps(F,0.5,w=2.4,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.8m/total 8.6m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
