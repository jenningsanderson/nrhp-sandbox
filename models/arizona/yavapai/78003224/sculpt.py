#!/usr/bin/env python3
"""Drake House (78003224), 137 N. Mt. Vernon, Prescott, Arizona.
Evidence read/viewed: NPS nomination inventory Text PDF (physical description) + Photos PDF viewed in cache-az5-1. 1901-02 two-and-one-half-story wood-frame Classical Revival influence, symmetrical massing, roughly rectangular plan, diamond-mullion windows, garlands above bay window, paired/single porch columns, broad L-shaped front porch topped with ornamental-railed deck (no interior access), front elevation from west in Photos PDF (viewed).
MATCH: Chosen a929fbef (score 19.3, dist 20.7m, area 149.8m2, 9.3m front x 16.1m deep, east side of N Mt Vernon = odd 137). Nearest d8c6e51a rejected: it aligns latitudinally with Blumberg House 143 N Mt Vernon (78003217, score 22.1/dist 17.9) north of Drake; a929 is the next house south in address order. identity_held assumptive. Anchor = footprint ring vertex-mean (-112.46284800,34.54244400), never NRHP point [-112.46315057299995, 34.54254300300005].
Frame: u along front facade (W=9.29m), v depth (D=16.14m), front facade at +v, ANG=90deg. Openings placed on modelled walls (porch/main-block walls inset from footprint bbox where noted), porches attached to those walls.
No procedural generator; explicit dimensions/features from evidence above. Unseen elevations follow documented rhythm; inference flagged in README."""
import math, sys
from pathlib import Path
REF="78003224"; NAME="Drake House"; GERS="a929fbef-9f6a-4a8f-b0ab-1d1e9b090745"
ANG=90; EAVE=6.8; TOTAL=9.2; W=9.285; D=16.138
U0=-4.643; U1=4.643; V0=-8.069; V1=8.069
WALL=[0.92, 0.9, 0.84, 1]; ROOF=[0.3, 0.28, 0.27, 1]; ACCENT=[0.16, 0.2, 0.24, 1]; TEXTURE="clapboard"
ANCHOR=(-112.46284800,34.54244400)
FOOTPRINTS=[
 {'gersId': 'a929fbef-9f6a-4a8f-b0ab-1d1e9b090745', 'version': 2, 'outline': [[-112.46276, 34.542402], [-112.46276, 34.542486], [-112.462936, 34.542486], [-112.462936, 34.542402], [-112.46276, 34.542402]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000068791edc9d1d5cc07ba4c16d6d45414068791edc9d1d5cc0d844662e70454140070951bea01d5cc0d844662e70454140070951bea01d5cc07ba4c16d6d45414068791edc9d1d5cc07ba4c16d6d454140",-112.46284800,34.54244400)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 5 fix: legible broad porch/deck rail, projecting 2-storey bay, diamond-mullion cue
    s.walls(U0,U1,V0,V1-2.2,0,EAVE)
    s.roof_hip(U0,U1,V0,V1-2.2,EAVE,TOTAL,2.6,over=0.45)
    s.box(U0-0.1,U1+0.1,V1-2.2,V1+0.1,0,0.38,mat='trim')
    Fm=((U0,V1-2.2),(U1,V1-2.2))
    s.win(Fm,0.5,1.35,0.38,2.75,'door')
    s.win(Fm,0.15,1.25,0.9,2.75); s.win(Fm,0.15,1.25,3.95,6.2)  # u-high front bay is the projecting bay below
    for t in (0.42,0.58):
        s.win(Fm,t,0.95,3.95,6.2)
    # side/back openings on modelled main walls only
    for seg in (((U0,V0),(U0,V1-2.2)),((U1,V1-2.2),(U1,V0))):
        for t in (0.2,0.5,0.8):
            s.win(seg,t,1.0,1.0,2.75); s.win(seg,t,1.0,4.0,6.1)
    BkM=((U1,V0),(U0,V0))
    s.win(BkM,0.3,1.0,4.0,6.1); s.win(BkM,0.7,1.0,4.0,6.1); s.win(BkM,0.5,1.05,0.3,2.55,'door')
    # paired front columns, single wrap columns, deep fascia, ornamental deck rail (taller, denser)
    for u in (U0+0.35,U0+0.9,(U0+U1)/2-0.28,(U0+U1)/2+0.28,U1-0.9,U1-0.35):
        s.column(u,V1-0.28,0.38,3.35,0.14)
    for v in (V1-1.1,V1-2.0):
        s.column(U1-0.28,v,0.38,3.35,0.14)
    s.box(U0-0.18,U1+0.18,V1-2.38,V1+0.18,3.35,3.66,mat='roof')
    s.box(U0-0.18,U1+0.18,V1-0.02,V1+0.2,3.18,3.42,mat='trim')
    s.rail(((U0,V1-0.12),(U1,V1-0.12)),3.66,4.62,n=19)
    s.rail(((U1-0.12,V1-2.2),(U1-0.12,V1-0.12)),3.66,4.62,n=5)
    s.box(U0-0.05,U1+0.05,V1-0.2,V1-0.04,4.08,4.2,mat='trim')
    # projecting bay, both storeys, side lights, garland band between floors
    s.box(U1-2.55,U1-0.45,V1-2.2,V1-1.05,0.38,6.35,mat='wall')
    Bf=((U1-2.55,V1-1.05),(U1-0.45,V1-1.05))
    s.win(Bf,0.5,1.45,0.95,2.8); s.win(Bf,0.5,1.45,4.0,6.15)
    s.win(((U1-0.45,V1-1.05),(U1-0.45,V1-2.2)),0.5,0.7,1.0,2.75)
    s.win(((U1-2.55,V1-2.2),(U1-2.55,V1-1.05)),0.5,0.7,1.0,2.75)
    s.box(U1-2.75,U1-0.25,V1-2.3,V1-0.88,3.28,3.62,mat='trim')  # garland band (band only)
    s.box(U1-2.75,U1-0.25,V1-2.3,V1-0.88,6.35,6.58,mat='trim')
    # diamond-mullion cue: disc light + cross bars on bay front, regular panes elsewhere
    s.win(Bf,0.5,0.72,2.82,3.26,'disc')
    s.band(U0,U1,V0,V1-2.2,6.5,6.8,mat='trim',off=0.09)
    s.dormer((U0+U1)/2,V1-3.4,'N',7.15,w=1.6,h=1.4,depth=1.5)
    s.steps(((U0,V1),(U1,V1)),0.5,w=2.4,top=0.38,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.8m/total 9.2m from nomination stories/form + photo proportion; Overture height not used as eave.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
