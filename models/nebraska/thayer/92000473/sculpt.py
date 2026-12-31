#!/usr/bin/env python3
"""US Post Office--Hebron (92000473), 145 N. 15th St., Hebron, Nebraska.
Evidence: NPS nomination Section 7 + Photos PDF read/viewed in cache-ne1-1. 1930s one-story red-brick Moderne post office, five-bay symmetrical front, approx 63x48 ft, raised central entrance, tall windows flanking, stone beltcourse + sills, flat tar-and-gravel roof, parapet. Photo 1 viewed: west front 5 bays, north side 4 tall windows.
MATCH: Chosen 4c6f28cc score39.4 dist0.6m area263.0 bbox14.3x19.1m vs nomination 48x63ft (14.6x19.2m) exact; margin 11.7 over 41m2 neighbour. Front west (long N-S facade). Anchor = footprint ring vertex-mean, never NRHP point [-97.58911818699994, 40.16757051400003].
Frame: u east width 14.3m, v north depth 19.1m (angle 0deg).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="92000473"; NAME='US Post Office--Hebron'; GERS="4c6f28cc-daa4-4f04-b0e8-ed1d5443ddff"
ANG=0; EAVE=4.6; TOTAL=5.0; W=14.3; D=19.1
WALL=[0.52, 0.28, 0.22, 1]; ROOF=[0.35, 0.34, 0.34, 1]; ACCENT=[0.2, 0.24, 0.28, 1]; TEXTURE="brick"
ANCHOR=(-97.58912427,40.16747983)
FOOTPRINTS=[
 {'gersId': '4c6f28cc-daa4-4f04-b0e8-ed1d5443ddff', 'version': 4, 'outline': [[-97.5892081, 40.167396], [-97.5890446, 40.1673936], [-97.5890404, 40.1675637], [-97.589204, 40.167566], [-97.5892081, 40.167396]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000007302e495b56558c098bd6c3b6d154440aa381fe8b26558c0a4c74a276d154440758181d6b26558c096bf31ba7215444008abb184b56558c0f5f57ccd721544407302e495b56558c098bd6c3b6d154440",-97.58912427,40.16747983)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
def build():
    s=UVSculptor(PTS,T,_th)

    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.box(-W2+0.2,W2-0.2,-D2+0.2,D2-0.2,EAVE-0.15,TOTAL-0.25,mat='roof')
    s.band(-W2,W2,-D2,D2,EAVE,TOTAL,mat='wall',off=0.10)  # parapet

    Wf=((-W2,-D2),(-W2,D2)); E=((W2,D2),(W2,-D2))
    N=((-W2,D2),(W2,D2)); S=((W2,-D2),(-W2,-D2))
    for t in (0.12,0.31,0.69,0.88):
        s.win(Wf,t,1.7,1.15,3.55)
    s.win(Wf,0.5,1.7,0.55,3.55,'door')
    for t in (0.18,0.4,0.62,0.84):
        s.win(N,t,1.35,1.15,3.55); s.win(S,t,1.35,1.15,3.55)
    for t in (0.2,0.5,0.8):
        s.win(E,t,1.2,1.3,3.2)
    s.win(E,0.92,1.05,0.2,2.6,'door')

    s.band(-W2,W2,-D2,D2,3.62,3.82,mat='trim',off=0.09)  # stone beltcourse
    s.band(-W2,W2,-D2,D2,4.82,5.0,mat='trim',off=0.13)  # parapet coping
    s.band(-W2,W2,-D2,D2,0,0.55,mat='accent',off=0.07)  # raised base
    s.steps(Wf,0.5,w=2.6,top=0.55,n=3)
    s.box(-W2-0.55,-W2, -1.5,1.5,0,0.55,mat='trim')  # entry platform
    s.chimney(4.5,-6.0,4.7,5.7,0.7)
    for v in (-7.6,-3.8,3.8,7.6):
        s.box(-W2-0.16,-W2+0.05,v-0.16,v+0.16,0.55,4.6,mat='wall')  # front piers
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.6m/total 5.0m from nomination form, story count and photo proportion; no Overture height used as truth.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
