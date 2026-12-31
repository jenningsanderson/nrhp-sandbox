#!/usr/bin/env python3
"""Montgomery County Courthouse (76000441), Court Sq., Mount Ida.
Evidence: Montgomery County Courthouse (1923, Clyde A. Ferrel): two-story rectangular fieldstone (random pattern) building on court square, classical/rustic blend, south entrance dominated by pediment on two large pier-like stone pilasters, tympanum imbricated shingling + central oculus/oriel window, hipped (truncated) roof, regular window arrangement, double entranceway with transom, small rear bay originally; 1975 one-story annex attached (excluded - separate wrapping footprint). Section 7 read; B&W photos viewed (south front, side chimneys).
MATCH: score 35.3, dist 4.7 m, area 235.0 m2, margin 7.6; 17.1x13.8 m squarish block = 1923 courthouse; 1004.6 m2 wrapping neighbour rejected as 1975 annex (identity by size/form, annex excluded). Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 17.1m at -3.2deg, v depth 13.8m.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="76000441"; NAME="Montgomery County Courthouse"; GERS="9740c114-b7ed-40e1-a2f0-147b3e5f9406"
ANG=-3.2; EAVE=7.4; TOTAL=10.2; W=17.1; D=13.8
WALL=[0.58, 0.52, 0.44, 1]; ROOF=[0.45, 0.43, 0.4, 1]; ACCENT=[0.32, 0.28, 0.22, 1]; TEXTURE="ashlar"
ANCHOR=(-93.63240323,34.55786595)
FOOTPRINTS=[{'gersId': '9740c114-b7ed-40e1-a2f0-147b3e5f9406', 'version': 4, 'outline': [[-93.632492, 34.5579324], [-93.6325004, 34.5578081], [-93.6323145, 34.5577995], [-93.632306, 34.5579238], [-93.632492, 34.5579324]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000d3beb9bf7a6857c07cb031546a4741403e2df5e27a6857c0d2787d416647414058923cd7776857c0d21c59f96547414022c495b3776857c07c540d0c6a474140d3beb9bf7a6857c07cb031546a474140",-93.63240323,34.55786595)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
Nseg=((-W2,D2),(W2,D2)); Sseg=((W2,-D2),(-W2,-D2)); Wseg=((-W2,-D2),(-W2,D2)); Eseg=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_hip(-W2,W2,-D2,D2,EAVE,TOTAL,3.4,over=0.45)
    # Stage 2
    for t in (0.14,0.3,0.7,0.86):
     s.win(Sseg,t,1.1,1.2,3.2); s.win(Sseg,t,1.1,4.4,6.6)
    s.win(Sseg,0.5,2.0,0.2,3.4,'door')
    for seg in (Eseg,Wseg,Nseg):
     for t in (0.25,0.5,0.75): s.win(seg,t,1.1,1.2,3.2); s.win(seg,t,1.1,4.4,6.6)
    # Stage 3
    # projecting pedimented south entry on pier pilasters
    s.box(-3.4,-2.5,-D2-0.9,-D2,0,7.8,mat='wall'); s.box(2.5,3.4,-D2-0.9,-D2,0,7.8,mat='wall')
    s.walls(-3.4,3.4,-D2-0.9,-D2,3.6,7.8,sides='S')
    s.roof_gable(-3.4,3.4,-D2-0.9,-D2+1.2,7.8,9.6,axis='v',over=0.3)
    s.win(((-3.4,-D2-0.9),(3.4,-D2-0.9)),0.5,1.0,7.9,8.8,'disc')
    s.win(Sseg,0.5,1.6,4.6,6.8)
    s.chimney(-W2+1.2,2,7.6,10.4,0.8); s.chimney(W2-1.2,2,7.6,10.4,0.8)
    s.steps(Sseg,0.5,w=3.0,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.4m/total 10.2m from nomination form + photo proportion; no Overture height used.",photo_credit="NRHP nomination Text PDF photo pages (Photos PDF placeholder)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
