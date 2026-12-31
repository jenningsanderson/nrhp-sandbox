#!/usr/bin/env python3
"""Neihardt, John G., Study (70000369), NW corner of Washington and Grove Sts., Bancroft, Nebraska.
Evidence: NPS nomination Section 7 + Photos PDF read/viewed in cache-ne1-1. Early-1890s one-story one-room frame study, gable roof, veranda extending from east facade, restored 1967, circular prayer garden south. Photo 1 viewed: white clapboard, shingled gable, east veranda on posts, brick chimney at gable end.
MATCH: Rejected nearest 8264e9ba 338.2m2 30x11.5m north (far too large for one-room study). Chosen 86681704 score7.1 dist32.9m area39.0 6.0x6.4m NW of point, size/form convergence for one room+veranda, identity_held. Anchor = footprint ring vertex-mean, never NRHP point [-96.57754210999997, 42.01137543800007].
Frame: u east width 6.0m, v north depth 6.4m (angle 0deg).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="70000369"; NAME='Neihardt, John G., Study'; GERS="86681704-4830-4a64-87d6-a5072e6112f9"
ANG=0; EAVE=2.9; TOTAL=4.55; W=6.0; D=6.4
WALL=[0.88, 0.86, 0.8, 1]; ROOF=[0.38, 0.36, 0.34, 1]; ACCENT=[0.3, 0.32, 0.34, 1]; TEXTURE="clapboard"
ANCHOR=(-96.57792850,42.01154500)
FOOTPRINTS=[
 {'gersId': '86681704-4830-4a64-87d6-a5072e6112f9', 'version': 4, 'outline': [[-96.577892, 42.011574], [-96.577965, 42.011574], [-96.577965, 42.011516], [-96.577892, 42.011516], [-96.577892, 42.011574]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000af27ba2efc2458c0f1bdbf417b014540e44ee960fd2458c0f1bdbf417b014540e44ee960fd2458c0bcb0355b79014540af27ba2efc2458c0bcb0355b79014540af27ba2efc2458c0f1bdbf417b014540",-96.57792850,42.01154500)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
def build():
    s=UVSculptor(PTS,T,_th)

    s.walls(-W2,1.4,-D2,D2,0,EAVE)  # one room; veranda strip east within footprint
    s.roof_gable(-W2,1.4,-D2,D2,EAVE,TOTAL,axis='v',over=0.35)
    s.box(1.4,W2,-D2,D2,0,0.22,mat='trim')  # veranda deck
    s.roof_shed_u(1.4,W2+0.15,-D2,D2,2.95,2.62,over=0.12)

    E=((1.4,D2),(1.4,-D2)); Wf=((-W2,-D2),(-W2,D2))
    N=((-W2,D2),(1.4,D2)); S=((1.4,-D2),(-W2,-D2))
    s.win(E,0.5,1.0,0.22,2.35,'door')
    s.win(E,0.22,0.85,0.95,2.25); s.win(E,0.78,0.85,0.95,2.25)
    s.win(S,0.5,0.85,0.95,2.25); s.win(N,0.5,0.85,0.95,2.25)
    s.win(Wf,0.35,0.85,0.95,2.25); s.win(Wf,0.68,0.85,0.95,2.25)

    for v in (-D2+0.25,-1.1,1.1,D2-0.25):
        s.column(W2-0.18,v,0.22,2.62,0.07)
    s.rail(((W2-0.18,-D2+0.25),(W2-0.18,D2-0.25)),0.22,1.0,n=11)
    s.box(-1.01,-0.59,-D2-0.06,-D2+0.36,3.2,4.9,mat='wall')  # slim brick chimney, south gable end (stage-5)
    s.box(-1.06,-0.54,-D2-0.11,-D2+0.41,4.9,5.0,mat='trim')
    s.band(-W2,1.4,-D2,D2,0,0.35,mat='accent',off=0.05)
    s.steps(((W2,1.2),(W2,-1.2)),0.5,w=1.6,top=0.22,n=1)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 2.9m/total 4.55m from nomination form, story count and photo proportion; no Overture height used as truth.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
