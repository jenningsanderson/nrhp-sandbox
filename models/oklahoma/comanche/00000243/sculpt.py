#!/usr/bin/env python3
"""Federal Building and US Courthouse (00000243), Jct. of SW 5th St. and SW "E" Ave., Lawton.
Evidence: Classical Revival 3-story: limestone first level, buff brick upper two, metal hipped roof behind parapet, dentil limestone cornice, belt course, spandrels, symmetrical fenestration, arched first-floor windows, 12/12 second, 8/8 third, granite entry stairs, brick chimney. Section 7 read; Photos viewed.
MATCH: score 115 point-in-footprint, exact name match, margin 115 over next; identity confident. Chosen GERS 8bdcac07-3848-4812-bb6e-93d2a6cb75f1 v1, score 115.0, dist 0.0m, area 625.8m2, sources ['OpenStreetMap'].
Anchor = footprint ring vertex-mean (-98.39492494999999, 34.6031778), never NRHP point [-98.39483043399997, 34.603174041000045].
Frame: u width 30.59m at -90.3deg, v depth 20.46m, front facade at +v; walls are the exact Overture footprint prism.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="00000243"; NAME='Federal Building and US Courthouse'; GERS="8bdcac07-3848-4812-bb6e-93d2a6cb75f1"
ANG=-90.34; EAVE=11.0; TOTAL=12.6; W=30.59; D=20.46
WALL=[0.72, 0.58, 0.42, 1]; ROOF=[0.35, 0.38, 0.4, 1]; ACCENT=[0.85, 0.82, 0.75, 1]; TEXTURE="brick"
ANCHOR=(-98.39492494999999, 34.6031778)
FOOTPRINTS=[{'gersId': '8bdcac07-3848-4812-bb6e-93d2a6cb75f1', 'version': 1, 'outline': [[-98.3948123, 34.6033156], [-98.3950356, 34.6033167], [-98.3950376, 34.60304], [-98.3948143, 34.6030389], [-98.3948123, 34.6033156]]}]
PRISM=[(-15.29, 10.23), (-15.29, -10.23), (15.29, -10.23), (15.29, 10.23)]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000bf23cf9a449958c054951172394d41405eb06543489958c0b9d04b7b394d41402e2cc94b489958c005172b6a304d41408f9f32a3449958c0a0dbf060304d4140bf23cf9a449958c054951172394d4140",-98.39492494999999,34.6031778)
T,_th=uv_transform(ANG)
# shift frame origin to footprint bounds centre so prism/faces align
_cu,_cv=-0.000,-0.000
_T0=T
def T(u,v):
    x,y=_T0(u+_cu,v+_cv); return [x,y]
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing (exact footprint prism, documented roof)
    s.prism(PRISM,0,EAVE,mat='wall')
    s.roof_hip(-W2,W2,-D2,D2,EAVE,TOTAL,5.73,over=0.35)
    # Stage 2: openings/features (documented bay rhythm)
    for i in range(4): s.win(F,(i+1)/(4+1),1.3,1.0,3.6,'arch')
    for i in range(6):
        s.win(Lf,(i+1)/(6+1),1.3,1.0,3.6,'arch'); s.win(Rt,(i+1)/(6+1),1.3,1.0,3.6,'arch')
    for i in range(4): s.win(F,(i+1)/(4+1),1.1,4.6,7.4,'rect')
    for i in range(6):
        s.win(Lf,(i+1)/(6+1),1.1,4.6,7.4,'rect'); s.win(Rt,(i+1)/(6+1),1.1,4.6,7.4,'rect')
    for i in range(4): s.win(F,(i+1)/(4+1),1.0,8.2,10.2,'rect')
    for i in range(6):
        s.win(Lf,(i+1)/(6+1),1.0,8.2,10.2,'rect'); s.win(Rt,(i+1)/(6+1),1.0,8.2,10.2,'rect')
    s.win(Bk,0.5,1.2,0.2,min(2.8,EAVE-0.4),'door')
    # Stage 3: materials/refinement (identity features from evidence)
    s.band(-W2,W2,-D2,D2,3.8,4.05,mat='trim',off=0.09)
    s.band(-W2,W2,-D2,D2,10.55,11.0,mat='trim',off=0.12)
    s.win(F,0.14,1.5,0.3,3.4,'door'); s.steps(F,0.14,w=2.6,top=0.5,n=3)
    for u in (-W2+0.4,-W2/2,0,W2/2,W2-0.4): s.box(u-0.18,u+0.18,D2,D2+0.18,4.1,10.5,mat='trim')
    s.chimney(-W2+2,-D2+3,11.2,13.0,0.8)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 11.0m/total 12.6m from nomination form, story count and photo proportion; Overture height None not used as sole source.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
