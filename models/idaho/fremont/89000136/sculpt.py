#!/usr/bin/env python3
"""US Post Office--St. Anthony Main (89000136), 48 W. First North, St. Anthony, Idaho.
Evidence read/viewed: NPS Section 7 + Photos 1-3 viewed. One-story brick Classical Revival post office on raised basement, north front five flat-arched bays, centred entry with fluted pilasters/entablature, 8/12 sash, limestone sills/lintels/coping, flat tar roof, east side four bays, bronze lanterns.
MATCH: Chosen aa4e4e3d v3 score102.7 point-in named United States Post Office; main block 18.8x18.4m inset, south loading appendage demoted. Rejected Frontier Credit Union neighbour.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0deg from east; explicit dimensions in build functions below.
No procedural generator; hand-sculpted from nomination text/photos."""
import math, sys
from pathlib import Path
REF="89000136"; NAME='US Post Office--St. Anthony Main'; GERS="aa4e4e3d-7797-4063-914c-f4bbee495667"
ANG=0; EAVE=5.4; TOTAL=6.1; W=18.8; D=18.4; CX=0.8; CY=4.6
WALL=[0.58, 0.3, 0.22, 1]; ROOF=[0.35, 0.33, 0.3, 1]; ACCENT=[0.86, 0.83, 0.76, 1]; TEXTURE="brick"
ANCHOR=(-111.68352597777778,43.96712048888889)
FOOTPRINTS=[
 {'gersId': 'aa4e4e3d-7797-4063-914c-f4bbee495667', 'version': 3, 'outline': [[-111.6835357, 43.9672454], [-111.683631, 43.9672461], [-111.6836334, 43.9670785], [-111.6835631, 43.967078], [-111.683564, 43.9670154], [-111.6835043, 43.967015], [-111.6835034, 43.9670812], [-111.6834006, 43.9670804], [-111.6833983, 43.9672444], [-111.6835357, 43.9672454]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000a0000008049850cbfeb5bc06d1a80b2cefb454009e23c9cc0eb5bc07e575fb8cefb454003dd4da6c0eb5bc01615713ac9fb454027d0717fbfeb5bc02e573f36c9fb4540452e3883bfeb5bc03bdd1e29c7fb454039cbd188beeb5bc0e8dec325c7fb45401c6d0b85beeb5bc0c9491751c9fb454046c4ded5bceb5bc0224d614ac9fb4540162939ccbceb5bc09c9e1caacefb45408049850cbfeb5bc06d1a80b2cefb4540",-111.68352597777778,43.96712048888889)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
FS=((-W2+CX,-D2+CY),(W2+CX,-D2+CY)); FN=((W2+CX,D2+CY),(-W2+CX,D2+CY))
FE=((W2+CX,-D2+CY),(W2+CX,D2+CY)); FW=((-W2+CX,D2+CY),(-W2+CX,-D2+CY))

def massing(s):
    s.walls(CX-W2,CX+W2,CY-D2,CY+D2,0,EAVE)
    s.box(CX-W2-0.18,CX+W2+0.18,CY-D2-0.18,CY+D2+0.18,EAVE,TOTAL,mat='wall')
    s.box(CX-W2+0.8,CX+W2-0.8,CY-D2+0.8,CY+D2-0.8,TOTAL-0.25,TOTAL+0.05,mat='roof')
    s.walls(CX-3.8,CX+1.0,CY-D2-7.0,CY-D2,0,3.4)
    s.box(CX-4.0,CX+1.2,CY-D2-7.2,CY-D2+0.2,3.4,3.75,mat='roof')
def openings(s):
    s.win(FN,0.5,2.1,1.05,3.9,'door')
    for t in (0.13,0.3,0.7,0.87): s.win(FN,t,1.7,1.7,4.35)
    for t in (0.16,0.38,0.62,0.84): s.win(FE,t,1.55,1.7,4.35)
    for t in (0.2,0.5,0.8): s.win(FW,t,1.55,1.7,4.35)
    for t in (0.2,0.8): s.win(FN,t,1.3,0.25,0.95)
    s.win(FS,0.72,1.5,1.7,4.2)
def refinement(s):
    for u in (CX-1.55,CX+1.55): s.box(u-0.22,u+0.22,CY+D2,CY+D2+0.28,1.0,4.75,mat='accent')
    s.box(CX-1.95,CX+1.95,CY+D2,CY+D2+0.34,4.55,4.95,mat='accent')
    s.band(CX-W2,CX+W2,CY-D2,CY+D2,4.95,5.3,mat='accent',off=0.1)
    s.steps(FN,0.5,w=3.4,top=1.05,n=5)
    for u in (CX-2.5,CX+2.5): s.box(u-0.16,u+0.16,CY+D2,CY+D2+0.3,3.1,3.75,mat='roof')
    s.chimney(CX-6.5,CY-4.0,5.2,7.0,0.8)
def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refinement(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'One story on raised basement eave 5.4m/parapet 6.1m from photos; Overture height 4.73m close to eave.',photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
