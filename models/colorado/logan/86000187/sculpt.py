#!/usr/bin/env python3
"""US Post Office, Federal Building, and Federal Courthouse--Sterling Main (86000187), Third and Popular Sts., Sterling.
Evidence (text+photos): 4-story rectangular tan brick federal building sandstone 1st floor, Beaux-Arts flat asphalt roof (orig hipped tin), projecting wings, cast-stone eagle entrance, regular sash. Photo1 viewed. Footprint merged block.
MATCH: candidate#0 score34.1 dist5.9m area2200m2 name=None evidence=['dist 5.9m']; problem: merged block footprint 2200m2; modelled 4-story federal block only. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 34m at 60.5deg, v depth 22m, front facade at +v (street side inference where not documented).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='86000187'; NAME='US Post Office, Federal Building, and Federal Courthouse--Sterling Main'; GERS='bdfb558b-ed9a-4af6-972b-9f834e373103'
ANG=60.5; EAVE=15.0; TOTAL=16.0; W=34; D=22
WALL=[0.78, 0.66, 0.5, 1]; ROOF=[0.4, 0.38, 0.36, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='brick/sandstone'
ANCHOR=(-103.20802724, 40.62487598)
FOOTPRINTS=[{"gersId":'bdfb558b-ed9a-4af6-972b-9f834e373103',"version":2,"outline":[[-103.2077371, 40.6250021], [-103.2081133, 40.6251615], [-103.2084624, 40.6246868], [-103.2080863, 40.6245274], [-103.2077371, 40.6250021]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000050000009eaa8c904bcd59c036b79d1100504440355772ba51cd59c0f19bc24a05504440869cad7257cd59c0171fb0bcf54f4440b94f334951cd59c05b3a8b83f04f44409eaa8c904bcd59c036b79d1100504440',-103.20802724,40.62487598)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.box(-W2,W2,-D2,D2,EAVE,TOTAL,mat='roof')  # flat roof/parapet
    # Stage 2: openings/features
    for t in [0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929]:
        if not (t==0.5 and 0==0): s.win(F,t,1.15,0.9,3.13,'rect')
        s.win(Bk,t,1.05,0.9,3.13,'rect')
    for t in [0.1, 0.3, 0.5, 0.7, 0.9]: s.win(Lf,t,1.0,0.9,3.13,'rect'); s.win(Rt,t,1.0,0.9,3.13,'rect')
    for t in [0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929]:
        if not (t==0.5 and 1==0): s.win(F,t,1.15,4.5,6.73,'rect')
        s.win(Bk,t,1.05,4.5,6.73,'rect')
    for t in [0.1, 0.3, 0.5, 0.7, 0.9]: s.win(Lf,t,1.0,4.5,6.73,'rect'); s.win(Rt,t,1.0,4.5,6.73,'rect')
    for t in [0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929]:
        if not (t==0.5 and 2==0): s.win(F,t,1.15,8.1,10.33,'rect')
        s.win(Bk,t,1.05,8.1,10.33,'rect')
    for t in [0.1, 0.3, 0.5, 0.7, 0.9]: s.win(Lf,t,1.0,8.1,10.33,'rect'); s.win(Rt,t,1.0,8.1,10.33,'rect')
    for t in [0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929]:
        if not (t==0.5 and 3==0): s.win(F,t,1.15,11.7,13.93,'rect')
        s.win(Bk,t,1.05,11.7,13.93,'rect')
    for t in [0.1, 0.3, 0.5, 0.7, 0.9]: s.win(Lf,t,1.0,11.7,13.93,'rect'); s.win(Rt,t,1.0,11.7,13.93,'rect')
    s.win(F,0.5,1.7,0.12,2.75,'door')
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.5,EAVE,mat='trim',off=0.09)  # cornice/parapet band
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat='trim',off=0.07)  # foundation/watertable
    s.band(-W2,W2,-D2,D2,3.6,3.82,mat='trim',off=0.06)  # belt course
    s.steps(F,0.5,w=2.6,top=0.55,n=4)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 15.0m/total 16.0m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
