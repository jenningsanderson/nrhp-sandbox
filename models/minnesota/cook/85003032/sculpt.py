#!/usr/bin/env python3
"""Clearwater Lodge (85003032), Off CR 66, Grand Marais.
Evidence: NPS nomination Section 7 + Photos PDF viewed. Clearwater Lodge, rectangular 2-storey gable-roof log building about 40x60ft, exposed saddle-notched logs, covered front porch SE elevation, extended shed dormer NE elevation, painted yellow-gold, massive stone fireplace. Photo 1926 facing east viewed: long log lodge, porch, chimneys.
MATCH: score54.6 name-sim Clearwater Historic Lodge dist5m area387m2, identity strong. GERS 581a4352-bbbc-4d8b-b6ee-3589f01d9679 score 54.6 dist 5.0m area 387m2.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u=22.4m at 147deg, v=19.4m, front at +v.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="85003032"; NAME='Clearwater Lodge'; GERS="581a4352-bbbc-4d8b-b6ee-3589f01d9679"
ANG=147; EAVE=5.8; TOTAL=8.8; W=22.40; D=19.40
WALL=[0.78, 0.6, 0.3, 1]; ROOF=[0.36, 0.3, 0.26, 1]; ACCENT=[0.42, 0.34, 0.26, 1]; TEXTURE="clapboard"
ANCHOR=(-90.38255718,48.06944291)
FOOTPRINTS=[{'gersId': '581a4352-bbbc-4d8b-b6ee-3589f01d9679', 'version': 2, 'outline': [[-90.3826193, 48.0695091], [-90.3826943, 48.0694307], [-90.382654, 48.0694135], [-90.3826652, 48.0694018], [-90.3824519, 48.0693105], [-90.3823117, 48.0694566], [-90.3825036, 48.0695386], [-90.3825574, 48.0694825], [-90.3826193, 48.0695091]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000090000006114a9d57c9856c01fa397ace508484066b73b107e9856c050ebec1ae3084840c0eb33677d9856c05133a48ae20848404fd42d967d9856c04ba47e28e2084840c2b288177a9856c07c629d2adf08484034187ecb779856c0e5be30f4e30848408c2661f07a9856c0a2670ea4e6084840f07508d27b9856c0799274cde40848406114a9d57c9856c01fa397ace5084840",-90.38255718,48.06944291)
T,_th=uv_transform(ANG)
A=-14.54; B=7.86; C=-11.21; E=8.19; W2=W/2; D2=D/2
F=((A,E),(B,E)); Bk=((B,C),(A,C)); Lf=((A,C),(A,E)); Rt=((B,E),(B,C))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(A,B,C,E,0,EAVE); s.roof_gable(A,B,C,E,EAVE,TOTAL,axis='u',over=0.45); s.box(A,B,E,E+2.4,0,0.4,mat='trim'); s.roof_shed_v(A-0.2,B+0.2,E-0.2,E+2.6,4.3,3.4)
    # Stage 2: openings/features
    [s.win(F,t,0.95,1.1,3.0) for t in (0.14,0.30,0.70,0.86)]; [s.win(F,t,0.9,4.1,5.5) for t in (0.16,0.32,0.5,0.68,0.84)]; s.win(F,0.5,1.3,0.4,2.9,'door'); [s.win(Bk,t,0.9,1.1,3.0) or s.win(Bk,t,0.9,4.1,5.5) for t in (0.2,0.4,0.6,0.8)]; s.win(Lf,0.5,0.9,1.2,3.0); s.win(Rt,0.5,0.9,1.2,3.0)
    # Stage 3: materials/refinement
    [s.column(u,E+2.25,0.4,3.4,0.12,mat='accent') for u in (A+0.5,A+W*0.3,A+W*0.5,A+W*0.7,B-0.5)]; s.box(A+3,B-3,C-0.1,C+2.6,5.9,7.3,mat='wall'); s.roof_shed_v(A+3,B-3,C-0.3,C+2.8,7.0,7.9); [s.win(Bk,t,0.85,6.15,7.1) for t in (0.3,0.5,0.7)]; s.chimney(A+4,(C+E)/2,7.8,9.8,1.0,mat='accent'); s.chimney(B-4,(C+E)/2,7.8,9.8,1.0,mat='accent'); s.steps(F,0.5,w=2.6,top=0.4,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.8m/total 8.8m from nomination form + photo proportion; Overture height 5.175398826599121 noted not solely relied on.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
