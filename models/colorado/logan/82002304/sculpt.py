#!/usr/bin/env python3
"""First United Presbyterian Church (82002304), 130 S. 4th St., Sterling.
Evidence (text+photos): Buff brick limestone-trim church 2.5 stories, brick drum metal dome, symmetrical facade colossal 2-story portico 4 fluted Ionic columns pediment, 3 doors, large segmental-arch stained-glass side windows. Photo1 viewed. Footprint includes manse/annex.
MATCH: candidate#0 score58.6 dist3.3m area981m2 name=First Presbyterian Church evidence=['dist 3.3m', "name-sim 0.88 'First Presbyterian Church'"]; problem: merged church+manse footprint 981m2; modelled church only. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 26m at 149.0deg, v depth 20m, front facade at +v (street side inference where not documented).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='82002304'; NAME='First United Presbyterian Church'; GERS='795c607e-4e16-4171-9243-e46b1c45b476'
ANG=149.0; EAVE=9.0; TOTAL=13.0; W=26; D=20
WALL=[0.8, 0.7, 0.55, 1]; ROOF=[0.4, 0.45, 0.48, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='brick'
ANCHOR=(-103.21113771111112, 40.623682233333334)
FOOTPRINTS=[{"gersId":'795c607e-4e16-4171-9243-e46b1c45b476',"version":2,"outline":[[-103.2109516, 40.6234879], [-103.2108083, 40.6236816], [-103.2111529, 40.6238284], [-103.2111778, 40.6237948], [-103.2112884, 40.623842], [-103.2113774, 40.6237217], [-103.211251, 40.6236678], [-103.2112804, 40.623628], [-103.2109516, 40.6234879]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000090000007dc2233b80cd59c0d2f99573ce4f44406c8e18e27dcd59c0f88e75ccd44f444028fd738783cd59c07328e89bd94f44400a29e4ef83cd59c01ab50c82d84f44408c01c8bf85cd59c085effd0dda4f44404407133587cd59c01ba7d71cd64f4440d40fea2285cd59c0bd48b258d44f44404b123a9e85cd59c0586fd40ad34f44407dc2233b80cd59c0d2f99573ce4f4440',-103.21113771111112,40.623682233333334)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.box(-W2,W2,-D2,D2,EAVE,TOTAL,mat='roof')  # flat roof/parapet
    # Stage 2: openings/features
    for t in [0.167, 0.5, 0.833]:
        if not (t==0.5 and 0==0): s.win(F,t,1.35,0.9,3.5,'rect')
        s.win(Bk,t,1.05,0.9,3.5,'rect')
    for t in [0.1, 0.3, 0.5, 0.7, 0.9]: s.win(Lf,t,1.0,0.9,3.5,'rect'); s.win(Rt,t,1.0,0.9,3.5,'rect')
    for t in [0.167, 0.5, 0.833]:
        if not (t==0.5 and 1==0): s.win(F,t,1.35,5.1,7.7,'rect')
        s.win(Bk,t,1.05,5.1,7.7,'rect')
    for t in [0.1, 0.3, 0.5, 0.7, 0.9]: s.win(Lf,t,1.0,5.1,7.7,'rect'); s.win(Rt,t,1.0,5.1,7.7,'rect')
    s.win(F,0.5,1.7,0.12,2.75,'door')
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.5,EAVE,mat='trim',off=0.09)  # cornice/parapet band
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat='trim',off=0.07)  # foundation/watertable
    s.band(-W2,W2,-D2,D2,4.2,4.42,mat='trim',off=0.06)  # belt course
    s.steps(F,0.5,w=2.6,top=0.55,n=4)
    s.cyl(0,0,4.4,EAVE,TOTAL-0.6,mat='trim',seg=14)  # drum
    s.cone(0,0,4.8,TOTAL-0.6,TOTAL+1.4,mat='roof',seg=14)  # dome (conical approx)
    s.box(-3.4,3.4,D2,D2+2.3,EAVE-0.7,EAVE-0.15,mat='trim')  # portico entablature/pediment base
    s.pyramid(0,D2+1.15,3.6,1.3,EAVE-0.15,EAVE+0.75,mat='trim')
    s.column(-2.7,D2+1.95,0.5,EAVE-0.7,0.19)
    s.column(-0.9,D2+1.95,0.5,EAVE-0.7,0.19)
    s.column(0.9,D2+1.95,0.5,EAVE-0.7,0.19)
    s.column(2.7,D2+1.95,0.5,EAVE-0.7,0.19)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 9.0m/total 13.0m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
