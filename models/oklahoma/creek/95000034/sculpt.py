#!/usr/bin/env python3
"""Texaco Service Station (95000034), 201 W. Fourth Ave., Bristow.
Evidence: c.1923 Texaco Service Station, one-story Moderne stucco L-plan, flat roof, three raised red stripes belt course at parapet base, two-tone gray, streamlined rounded canopy on round steel columns over pumps/open bay, raised concrete pump island, east office bay wood 3-pane door + transom flanked fixed steel windows, two west garage bays.
MATCH: GERS ade1d7d9-9bdc-47f1-acad-534f623d9135 v2 score 35.8 dist 4.2m area 143.2m2 sources ['OpenStreetMap', 'Microsoft ML Buildings']; score35.8 dist4.2. Anchor=footprint ring vertex-mean, never NRHP point [-96.39355761199994, 35.83097785800004].
Frame: ANG 0 (u=east width 17.9m, v=north depth 9.4m), front S. Bbox centre offset (-0.20,0.47)m from anchor absorbed in W/D.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="95000034"; NAME="Texaco Service Station"; GERS="ade1d7d9-9bdc-47f1-acad-534f623d9135"
ANG=0.0; EAVE=4.3; TOTAL=4.9; W=17.9; D=9.4; CX=-0.202; CY=0.467
WALL=[0.78, 0.76, 0.72, 1]; ROOF=[0.42, 0.4, 0.38, 1]; ACCENT=[0.65, 0.22, 0.18, 1]; TEXTURE="stucco"
ANCHOR=(-96.39352951,35.83105167)
FOOTPRINTS=[{'gersId': 'ade1d7d9-9bdc-47f1-acad-534f623d9135', 'version': 2, 'outline': [[-96.393631, 35.8310178], [-96.393434, 35.8310136], [-96.3934325, 35.8310592], [-96.3934754, 35.8310602], [-96.3934743, 35.8310949], [-96.3936284, 35.8310982], [-96.393631, 35.8310178]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000700000046ec1340311958c06ab290ca5eea41409bc8cc052e1958c0ff4355a75eea4140bf2b82ff2d1958c01c85da2560ea4140f4b171b32e1958c0ed003e2e60ea41404194d4ae2e1958c0aaaf535161ea4140b7312c35311958c0da61026d61ea414046ec1340311958c06ab290ca5eea4140",-96.39352951,35.83105167)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
# shift frame so bbox centred on footprint bbox centre
_T=T
def T(u,v):
    x,y=_T(u,v); return [x+CX,y+CY]
F=((W2,-D2),(-W2,-D2)); Bk=((-W2,D2),(W2,D2))
Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.box(-W2,W2,-D2,D2,EAVE-0.25,EAVE+0.15,mat='roof')
    # Stage 2: openings/bay rhythm (3 bays x 1 floors front, documented rhythm; unseen elevations follow it)
    for fl in range(1):
            for i in range(3): s.win(F,(i+0.5)/3,1.15,0.55+fl*4.30,3.75+fl*4.30)
    for fl in range(1):
            for i in range(3): s.win(Bk,(i+0.5)/3,1.05,0.6+fl*4.30,3.70+fl*4.30)
    s.win(F,0.5,1.5,0.2,2.75,'door')
    # Stage 3: materials/refinement + identity features
    s.box(-W2+0.5,1.5,-D2-4.6,-D2+0.3,3.55,3.95,mat='trim')  # streamlined canopy
    for u in (-W2+1.2,-3,0.8): s.column(u,-D2-4.2,0.35,3.55,0.13,mat='accent')
    s.box(-W2+0.8,1.2,-D2-4.9,-D2-3.7,0,0.35,mat='trim')  # pump island
    for t in (0.18,0.38): s.win(F,t,2.9,0.15,3.2,'door')
    s.win(F,0.78,1.25,0.2,2.9,'door'); s.win(F,0.64,1.7,1.0,2.9); s.win(F,0.92,1.7,1.0,2.9)
    for h in (3.85,4.05,4.25): s.band(-W2,W2,-D2,D2,h,h+0.12,mat='accent',off=0.07)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.3m/total 4.9m from nomination form/story count + photo proportion; Overture height 2.553767442703247 noted not adopted where it conflicts.",photo_credit="NRHP nomination Photos PDF (or substitute source where flagged)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
