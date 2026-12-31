#!/usr/bin/env python3
"""Gung'l, John, House (87000749), 210 S. El Paso Ave., Willcox.
Evidence: 1920 Craftsman Bungalow, fired brick (El Paso), high gable roof, corbelled chimney, shed dormer two lights, exposed rafters, 9/1 DH brick surround plain lintel, central panel door 1 light, recessed veranda no rail on pedestals (inventory form + photo; Text not digitized).
MATCH: score 39.5, 267.8m2 at 0.5m; footprint larger than house (veranda/additions), modelled main block within it. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 18m at 153.5deg, v depth 12m, front facade at +v (offset u 0.0m).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="87000749"; NAME="Gung'l, John, House"; GERS="62dd7c48-b91d-41e9-87f0-422f5212ace7"
ANG=153.47; EAVE=3.7; TOTAL=6.8; W=18; D=12; OX=0.0
WALL=[0.55, 0.32, 0.24, 1]; ROOF=[0.38, 0.34, 0.3, 1]; ACCENT=[0.92, 0.9, 0.84, 1]; TEXTURE="brick"
ANCHOR=(-109.83685652,32.25290645)
FOOTPRINTS=[
 {'gersId': '62dd7c48-b91d-41e9-87f0-422f5212ace7', 'version': 1, 'outline': [[-109.8366953, 32.2529015], [-109.8369096, 32.2529926], [-109.8369373, 32.2529459], [-109.8369019, 32.2529309], [-109.8369369, 32.2528719], [-109.8367581, 32.2527959], [-109.8366953, 32.2529015]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000e28d716a8c755bc0ffcd8b135f204040576d48ed8f755bc0a490bf0f622040405d13776190755bc02214008860204040759dfccc8f755bc0edd22b0a602040403394c95f90755bc0e8493e1b5e204040708ad8718d755bc00d88b59d5b204040e28d716a8c755bc0ffcd8b135f204040",-109.83685652,32.25290645)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
# modelled-wall segments (front +v); OX shifts block within merged footprint where noted
F=((-W2+OX,D2),(W2+OX,D2)); Bk=((W2+OX,-D2),(-W2+OX,-D2)); Lf=((-W2+OX,-D2),(-W2+OX,D2)); Rt=((W2+OX,D2),(W2+OX,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing (walls are the modelled rectangle; openings below sit on these walls)
    s.walls(-W2+OX,W2+OX,-D2,D2,0,EAVE)
    s.roof_gable(-W2+OX,W2+OX,-D2,D2,EAVE,TOTAL,axis='u',over=0.38)
    s.win(F,0.16,1.0,1.05,2.75)
    s.win(F,0.34,1.0,1.05,2.75)
    s.win(F,0.66,1.0,1.05,2.75)
    s.win(F,0.84,1.0,1.05,2.75)
    s.win(F,0.5,1.15,0.22,2.45,'door')
    s.win(Lf,0.25,0.95,1.05,2.75); s.win(Rt,0.25,0.95,1.05,2.75)
    s.win(Lf,0.5,0.95,1.05,2.75); s.win(Rt,0.5,0.95,1.05,2.75)
    s.win(Lf,0.75,0.95,1.05,2.75); s.win(Rt,0.75,0.95,1.05,2.75)
    s.win(Bk,0.32,0.95,1.05,2.75); s.win(Bk,0.68,0.95,1.05,2.75)
    s.win(Bk,0.5,1.05,0.22,2.35,'door')
    s.box(-W2+1,W2-1,D2,D2+2.0,0,0.45,mat='trim')
    for u in (-W2+1.4,-3,3,W2-1.4):
        s.box(u-0.32,u+0.32,D2+1.35,D2+1.95,0.45,1.25,mat='wall'); s.column(u,D2+1.65,1.25,3.25,0.1)
    s.roof_shed_v(-W2+0.8,W2-0.8,D2-0.2,D2+2.2,3.75,3.35)
    s.box(-2.6,2.6,D2-2.6,D2-0.6,4.6,6.0,mat='wall')  # shed dormer
    s.win(F,0.42,0.9,4.85,5.8); s.win(F,0.58,0.9,4.85,5.8)
    s.chimney(W2-0.6,0,3.0,7.4,0.85)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.7m/total 6.8m from nomination form + photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
