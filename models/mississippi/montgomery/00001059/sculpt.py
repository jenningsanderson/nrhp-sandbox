#!/usr/bin/env python3
"""Stafford's Wells Hotel (00001059), MS 1, Winona.
Evidence: 1890 Late Victorian Stick/Eastlake 2-story frame hotel, vertical flush-board siding, brick pier foundation, front-gable roof, plan 55x65 ft incl. porch; 2-story porch wraps west front+north+south with hipped porch roof, posts/columns, hourglass balusters; front gable trio of windows, faux half-timbering, herringbone board, quarter sunbursts; 5 tall 4/4 windows 2nd floor N/S/W, center west door to porch; 1-story lean-to east; interior corbelled chimney. Text+Photos PDF read/viewed.
MATCH: Top candidate 3bba3a67 score 38.4, 1.6 m from NRHP point; ML rectangle 24.4x20.7 m is oversize vs 16.8x19.8 m plan incl. porch, model rooted inside it.
Frame: u width 17m at 90deg, v depth 20m, principal facade at +v. Anchor = footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="00001059"; NAME="Stafford's Wells Hotel"; GERS="3bba3a67-30d8-4eca-9e9a-071b9417e958"
ANG=90; EAVE=6.6; TOTAL=9.8; W=16.8; D=19.8
WALL=[0.92, 0.88, 0.78, 1]; ROOF=[0.45, 0.42, 0.4, 1]; ACCENT=[0.25, 0.3, 0.28, 1]; TEXTURE="flush-board"
ANCHOR=(-89.7286705,33.4411795)
FOOTPRINTS=[
 {'gersId': '3bba3a67-30d8-4eca-9e9a-071b9417e958', 'version': 4, 'outline': [[-89.728539, 33.441264], [-89.728793, 33.441273], [-89.728802, 33.441095], [-89.728548, 33.441086], [-89.728539, 33.441264]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000013b70a62a06e56c07973b8567bb840407023658ba46e56c0cdcd37a27bb840409ad024b1a46e56c0edb60bcd75b840403d64ca87a06e56c09a5c8c8175b8404013b70a62a06e56c07973b8567bb84040",-89.7286705,33.4411795)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Massing (stage-5 fix round folded in)
    # Nomination plan 55x65 ft incl. porch = 16.8x19.8 m; model inside ML rect.
    s.walls(-6.2,6.2,-6.0,7.6,0.7,EAVE)
    s.roof_gable(-6.2,6.2,-6.0,7.6,EAVE,TOTAL,axis='v',over=0.35)
    s.box(-6.4,6.4,-6.2,7.8,0,0.7,mat='accent')  # pier foundation band
    s.walls(-5.6,5.6,-9.9,-6.0,0.7,3.4)  # walled east lean-to volume
    s.roof_shed_v(-5.6,5.6,-9.9,-6.0,2.9,3.8)
    s.win(((-5.6,-9.9),(5.6,-9.9)),0.5,1.2,0.8,3.0,'door')
    # Openings/features
    FW=((-6.2,7.6),(6.2,7.6))
    for t in (0.12,0.31,0.69,0.88):
        s.win(FW,t,0.95,1.2,3.4); s.win(FW,t,0.95,4.3,6.3)
    s.win(FW,0.5,1.3,0.8,3.2,'door'); s.win(FW,0.5,1.1,4.0,6.3,'door')
    for seg in (((-6.2,-6.0),(-6.2,7.6)),((6.2,7.6),(6.2,-6.0))):
        for t in (0.14,0.32,0.5,0.68,0.86):
            s.win(seg,t,0.95,4.3,6.3)
        for t in (0.2,0.55,0.85): s.win(seg,t,0.95,1.2,3.4)
        s.win(seg,0.38,1.5,0.8,3.1,'door')
    for t in (0.36,0.5,0.64): s.win(FW,t,0.85,7.0,8.9)  # front-gable trio
    for t in (0.14,0.86): s.win(FW,t,1.15,7.3,8.45,'disc')  # quarter sunbursts
    # Features/materials (stage-5)
    for lvl,deck,top in ((0,0.75,3.55),(1,3.85,6.55)):
        s.box(-8.4,8.4,7.6,9.9,deck-0.15,deck,mat='trim')
        s.box(-8.4,-6.2,-6.0,9.9,deck-0.15,deck,mat='trim')
        s.box(6.2,8.4,-6.0,9.9,deck-0.15,deck,mat='trim')
        for u in (-8.1,-4,0,4,8.1): s.column(u,9.6,deck,top,0.11)
        for v in (-5.5,-1,3,7.6):
            s.column(-8.1,v,deck,top,0.10); s.column(8.1,v,deck,top,0.10)
        s.rail(((-8.1,9.6),(8.1,9.6)),deck,deck+0.95,n=33)  # hourglass balusters
        s.rail(((-8.1,-5.7),(-8.1,9.6)),deck,deck+0.95,n=29)
        s.rail(((8.1,-5.7),(8.1,9.6)),deck,deck+0.95,n=29)
        s.roof_shed_v(-8.5,8.5,7.4,10.1,top+0.55,top)
    s.band(-6.2,6.2,-6.0,7.6,6.35,6.6,mat='trim')
    for u in (-4.6,-2.3,0,2.3,4.6):  # faux half-timbering on front gable
        s.box(u-0.09,u+0.09,7.58,7.72,6.6,8.95,mat='accent')
    s.box(-4.8,4.8,7.58,7.72,6.85,7.02,mat='accent')
    s.box(-2.4,2.4,7.58,7.72,8.95,9.12,mat='accent')  # herringbone band
    s.chimney(2.5,0,8.6,10.6,0.8)
    s.steps(((-8.4,9.9),(8.4,9.9)),0.5,w=2.2,top=0.75,n=4)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.6m/total 9.8m from nomination description + photo proportion; Overture ML height not used.",photo_credit="NRHP nomination (see README evidence label)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
