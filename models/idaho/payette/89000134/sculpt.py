#!/usr/bin/env python3
"""US Post Office--Payette Main (89000134), 915 Center Ave., Payette, Idaho.
Evidence read/viewed: NPS Section 7 + Photos 1-2 viewed. Single-story red brick Classical Revival post office raised concrete basement, original five-bay flat symmetrical facade + 1964 west addition slightly recessed, centred entry granite steps square buttresses limestone caps, flat-arch sash limestone panels above (locomotive/ship/airplane reliefs not modelled), plain brick parapet cast-concrete coping flat tar roof.
MATCH: Chosen 54779b78 v2 score90 point-in named USPS 793m2 L footprint; front block 28.1x16m inset south, rear/north-west remainder demoted. Rejected Wells Fargo named neighbour.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0deg from east; explicit dimensions in build functions below.
No procedural generator; hand-sculpted from nomination text/photos."""
import math, sys
from pathlib import Path
REF="89000134"; NAME='US Post Office--Payette Main'; GERS="54779b78-4aa4-4ab4-a64d-99686ff31894"
ANG=0; EAVE=5.6; TOTAL=6.4; W=28.1; D=16.0; CX=1.65; CY=-12.0
WALL=[0.56, 0.32, 0.24, 1]; ROOF=[0.34, 0.31, 0.28, 1]; ACCENT=[0.86, 0.82, 0.74, 1]; TEXTURE="brick"
ANCHOR=(-116.93317520000001,44.07519725)
FOOTPRINTS=[
 {'gersId': '54779b78-4aa4-4ab4-a64d-99686ff31894', 'version': 2, 'outline': [[-116.9332167, 44.0753275], [-116.9333264, 44.0753281], [-116.9333299, 44.0750168], [-116.9329816, 44.0750147], [-116.932979, 44.0752475], [-116.9332176, 44.0752489], [-116.9332167, 44.0753275]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000700000030a589d2b93b5dc0a67ede54a4094640941fa79ebb3b5dc023fce659a4094640413855adbb3b5dc0465387269a09464044f174f8b53b5dc0109ce9149a094640b5368dedb53b5dc08acdc7b5a10946404e0350d6b93b5dc0ad4786c1a109464030a589d2b93b5dc0a67ede54a4094640",-116.93317520000001,44.07519725)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
FS=((-W2+CX,-D2+CY),(W2+CX,-D2+CY)); FN=((W2+CX,D2+CY),(-W2+CX,D2+CY))
FE=((W2+CX,-D2+CY),(W2+CX,D2+CY)); FW=((-W2+CX,D2+CY),(-W2+CX,-D2+CY))

def massing(s):
    s.walls(CX-W2,CX+W2,CY-D2,CY+D2,0,EAVE)
    s.box(CX-W2-0.18,CX+W2+0.18,CY-D2-0.18,CY+D2+0.18,EAVE,TOTAL,mat='wall')
    s.box(CX-W2+0.8,CX+W2-0.8,CY-D2+0.8,CY+D2-0.8,TOTAL-0.25,TOTAL+0.05,mat='roof')
    s.walls(CX-W2+2.0,CX+W2-3.0,CY+D2,CY+D2+7.5,0,3.6)
    s.box(CX-W2+1.8,CX+W2-2.8,CY+D2-0.2,CY+D2+7.7,3.6,3.95,mat='roof')
def openings(s):
    s.win(FS,0.62,2.0,1.0,3.9,'door')
    for t in (0.1,0.26,0.44,0.8,0.93): s.win(FS,t,1.55,1.75,4.35)
    for t in (0.18,0.5,0.86): s.win(FS,t,1.3,0.25,0.95)
    for t in (0.3,0.65):
        s.win(FE,t,1.45,1.75,4.3); s.win(FW,t,1.45,1.75,4.3)
def refinement(s):
    s.band(CX-W2,CX+W2,CY-D2,CY+D2,4.75,5.1,mat='accent',off=0.12)
    for t in (0.44,0.8):
        u=CX-W2+t*W; s.box(u-0.85,u+0.85,CY-D2-0.16,CY-D2,4.35,4.75,mat='accent')
    for u in (CX+1.55,CX+5.15):
        s.box(u-0.42,u+0.42,CY-D2-1.15,CY-D2-0.25,0,1.75,mat='accent')
    s.steps(FS,0.62,w=3.6,top=1.0,n=5)
def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refinement(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'One story on raised basement eave 5.6m/parapet 6.4m from photos; Overture height 4.51m approx eave.',photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
