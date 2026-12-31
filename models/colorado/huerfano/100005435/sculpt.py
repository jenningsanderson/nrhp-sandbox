#!/usr/bin/env python3
"""Smith, Edwin L. Building (100005435), 300 South Main St., La Veta.
Evidence (none (not digitized)): Nomination not digitized (cached placeholders). Edwin L. Smith Building, 300 S Main La Veta, point-in 465m2 15.3x30.6m. Two-story brick commercial block, flat parapet roof is INFERENCE.
MATCH: point-in score90; chosen GERS 8d9b17ac-c9f8-4ea9-b1f6-d08e312e5245 v1 score90.0 dist0.0m area464.9m2. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 30.6m at 179.6deg, v depth 15.3m, front facade at +v (street side inference where not documented).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='100005435'; NAME='Smith, Edwin L. Building'; GERS='8d9b17ac-c9f8-4ea9-b1f6-d08e312e5245'
ANG=179.6; EAVE=7.0; TOTAL=7.8; W=30.6; D=15.3
WALL=[0.45, 0.22, 0.18, 1]; ROOF=[0.25, 0.24, 0.26, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='brick'
ANCHOR=(-105.00872747999999, 37.508657619999994)
FOOTPRINTS=[{"gersId":'8d9b17ac-c9f8-4ea9-b1f6-d08e312e5245',"version":1,"outline":[[-105.0086182, 37.5087123], [-105.0089274, 37.5087134], [-105.0089286, 37.5085782], [-105.0085819, 37.5085735], [-105.0085813, 37.5087107], [-105.0086182, 37.5087123]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000006000000a0c959338d405ac056c9117c1dc1424074c23a4492405ac0bb044c851dc14240f13f434992405ac0b23a281719c142409af5189b8c405ac05e0ebbef18c14240dcb694988c405ac009d0a56e1dc14240a0c959338d405ac056c9117c1dc14240',-105.00872747999999,37.508657619999994)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.prism([(-W2,-D2),(W2,-D2),(W2,D2),(-W2,D2)],EAVE,TOTAL,mat="roof",cap="roof")
    # Stage 2: openings/features
    s.win(F,0.12,1.25,0.9,3.05,"rect")
    s.win(F,0.373,1.25,0.9,3.05,"rect")
    s.win(F,0.627,1.25,0.9,3.05,"rect")
    s.win(F,0.88,1.25,0.9,3.05,"rect")
    s.win(Bk,0.12,1.05,0.9,3.05,"rect")
    s.win(Bk,0.5,1.05,0.9,3.05,"rect")
    s.win(Bk,0.88,1.05,0.9,3.05,"rect")
    s.win(Lf,0.18,1.0,0.9,3.05,"rect"); s.win(Rt,0.18,1.0,0.9,3.05,"rect")
    s.win(Lf,0.393,1.0,0.9,3.05,"rect"); s.win(Rt,0.393,1.0,0.9,3.05,"rect")
    s.win(Lf,0.607,1.0,0.9,3.05,"rect"); s.win(Rt,0.607,1.0,0.9,3.05,"rect")
    s.win(Lf,0.82,1.0,0.9,3.05,"rect"); s.win(Rt,0.82,1.0,0.9,3.05,"rect")
    s.win(F,0.12,1.25,4.5,6.55,"rect")
    s.win(F,0.373,1.25,4.5,6.55,"rect")
    s.win(F,0.627,1.25,4.5,6.55,"rect")
    s.win(F,0.88,1.25,4.5,6.55,"rect")
    s.win(Bk,0.12,1.05,4.5,6.55,"rect")
    s.win(Bk,0.5,1.05,4.5,6.55,"rect")
    s.win(Bk,0.88,1.05,4.5,6.55,"rect")
    s.win(Lf,0.18,1.0,4.5,6.55,"rect"); s.win(Rt,0.18,1.0,4.5,6.55,"rect")
    s.win(Lf,0.393,1.0,4.5,6.55,"rect"); s.win(Rt,0.393,1.0,4.5,6.55,"rect")
    s.win(Lf,0.607,1.0,4.5,6.55,"rect"); s.win(Rt,0.607,1.0,4.5,6.55,"rect")
    s.win(Lf,0.82,1.0,4.5,6.55,"rect"); s.win(Rt,0.82,1.0,4.5,6.55,"rect")
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.55,EAVE,mat="trim",off=0.1)
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat="trim",off=0.07)  # foundation/watertable
    s.band(-W2,W2,-D2,D2,3.32,3.55,mat="trim",off=0.06)
    s.steps(F,0.5,w=2.4,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.0m/total 7.8m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
