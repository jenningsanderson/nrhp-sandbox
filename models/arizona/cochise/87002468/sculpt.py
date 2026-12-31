#!/usr/bin/env python3
"""Monte Vista Lookout Cabin (87002468), Monte Vista Peak, Elfrida.
Evidence: Monte Vista Lookout Cabin (photo viewed; Text not digitized): 1-story horizontal log cabin, steep gable roof extending over front porch on log posts, small windows, lookout tower separate behind (not modelled).
MATCH: REJECTED top-scored 'Monte Vista Peak Lookout' 34.8m2 height 12m = tower structure; chose named 'Monte Vista Cabin' 44.1m2 at 30.4m, score 44.8. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 5.2m at 89.8deg, v depth 8.5m, front facade at +v (offset u 0.0m).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="87002468"; NAME="Monte Vista Lookout Cabin"; GERS="cbf83fec-774a-4327-8bc2-454fdeac9570"
ANG=89.79; EAVE=2.9; TOTAL=5.2; W=5.2; D=8.5; OX=0.0
WALL=[0.42, 0.3, 0.2, 1]; ROOF=[0.38, 0.34, 0.3, 1]; ACCENT=[0.25, 0.22, 0.2, 1]; TEXTURE="log"
ANCHOR=(-109.31503143,31.82499730)
FOOTPRINTS=[
 {'gersId': 'cbf83fec-774a-4327-8bc2-454fdeac9570', 'version': 1, 'outline': [[-109.3149866, 31.8249737], [-109.3149864, 31.8250206], [-109.3150763, 31.8250209], [-109.3150764, 31.824974], [-109.3149866, 31.8249737]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000686b8ebd28545bc0648ff57931d33f40d3abb7bc28545bc0bb86cf8c34d33f40a90fc9352a545bc03804d89134d33f40736f34362a545bc0e10cfe7e31d33f40686b8ebd28545bc0648ff57931d33f40",-109.31503143,31.82499730)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
# modelled-wall segments (front +v); OX shifts block within merged footprint where noted
F=((-W2+OX,D2),(W2+OX,D2)); Bk=((W2+OX,-D2),(-W2+OX,-D2)); Lf=((-W2+OX,-D2),(-W2+OX,D2)); Rt=((W2+OX,D2),(W2+OX,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing (walls are the modelled rectangle; openings below sit on these walls)
    s.walls(-W2+OX,W2+OX,-D2,D2,0,EAVE)
    s.roof_gable(-W2+OX,W2+OX,-D2,D2+2.0,EAVE,TOTAL,axis='v',over=0.35)  # one steep gable extending over the front porch
    s.win(F,0.22,0.72,1.25,2.35)
    s.win(F,0.8,0.72,1.25,2.35)
    s.win(F,0.52,1.0,0.22,2.35,'door')
    for t in (0.28,0.55,0.82):
        s.win(Lf,t,0.72,1.25,2.35); s.win(Rt,t,0.72,1.25,2.35)
    s.win(Bk,0.32,0.72,1.25,2.35); s.win(Bk,0.68,0.72,1.25,2.35)
    s.win(Bk,0.5,1.05,0.22,2.35,'door')
    s.box(-W2,W2,D2,D2+1.9,0,0.3,mat='accent')  # porch deck under the extended gable
    for u in (-W2+0.3,0,W2-0.3): s.column(u,D2+1.72,0.3,EAVE-0.12,0.15,mat='wall')  # log porch posts
    s.box(-W2-0.1,W2+0.1,D2+1.55,D2+1.9,EAVE-0.35,EAVE-0.08,mat='wall')  # log beam carrying the gable extension
    for i in range(6): s.band(-W2,W2,-D2,D2,0.35+i*0.42,0.45+i*0.42,mat='accent',off=0.03)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 2.9m/total 5.2m from nomination form + photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
