#!/usr/bin/env python3
"""Morgan House (87000746), 2442 E. Maley, Willcox.
Evidence: ca.1888 Queen Anne wood-frame, 30x30 ft, truncated hip roof, 1 chimney right side metal cap, boxed cornice, 2/1 DH windows plain lintel/lugsills, central door 1 light, open porch turned posts with wood brackets, clapboard corner boards (inventory form + photo; address 242 E Maley on form).
MATCH: nearest 118.2m2 at 6.6m, score 33.4 just under 34; assumptive nearest with matching road (E Maley). Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 10.2m at -30.5deg, v depth 10.2m (near-square, documented 30x30ft plus porch/addition in footprint), front facade at +v (offset u 0.0m).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="87000746"; NAME="Morgan House"; GERS="e46ad283-dc27-41f1-b39c-30475691ac5c"
ANG=-30.46; EAVE=3.6; TOTAL=6.2; W=10.2; D=10.2; OX=0.0
WALL=[0.92, 0.9, 0.84, 1]; ROOF=[0.38, 0.34, 0.3, 1]; ACCENT=[0.25, 0.22, 0.2, 1]; TEXTURE="clapboard"
ANCHOR=(-109.83035601,32.25129933)
FOOTPRINTS=[
 {'gersId': 'e46ad283-dc27-41f1-b39c-30475691ac5c', 'version': 1, 'outline': [[-109.8304203, 32.2513077], [-109.8303662, 32.2512806], [-109.8303924, 32.2512432], [-109.8303458, 32.2512198], [-109.8302733, 32.2513234], [-109.83032, 32.2513468], [-109.8303741, 32.2513738], [-109.8304203, 32.2513077]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000008000000cf9b2f9b25755bc0d25dc8d92a2040400b2d46b824755bc0448f73f62920404034362a2625755bc0d3abb7bc28204040bed7b56224755bc0c88d6cf8272040407d8f9f3223755bc019dc7b5d2b204040be4d7ff623755bc025fac6212c20404082bc68d924755bc01f0945042d204040cf9b2f9b25755bc0d25dc8d92a204040",-109.83035601,32.25129933)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
# modelled-wall segments (front +v); OX shifts block within merged footprint where noted
F=((-W2+OX,D2),(W2+OX,D2)); Bk=((W2+OX,-D2),(-W2+OX,-D2)); Lf=((-W2+OX,-D2),(-W2+OX,D2)); Rt=((W2+OX,D2),(W2+OX,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing (walls are the modelled rectangle; openings below sit on these walls)
    s.walls(-W2+OX,W2+OX,-D2,D2,0,EAVE)
    s.roof_hip(-W2+OX,W2+OX,-D2,D2,EAVE,TOTAL-0.35,3.9,over=0.38)  # truncated hip
    s.box(-1.7,1.7,-1.25,1.25,TOTAL-0.42,TOTAL-0.18,mat='roof')  # flat truncation cap
    s.win(F,0.2,1.0,1.05,2.75)
    s.win(F,0.8,1.0,1.05,2.75)
    s.win(F,0.5,1.15,0.22,2.45,'door')
    for t in (0.22,0.5,0.78):
        s.win(Lf,t,0.95,1.05,2.75); s.win(Rt,t,0.95,1.05,2.75)
    s.win(Bk,0.32,0.95,1.05,2.75); s.win(Bk,0.68,0.95,1.05,2.75)
    s.win(Bk,0.5,1.05,0.22,2.35,'door')
    s.box(-W2+0.6,W2-0.6,D2,D2+1.8,0,0.45,mat='trim')
    for u in (-W2+0.9,-2,2,W2-0.9): s.column(u,D2+1.6,0.45,3.15,0.08)
    s.roof_hip(-W2+0.4,W2-0.4,D2-0.3,D2+2.0,3.4,4.0,1.1)
    s.brackets(((-W2+0.9,D2+1.6),(W2-0.9,D2+1.6)),3.15,n=7)
    s.band(-W2,W2,-D2,D2,EAVE-0.32,EAVE+0.05,mat='trim',off=0.14)  # boxed cornice
    for u in (-W2,W2):
        for v in (-D2,D2): s.box(u-0.14,u+0.14,v-0.14,v+0.14,0,EAVE,mat='trim')  # corner boards
    for u in (-W2+0.9,-2,2,W2-0.9): s.box(u-0.14,u+0.14,D2+1.46,D2+1.74,1.7,1.92,mat='trim')  # turned-post collars
    s.chimney(W2-1.2,0,4.6,6.8,0.65)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 6.2m from nomination form + photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
