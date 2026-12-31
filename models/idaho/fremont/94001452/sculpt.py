#!/usr/bin/env python3
"""Sherwood, Joseph, House and Store (94001452), ID 87 W of jct. with US 20, Island Park, Idaho.
Evidence read/viewed: NPS Section 7 + Photos 1-3 viewed (southeast/southwest/northeast). c.1899 frame house/store 55x37ft, 46ft high stated, 2.5 stories, rock foundation, clapboard, gable roof corrugated iron, porch across front and sides (sides enclosed), 2/2 sash, south double doors, four second-floor front windows, rear shed/cross-gable additions.
MATCH: Chosen b2d05eb9 v3 score90 point-in, rotated 16.5x13.7m rectangle matching 55ft width + porch depth; frame u at -60deg along front. Rejected distant unnamed.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -60deg from east; explicit dimensions in build functions below.
No procedural generator; hand-sculpted from nomination text/photos."""
import math, sys
from pathlib import Path
REF="94001452"; NAME='Sherwood, Joseph, House and Store'; GERS="b2d05eb9-4300-4db1-9672-64227e440ad2"
ANG=-60; EAVE=6.4; TOTAL=11.2; W=16.5; D=13.7; CX=0; CY=0
WALL=[0.48, 0.4, 0.32, 1]; ROOF=[0.42, 0.38, 0.34, 1]; ACCENT=[0.8, 0.75, 0.66, 1]; TEXTURE="wood"
ANCHOR=(-111.386359,44.6658945)
FOOTPRINTS=[
 {'gersId': 'b2d05eb9-4300-4db1-9672-64227e440ad2', 'version': 3, 'outline': [[-111.386487, 44.665928], [-111.386382, 44.665799], [-111.386231, 44.665861], [-111.386336, 44.66599], [-111.386487, 44.665928]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000001155f833bcd85bc0cfbef2203d554640d670917bbad85bc0d15ad1e638554640e36c3a02b8d85bc04757e9ee3a5546401e51a1bab9d85bc045bb0a293f5546401155f833bcd85bc0cfbef2203d554640",-111.386359,44.6658945)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
FS=((-W2+CX,-D2+CY),(W2+CX,-D2+CY)); FN=((W2+CX,D2+CY),(-W2+CX,D2+CY))
FE=((W2+CX,-D2+CY),(W2+CX,D2+CY)); FW=((-W2+CX,D2+CY),(-W2+CX,-D2+CY))

def massing(s):
    s.walls(-W2+1.6,W2-1.6,-D2+2.0,D2-1.2,0,EAVE)
    s.roof_gable(-W2+1.6,W2-1.6,-D2+2.0,D2-1.2,EAVE,TOTAL,axis='u',over=0.45)
    s.roof_shed_v(-W2,W2,-D2,-D2+2.1,3.0,3.75,over=0.25)
    s.roof_shed_u(-W2,-W2+1.7,-D2+2.0,D2-1.2,3.0,3.75,over=0.2)
    s.roof_shed_u(W2-1.7,W2,-D2+2.0,D2-1.2,3.75,3.0,over=0.2)
    s.walls(-4.5,2.5,D2-1.2,D2+1.6,0,3.0)
    s.roof_shed_v(-4.5,2.5,D2-1.2,D2+1.6,3.7,3.05,over=0.25)
    s.walls(3.2,6.8,D2-1.2,D2+2.2,0,3.4)
    s.roof_gable(3.2,6.8,D2-1.2,D2+2.2,3.4,5.2,axis='v',over=0.25)
def openings(s):
    F=((-W2+1.6,-D2+2.0),(W2-1.6,-D2+2.0))
    s.win(F,0.46,1.8,0.15,2.7,'door')
    for t in (0.16,0.72,0.88): s.win(F,t,1.05,1.0,2.75)
    for t in (0.16,0.38,0.62,0.86): s.win(F,t,1.05,3.9,5.9)
    for seg in (((W2-1.6,-D2+2.0),(W2-1.6,D2-1.2)),((-W2+1.6,D2-1.2),(-W2+1.6,-D2+2.0))):
        for t in (0.35,0.68): s.win(seg,t,1.0,3.9,5.9)
        s.win(seg,0.5,0.85,7.2,8.7)
    B=((W2-1.6,D2-1.2),(-W2+1.6,D2-1.2))
    for t in (0.35,0.65): s.win(B,t,1.0,3.9,5.9)
def refinement(s):
    for u in (-7.6,-4.8,-2.0,0.8,3.6,6.4,7.8): s.column(u,-D2+0.25,0,3.05,0.09)
    s.band(-W2+1.6,W2-1.6,-D2+2.0,D2-1.2,0,0.55,mat='accent',off=0.08)
    s.steps(((-W2,-D2),(W2,-D2)),0.06,w=1.6,top=0.55,n=3)
    s.steps(((-W2,-D2),(W2,-D2)),0.94,w=1.6,top=0.55,n=3)
    s.chimney(2.8,0.4,8.6,12.0,0.7)
def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refinement(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'2.5 stories eave 6.4m/ridge 11.2m from photos; nomination 46ft (14m) height appears overstated for 11.3m depth and is not used. Overture height 3.3m is fragmentary.',photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
