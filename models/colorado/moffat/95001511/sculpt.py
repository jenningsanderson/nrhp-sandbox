#!/usr/bin/env python3
"""Vanatta Apartments (95001511), 660 Yampa Ave., Craig.
Evidence (text+photos): 1924 two-story front-gabled wood-frame apartments 44x30ft concrete basement lap siding standing-seam metal roof exposed rafters, brick chimney south, east central vestibule 15-light door flanked 10-light windows tripartite sides short gable, evenly spaced 15-light French doors both stories east, molding band between stories, six-light window below gable peak knee braces, north/south paired 6/1 windows, west enclosed two-story gabled stairwell. Garage contributing not modelled (separate). Photos PDF viewed first page only in batch check.
MATCH: score38 dist2.0m margin4.2 over 80m2 candidate; footprint 15.4x11.1m vs text 13.4x9.1m+vestibule/stairwell close, margin small flagged.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u=15.4m at 180deg, v=11.1m, front at +v unless noted in build.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="95001511"; NAME='Vanatta Apartments'; GERS="b1c31f31-7bca-467a-879f-73b072f2d71a"
ANG=180; EAVE=6.2; TOTAL=9.0; W=15.4; D=11.1
WALL=[0.78, 0.74, 0.66, 1]; ROOF=[0.4, 0.42, 0.44, 1]; ACCENT=[0.88, 0.85, 0.78, 1]; TEXTURE="wood"
ANCHOR=(-107.547658,40.517195)
FOOTPRINTS=[
 {'gersId': 'b1c31f31-7bca-467a-879f-73b072f2d71a', 'version': 2, 'outline': [[-107.547749, 40.517145], [-107.547567, 40.517145], [-107.547567, 40.517245], [-107.547749, 40.517245], [-107.547749, 40.517145]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000ab5ad2510ee35ac01c25afce314244409b5775560be35ac01c25afce314244409b5775560be35ac080828b1535424440ab5ad2510ee35ac080828b1535424440ab5ad2510ee35ac01c25afce31424440",-107.547658,40.517195)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-W2+1.4,W2-1.2,-D2+0.8,D2-0.8,0,EAVE)
    s.roof_gable(-W2+1.4,W2-1.2,-D2+0.8,D2-0.8,EAVE,TOTAL,axis='u',over=0.5)
    #STAGE2
    for t in (0.2,0.8):
        s.win(((-W2+1.4,-D2+0.8),(-W2+1.4,D2-0.8)),t,1.25,0.4,2.9,'door')
        s.win(((-W2+1.4,-D2+0.8),(-W2+1.4,D2-0.8)),t,1.25,3.6,6.0,'door')
    s.win(((-W2+1.4,-D2+0.8),(-W2+1.4,D2-0.8)),0.5,0.8,7.2,8.1)
    for seg in (F,Bk):
        for t in (0.22,0.42,0.68,0.86):
            s.win(seg,t,1.15,1.2,2.9); s.win(seg,t,1.15,4.3,5.9)
    #STAGE3
    s.walls(-W2,-W2+1.4,-1.7,1.7,0,3.1,mat='wall'); s.roof_gable(-W2,-W2+1.4,-1.7,1.7,3.1,4.2,axis='u',over=0.25)
    s.win(((-W2,-1.7),(-W2,1.7)),0.5,1.1,0.2,2.7,'door')
    s.band(-W2+1.4,W2-1.2,-D2+0.8,D2-0.8,3.25,3.55,mat='trim',off=0.1)
    s.chimney(2.5,-D2+1.6,7.4,9.5,0.65,mat='accent')
    s.brackets(((-W2+1.4,D2-0.8),(W2-1.2,D2-0.8)),6.2,n=5); s.brackets(((W2-1.2,-D2+0.8),(-W2+1.4,-D2+0.8)),6.2,n=5)
    s.steps(((-W2,-1.7),(-W2,1.7)),0.5,w=1.6,top=0.45,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.2/total 9.0m two-story front gable; Overture 4.61m rejected.',photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
