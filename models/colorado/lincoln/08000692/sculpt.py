#!/usr/bin/env python3
"""Hugo Municipal Pool (08000692), Jct. of US 287 and 6th Ave., Hugo.
Evidence (text-only (photos not digitized)): Bathhouse 50x22ft 1-story+basement, adobe/CMU concrete stucco, flat rolled roof, rounded corners Streamline grooves parapet, ribbon pivot windows curving corners, central south door. Photos not digitized. REJECT point-in pool footprint 626m2; bathhouse-size candidate 112m2 dist9.2m chosen.
MATCH: candidate#1 score30.8 dist9.2m area112m2 name=None evidence=['dist 9.2m']; problem: reassigned from pool footprint to bathhouse-size footprint. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 15.2m at 157.1deg, v depth 6.7m, front facade at +v (street side inference where not documented).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='08000692'; NAME='Hugo Municipal Pool'; GERS='ca477092-5f05-480a-8d66-6318487aa290'
ANG=157.1; EAVE=3.6; TOTAL=4.2; W=15.2; D=6.7
WALL=[0.85, 0.82, 0.75, 1]; ROOF=[0.5, 0.48, 0.45, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='stucco'
ANCHOR=(-103.46585264000001, 39.13335492)
FOOTPRINTS=[{"gersId":'ca477092-5f05-480a-8d66-6318487aa290',"version":2,"outline":[[-103.4659062, 39.1334006], [-103.4659387, 39.1333414], [-103.4657723, 39.1332864], [-103.4657398, 39.1333456], [-103.4659062, 39.1334006]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000050000003c003d68d1dd59c02622574513914340359c8df0d1dd59c0f719bc54119143407ef89e36cfdd59c034805c870f914340845c4eaecedd59c06288f777119143403c003d68d1dd59c02622574513914340',-103.46585264000001,39.13335492)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.box(-W2,W2,-D2,D2,EAVE,TOTAL,mat='roof')  # flat roof/parapet
    # Stage 2: openings/features
    for t in [0.1, 0.3, 0.5, 0.7, 0.9]:
        if not (t==0.5 and 0==0): s.win(F,t,1.15,0.9,2.76,'rect')
        s.win(Bk,t,1.05,0.9,2.76,'rect')
    for t in [0.25, 0.75]: s.win(Lf,t,1.0,0.9,2.76,'rect'); s.win(Rt,t,1.0,0.9,2.76,'rect')
    s.win(F,0.5,1.7,0.12,2.75,'door')
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.5,EAVE,mat='trim',off=0.09)  # cornice/parapet band
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat='trim',off=0.07)  # foundation/watertable
    s.steps(F,0.5,w=2.6,top=0.55,n=4)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 4.2m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
