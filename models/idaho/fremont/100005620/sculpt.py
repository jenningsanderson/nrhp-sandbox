#!/usr/bin/env python3
"""Albaugh, Eleanor, Cabin (100005620), 4141 Upper Teton Ave., Island Park, Idaho.
Evidence read/viewed: Idaho SHPO nomination PDF (NPS Text/Photos not digitized, placeholder PDFs) Section 7 + exterior photos 1-8 viewed. 1926 1.5-story side-gabled log cabin, west addition 1945-55, steep standing-seam metal roof, three gabled porches, pink sandstone front chimney/fireplace, picture windows flanking it, green shutters.
MATCH: Chosen 51618b49 v3 score90 point-in-footprint, 17.6x7.0m rectangle matching side-gabled cabin; rejected west neighbour cf33217a (18.7m, larger irregular).
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0deg from east; explicit dimensions in build functions below.
No procedural generator; hand-sculpted from nomination text/photos."""
import math, sys
from pathlib import Path
REF="100005620"; NAME='Albaugh, Eleanor, Cabin'; GERS="51618b49-d42a-43ab-a4c8-1c6e4095c7ff"
ANG=0; EAVE=2.9; TOTAL=5.8; W=17.6; D=7.0; CX=0; CY=0
WALL=[0.36, 0.24, 0.16, 1]; ROOF=[0.16, 0.32, 0.28, 1]; ACCENT=[0.85, 0.8, 0.7, 1]; TEXTURE="log"
ANCHOR=(-111.327844,44.5012945)
FOOTPRINTS=[
 {'gersId': '51618b49-d42a-43ab-a4c8-1c6e4095c7ff', 'version': 3, 'outline': [[-111.327733, 44.501263], [-111.327733, 44.501326], [-111.327955, 44.501326], [-111.327955, 44.501263], [-111.327733, 44.501263]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000007a34d593f9d45bc0f1d8cf62294046407a34d593f9d45bc037514b732b404640d2e3f736fdd45bc037514b732b404640d2e3f736fdd45bc0f1d8cf62294046407a34d593f9d45bc0f1d8cf6229404640",-111.327844,44.5012945)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
FS=((-W2+CX,-D2+CY),(W2+CX,-D2+CY)); FN=((W2+CX,D2+CY),(-W2+CX,D2+CY))
FE=((W2+CX,-D2+CY),(W2+CX,D2+CY)); FW=((-W2+CX,D2+CY),(-W2+CX,-D2+CY))

def massing(s):
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_gable(-W2,W2,-D2,D2,EAVE,TOTAL,axis='u',over=0.45)
    s.walls(1.2,3.4,-D2-1.5,-D2,0,2.5,sides='EW')
    s.roof_gable(1.2,3.4,-D2-1.5,-D2,2.5,3.6,axis='v',over=0.2)
    s.walls(W2,W2+1.4,-1.1,1.1,0,2.5,sides='NS')
    s.roof_gable(W2,W2+1.4,-1.1,1.1,2.5,3.5,axis='u',over=0.2)
    s.walls(-W2-1.4,-W2,-1.1,1.1,0,2.5,sides='NS')
    s.roof_gable(-W2-1.4,-W2,-1.1,1.1,2.5,3.5,axis='u',over=0.2)
def openings(s):
    s.win(FS,0.63,1.05,0.1,2.35,'door')
    for t,w in ((0.16,2.6),(0.42,2.6),(0.80,1.8)): s.win(FS,t,w,0.85,2.45)
    s.win(FS,0.05,0.95,0.9,2.4)
    s.win(FE,0.5,1.0,0.1,2.3,'door'); s.win(FE,0.82,1.5,0.9,2.4); s.win(FE,0.5,0.8,3.6,4.7)
    s.win(FW,0.5,1.0,0.1,2.3,'door')
    for t in (0.18,0.82): s.win(FW,t,0.9,0.9,2.4)
    s.win(FW,0.5,0.8,3.6,4.7)
    for t,w in ((0.14,1.7),(0.38,2.4),(0.62,0.95),(0.76,0.95)): s.win(FN,t,w,0.9,2.4)
def refinement(s):
    s.box(-1.15,0.15,-D2-0.55,-D2,0,4.6,mat='accent')
    s.chimney(-0.5,0,4.8,6.5,0.85,mat='accent'); s.chimney(-2.2,0,4.8,6.3,0.6)
    for u,v in ((1.35,-D2-1.35),(3.25,-D2-1.35),(W2+1.25,-0.95),(W2+1.25,0.95),(-W2-1.25,-0.95),(-W2-1.25,0.95)):
        s.column(u,v,0,2.5,0.09)
    for u in (-6.9,-3.6,4.6,7.6):
        s.box(u-0.28,u-0.05,-D2-0.12,-D2,0.85,2.45,mat='roof')
        s.box(u+1.05,u+1.28,-D2-0.12,-D2,0.85,2.45,mat='roof')
def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refinement(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'1.5-story cabin, eave 2.9m/total 5.8m from photo proportion and footprint width; Overture height 3.69m is eave-ish and understates steep roof.',photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
