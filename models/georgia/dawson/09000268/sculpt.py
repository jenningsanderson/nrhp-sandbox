#!/usr/bin/env python3
"""Gilleland, Boyd and Sallie, House (09000268), 3 Shepard's Ln., Dawsonville.
Evidence: NPS nomination Section 7 + Photos PDF (cache-ga5). 1929 Craftsman bungalow: 1.5-story frame weatherboard, side-gable with projecting front-gable porch roof + front-gable dormer (tripartite windows), wide overhanging eaves/knee braces/exposed rafters, full-width porch extending to porte cochere on thick brick piers with marble caps, paired Craftsman windows, external north chimney + two rear internal chimneys, lightning rods. Photos 1,3 viewed.
MATCH: Nearest 13.4m score26.6 area279.8 height4.53 fits bungalow+porch; second 15.8m/390.5m2 long40.9m bbox rejected. Assumptive nearest<=25m, identity_held. GERS 63b76986-3f28-4916-af35-54e0d761cfc6 v2 score 26.6 dist 13.4m area 279.8m2.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -168.1deg, front at +v (inferred street side; openings on all elevations).
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="09000268"; NAME='Gilleland, Boyd and Sallie, House'; GERS="63b76986-3f28-4916-af35-54e0d761cfc6"
ANG=-168.1; EAVE=3.7; TOTAL=7.0
U0,U1,V0,V1=-9,9,-6.5,6.5
WALL=[0.82, 0.78, 0.68, 1]; ROOF=[0.32, 0.3, 0.28, 1]; ACCENT=[0.45, 0.25, 0.18, 1]; TEXTURE="weatherboard"
ANCHOR=(-84.11942242,34.41617042)
FOOTPRINTS=[{'gersId': '63b76986-3f28-4916-af35-54e0d761cfc6', 'version': 2, 'outline': [[-84.1193413, 34.4162542], [-84.1195444, 34.4162186], [-84.1194977, 34.4160847], [-84.1193063, 34.4161242], [-84.1193413, 34.4162542]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000fa23b149a30755c04ce94fd147354140e01a8e9da60755c0537eada6463541409f5caed9a50755c0d86e7143423541403c2de4b6a20755c07e09cb8e43354140fa23b149a30755c04ce94fd147354140",-84.11942242,34.41617042)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_gable(U0,U1,V0,V1,EAVE,6.6,axis='u',over=0.7)
    for u in (-7.2,-5.6,-2.6,-1.2,2.4,3.8,6.4,7.8):
        s.win(F,(u-U0)/(U1-U0),1.05,1.05,2.95)
    s.win(F,0.53,1.3,0.2,3.0,'door')
    for t in (0.3,0.7):
        s.win(Lf,t,1.3,1.1,2.9); s.win(Rt,t,1.3,1.1,2.9); s.win(Bk,t,1.3,1.1,2.9)
    # Stage 5 fix: shed porch roof + projecting front-gable porch roof to the
    # porte cochere on slimmer marble-capped piers; chimneys embedded in roof.
    s.roof_shed_v(U0-1,U1+3.0,V1,V1+2.7,3.95,3.25,over=0.3)
    s.roof_gable(-4.6,4.6,V1-0.3,V1+2.95,3.45,5.25,axis='v',over=0.4)
    for u in (-8,-4,0,4,8,11.4):
        s.box(u-0.36,u+0.36,V1+2.05,V1+2.55,0,3.1,mat='accent')
        s.box(u-0.48,u+0.48,V1+1.95,V1+2.65,3.1,3.32,mat='trim')
    s.dormer(0,V1-2.6,'N',4.15,w=3.0,h=1.5,depth=2.2)
    s.chimney(U1-0.4,0,0,7.0,0.9); s.chimney(-4,V0+1.2,3.4,7.0,0.8); s.chimney(4,V0+1.2,3.4,7.0,0.8)
    s.brackets(F,3.7,n=12); s.steps(F,0.53,w=2.2,top=0.4,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.7m/total 7.0m from nomination form, photo proportion and footprint scale; Overture height 4.525801658630371 noted not blindly used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
