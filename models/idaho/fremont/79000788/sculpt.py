#!/usr/bin/env python3
"""Sack, Johnny, Cabin (79000788), Island Park, Big Springs, Idaho.
Evidence read/viewed: NPS Section 7 + Photos viewed (south front, northeast corner). 1932-34 log bungalow ~20x27ft, sleeping/entry porches, shed dormer east giving two second-story bedrooms, stone piers/foundation at entry porch, extended eaves/exposed rafters/chopped gables, white chinking/trim, varied fixed/sliding sash.
MATCH: Chosen b844af57 v1 score55.5 named 'Johnny Sack's Cabin', 1.2m, 6.4x9.1m; only candidate.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0deg from east; explicit dimensions in build functions below.
No procedural generator; hand-sculpted from nomination text/photos."""
import math, sys
from pathlib import Path
REF="79000788"; NAME='Sack, Johnny, Cabin'; GERS="b844af57-59f2-44c4-a2de-1e2341c6cb33"
ANG=0; EAVE=3.1; TOTAL=6.1; W=6.4; D=9.1; CX=0; CY=0
WALL=[0.34, 0.2, 0.13, 1]; ROOF=[0.3, 0.28, 0.24, 1]; ACCENT=[0.88, 0.84, 0.74, 1]; TEXTURE="log"
ANCHOR=(-111.25495105,44.50025345)
FOOTPRINTS=[
 {'gersId': 'b844af57-59f2-44c4-a2de-1e2341c6cb33', 'version': 1, 'outline': [[-111.2549125, 44.5002947], [-111.2549913, 44.5002939], [-111.2549896, 44.5002122], [-111.2549108, 44.500213], [-111.2549125, 44.5002947]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000ddb5847c50d05bc05a6e1fa809404640ee9007c751d05bc0b47169a1094046407d34e6bf51d05bc0b50710f4064046406c59637550d05bc05c04c6fa06404640ddb5847c50d05bc05a6e1fa809404640",-111.25495105,44.50025345)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
FS=((-W2+CX,-D2+CY),(W2+CX,-D2+CY)); FN=((W2+CX,D2+CY),(-W2+CX,D2+CY))
FE=((W2+CX,-D2+CY),(W2+CX,D2+CY)); FW=((-W2+CX,D2+CY),(-W2+CX,-D2+CY))

def massing(s):
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_gable(-W2,W2,-D2,D2,EAVE,TOTAL,axis='v',over=0.55)
    s.walls(W2,W2+1.9,-D2+0.4,0.6,0,2.45)
    s.roof_shed_u(W2,W2+1.9,-D2+0.4,0.6,3.15,2.55,over=0.25)
    s.walls(-1.5,0.6,-D2-1.6,-D2,0,2.5,sides='EW')
    s.roof_gable(-1.5,0.6,-D2-1.6,-D2,2.5,3.7,axis='v',over=0.25)
    s.walls(0.4,W2+0.7,-0.8,3.4,3.3,4.75,sides='E')
    s.roof_shed_u(0.4,W2+0.7,-0.8,3.4,5.35,4.8,over=0.2)
def openings(s):
    s.win(FS,0.42,1.0,0.1,2.3,'door')
    for t in (0.72,0.9): s.win(FS,t,0.95,0.95,2.35)
    s.win(FS,0.5,0.85,3.9,4.9)
    for v in (-3.4,-1.9,-0.4):
        s.win(((W2+1.9,v),(W2+1.9,v+1.3)),0.5,1.1,0.75,2.3)
    for t in (0.3,0.62): s.win(FE,t,0.9,1.0,2.3)
    s.win(((W2+0.7,-0.8),(W2+0.7,3.4)),0.5,2.2,3.55,4.55)
    for t in (0.28,0.55,0.8): s.win(FW,t,0.85,1.0,2.25)
    s.win(FN,0.5,0.9,1.0,2.3); s.win(FN,0.5,0.85,3.9,4.9)
def refinement(s):
    for u,v in ((-1.35,-D2-1.45),(0.45,-D2-1.45)):
        s.box(u-0.3,u+0.3,v-0.3,v+0.3,0,1.1,mat='accent')
        s.column(u,v,1.1,2.5,0.1)
    for u,v in ((-W2,-D2),(W2,-D2),(-W2,D2),(W2,D2)):
        s.box(u-0.16,u+0.16,v-0.16,v+0.16,0,EAVE,mat='accent')
    s.brackets(((-W2-0.5,-D2),( -W2-0.5,D2)),3.05,n=7)
    s.brackets(((W2+0.5,D2),(W2+0.5,-D2)),3.05,n=7)
    s.chimney(-1.4,2.2,4.6,6.6,0.65,mat='accent')
def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refinement(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'1.5-story bungalow eave 3.1m/total 6.1m from photo proportion over 6.4m width.',photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
