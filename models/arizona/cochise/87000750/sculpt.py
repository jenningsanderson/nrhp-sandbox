#!/usr/bin/env python3
"""Saxon, Harry, House (87000750), 308 S. Haskell, Willcox.
Evidence: ca.1920 Bungalow adobe/stucco, 1.5 story, 40x50 ft, medium gable 1 exterior chimney, projecting eaves wood-shingle gable pediment, moulded trim lugsills, central panel door, open platform veranda turned posts (inventory form + photo; Text not digitized).
MATCH: REJECTED nearest 394.5m2 merged at 9.7m; chose 178.6m2 at 14.6m matching 40x50ft. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 17.4m at 152.3deg, v depth 11.9m, front facade at +v (offset u 0.0m).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="87000750"; NAME="Saxon, Harry, House"; GERS="b1b4e400-5832-48c0-b883-7675e9c82e95"
ANG=152.3; EAVE=3.6; TOTAL=6.0; W=17.4; D=11.9; OX=0.0
WALL=[0.87, 0.8, 0.68, 1]; ROOF=[0.38, 0.34, 0.3, 1]; ACCENT=[0.25, 0.22, 0.2, 1]; TEXTURE="stucco"
ANCHOR=(-109.83426717,32.25045427)
FOOTPRINTS=[
 {'gersId': 'b1b4e400-5832-48c0-b883-7675e9c82e95', 'version': 1, 'outline': [[-109.8342543, 32.2504983], [-109.8343187, 32.2505271], [-109.8343783, 32.250432], [-109.834215, 32.2503589], [-109.8341689, 32.2504325], [-109.8342678, 32.2504768], [-109.8342543, 32.2504983]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000700000008c3256c64755bc00f1a0b54102040403dbc427a65755bc080a1a245112040407ebf3d7466755bc09aefe0270e2040404ab54fc763755bc09be1abc20b204040c735f40563755bc082ad122c0e204040c746c5a464755bc01034b09f0f20404008c3256c64755bc00f1a0b5410204040",-109.83426717,32.25045427)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
# modelled-wall segments (front +v); OX shifts block within merged footprint where noted
F=((-W2+OX,D2),(W2+OX,D2)); Bk=((W2+OX,-D2),(-W2+OX,-D2)); Lf=((-W2+OX,-D2),(-W2+OX,D2)); Rt=((W2+OX,D2),(W2+OX,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing (walls are the modelled rectangle; openings below sit on these walls)
    s.walls(-W2+OX,W2+OX,-D2,D2,0,EAVE)
    s.roof_gable(-W2+OX,W2+OX,-D2,D2,EAVE,TOTAL,axis='u',over=0.38)
    s.win(F,0.18,1.0,1.05,2.75)
    s.win(F,0.36,1.0,1.05,2.75)
    s.win(F,0.64,1.0,1.05,2.75)
    s.win(F,0.82,1.0,1.05,2.75)
    s.win(F,0.5,1.15,0.22,2.45,'door')
    s.win(Lf,0.25,0.95,1.05,2.75); s.win(Rt,0.25,0.95,1.05,2.75)
    s.win(Lf,0.5,0.95,1.05,2.75); s.win(Rt,0.5,0.95,1.05,2.75)
    s.win(Lf,0.75,0.95,1.05,2.75); s.win(Rt,0.75,0.95,1.05,2.75)
    s.win(Bk,0.32,0.95,1.05,2.75); s.win(Bk,0.68,0.95,1.05,2.75)
    s.win(Bk,0.5,1.05,0.22,2.35,'door')
    s.box(-W2+1.2,W2-1.2,D2,D2+2.1,0,0.45,mat='trim')
    for u in (-W2+1.6,-3.2,3.2,W2-1.6): s.column(u,D2+1.9,0.45,3.15,0.09)
    s.roof_gable(-W2+1,W2-1,D2-0.3,D2+2.3,3.4,4.3,axis='u',over=0.25)
    s.chimney(W2-0.7,-1,2.8,6.6,0.8)
    s.win(F,0.5,1.0,4.35,5.35)  # gable pediment window
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 6.0m from nomination form + photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
