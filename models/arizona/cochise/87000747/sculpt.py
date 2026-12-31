#!/usr/bin/env python3
"""Wilson, J. C., House (87000747), 258 E. Maley, Willcox.
Evidence: ca.1900 Queen Anne adobe/stucco, 1 story, 30x45 ft, medium cross-gable roof 2 chimneys, boxed cornice, 1/1 DH stucco surround shouldered lintel + bay window, off-center recessed door multiple lights, open recessed porch no rail (inventory form + photo).
MATCH: only candidate near: 141.8m2 at 37.9m (score 2.1), area matches 30x45ft; NRHP point apparently offset; assumptive. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 11.0m at -119.5deg, v depth 13.0m, front facade at +v (offset u 0.0m).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="87000747"; NAME="Wilson, J. C., House"; GERS="fad68ed7-0b23-4199-96df-9f455e005e51"
ANG=-119.47; EAVE=3.8; TOTAL=6.6; W=11.0; D=13.0; OX=0.0
WALL=[0.87, 0.8, 0.68, 1]; ROOF=[0.38, 0.34, 0.3, 1]; ACCENT=[0.25, 0.22, 0.2, 1]; TEXTURE="stucco"
ANCHOR=(-109.82605878,32.25071012)
FOOTPRINTS=[
 {'gersId': 'fad68ed7-0b23-4199-96df-9f455e005e51', 'version': 1, 'outline': [[-109.8260909, 32.2507816], [-109.8261477, 32.250696], [-109.8260266, 32.2506386], [-109.8259699, 32.2507243], [-109.8260909, 32.2507816]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000007cc15dacde745bc02338899c192040409a4a9a9adf745bc0779e78ce162040401228ac9edd745bc0c00ef7ec14204040bffedab0dc745bc00068debb172040407cc15dacde745bc02338899c19204040",-109.82605878,32.25071012)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
# modelled-wall segments (front +v); OX shifts block within merged footprint where noted
F=((-W2+OX,D2),(W2+OX,D2)); Bk=((W2+OX,-D2),(-W2+OX,-D2)); Lf=((-W2+OX,-D2),(-W2+OX,D2)); Rt=((W2+OX,D2),(W2+OX,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing (walls are the modelled rectangle; openings below sit on these walls)
    s.walls(-W2+OX,W2+OX,-D2,D2,0,EAVE)
    s.roof_gable(-W2+OX,W2+OX,-D2,D2,EAVE,TOTAL,axis='v',over=0.38)
    s.win(F,0.18,1.0,1.05,2.75)
    s.win(F,0.38,1.0,1.05,2.75)
    s.win(F,0.82,1.0,1.05,2.75)
    s.win(F,0.62,1.15,0.22,2.45,'door')
    s.win(Lf,0.25,0.95,1.05,2.75); s.win(Rt,0.25,0.95,1.05,2.75)
    s.win(Lf,0.5,0.95,1.05,2.75); s.win(Rt,0.5,0.95,1.05,2.75)
    s.win(Lf,0.75,0.95,1.05,2.75); s.win(Rt,0.75,0.95,1.05,2.75)
    s.win(Bk,0.32,0.95,1.05,2.75); s.win(Bk,0.68,0.95,1.05,2.75)
    s.win(Bk,0.5,1.05,0.22,2.35,'door')
    s.box(W2-0.2,W2+1.15,-1.9,1.9,0,3.35,mat='wall')  # bay window projection
    bay=((W2+1.15,-1.9),(W2+1.15,1.9))
    s.win(bay,0.5,1.7,0.95,2.9)  # bay glass on the bay's own front wall
    s.win(((W2,-1.9),(W2+1.15,-1.9)),0.5,0.7,1.05,2.75)
    s.win(((W2+1.15,1.9),(W2,1.9)),0.5,0.7,1.05,2.75)
    s.pyramid(W2+0.45,0,0.95,2.15,3.35,4.05)  # bay cap roof
    s.band(W2-0.2,W2+1.15,-1.9,1.9,3.05,3.38,mat='trim',off=0.08)
    s.roof_gable(-W2,W2,-D2,D2,EAVE,TOTAL,axis='u',over=0.35)
    s.chimney(-3.5,0,5.2,7.2,0.7); s.chimney(3.5,1,5.2,7.2,0.7)
    s.box(0.6,3.6,D2,D2+1.5,0,0.35,mat='trim')  # recessed porch deck
    s.roof_shed_v(0.4,3.8,D2-0.2,D2+1.7,3.45,3.1)
    for u in (0.85,3.35): s.column(u,D2+1.45,0.35,3.12,0.09)
    for u in (-3.52,-1.32,3.52): s.box(u-0.68,u+0.68,D2,D2+0.14,2.82,3.08,mat='trim')  # shouldered lintels over front windows
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.8m/total 6.6m from nomination form + photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
