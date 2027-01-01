#!/usr/bin/env python3
"""Warwick School (96000377), .75 mi E, .25 mi N of Jct. of US 177 and US 66, Meeker.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-ok6-5). WPA Warwick School rectangular one-story asphalt gable dropped extension polychromatic sandstone, east ribbon windows two bands six 9/9, central slope stone chimney, round-arch entries both ends east + west, gable vents, exposed rafters (photo).
MATCH: named Warwick Schoolhouse score55.1 dist6.2m; GERS 5dcb14ef-8023-46cb-bc16-1a125c68ab23 v2. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0.0deg, rect u -5.21..7.58 v -13.37..11.26, front E.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="96000377"; NAME="Warwick School"; GERS="5dcb14ef-8023-46cb-bc16-1a125c68ab23"
ANG=0.00; EAVE=3.9; TOTAL=6.9
U0=-5.21; U1=7.58; V0=-13.37; V1=11.26
WALL=[0.62, 0.52, 0.4, 1]; ROOF=[0.38, 0.36, 0.34, 1]; ACCENT=[0.86, 0.82, 0.72, 1]; TEXTURE="stone"
ANCHOR=(-97.00524553,35.68582775)
FOOTPRINTS=[{'gersId': '5dcb14ef-8023-46cb-bc16-1a125c68ab23', 'version': 2, 'outline': [[-97.0051617, 35.6859263], [-97.0052678, 35.6859296], [-97.0052717, 35.6858461], [-97.0052969, 35.6858469], [-97.0053032, 35.6857108], [-97.0051719, 35.6857068], [-97.0051617, 35.6859263]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000462cbd91544058c0affbd86eccd74140332ec14e564058c0dfad878accd7414009c61c5f564058c069cb14cec9d741404b11cfc8564058c010c8cad4c9d741401ba43be3564058c0cb411a5fc5d74140ec5685bc544058c089528c3dc5d74140462cbd91544058c0affbd86eccd74140",-97.00524553,35.68582775)
T,_th=uv_transform(ANG)
N=((U0,V1),(U1,V1)); S=((U1,V0),(U0,V0)); W=((U0,V1),(U0,V0)); E=((U1,V0),(U1,V1))
F,Bk,Lf,Rt=E,W,N,S
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis='v',over=0.42)
    s.win(Lf,0.250,1.05,1.15,3.20)
    s.win(Lf,0.750,1.05,1.15,3.20)
    s.win(Rt,0.250,1.05,1.15,3.20)
    s.win(Rt,0.750,1.05,1.15,3.20)
    s.win(Bk,0.250,1.05,1.15,3.20)
    s.win(Bk,0.750,1.05,1.15,3.20)
    for i in range(12):
     t=0.13+i*0.067; s.win(F,t,1.05,1.25,3.35)
    for t in (0.055,0.945): s.win(F,t,1.15,0.2,2.9,'arch')
    s.chimney(U1-0.35,0,0,7.4,1.1,mat='wall')
    s.win(W,0.5,1.15,0.2,2.9,'arch')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.9m/total 6.9m from nomination form, photo proportion and footprint height 4.259361743927002.",photo_credit="NRHP nomination Text/Photos PDF (cache-ok6-5)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
