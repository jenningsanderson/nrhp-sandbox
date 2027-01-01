#!/usr/bin/env python3
"""Winegar Building (86001123), 494--498 Fourteenth St., Burlington.
Evidence (text-only (photos not digitized)): Classical Revival 2-story light brick commercial, classical cornice pilasters Ionic capitals, central parapet pediment, stone belt course, flat-head double-hung windows stone lintels/keystones, 1920 1-story portico balustrade+enclosed porch. Photos not digitized (PNG placeholder).
MATCH: candidate#0 score35.9 dist4.1m area506m2 name=None evidence=['dist 4.1m']; problem: none. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 33.1m at 0.2deg, v depth 15.3m, front facade at +v (street side inference where not documented).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='86001123'; NAME='Winegar Building'; GERS='174c8e98-d239-468e-8d98-d7ed62962447'
ANG=0.2; EAVE=7.8; TOTAL=8.8; W=33.1; D=15.3
WALL=[0.78, 0.62, 0.45, 1]; ROOF=[0.45, 0.42, 0.4, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='brick'
ANCHOR=(-102.26767219999999, 39.3056378)
FOOTPRINTS=[{"gersId":'174c8e98-d239-468e-8d98-d7ed62962447',"version":4,"outline":[[-102.267519, 39.305583], [-102.267519, 39.305721], [-102.267902, 39.30572], [-102.267902, 39.305582], [-102.267519, 39.305583]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000005000000c00303081f9159c0569bff571da74340c00303081f9159c0a759a0dd21a743401d226e4e259159c0d7dd3cd521a743401d226e4e259159c0861f9c4f1da74340c00303081f9159c0569bff571da74340',-102.26767219999999,39.3056378)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.box(-W2,W2,-D2,D2,EAVE,TOTAL,mat='roof')  # flat roof/parapet
    # Stage 2: openings/features
    for t in [0.083, 0.25, 0.417, 0.583, 0.75, 0.917]:
        if not (t==0.5 and 0==0): s.win(F,t,1.15,0.9,3.13,'rect')
        s.win(Bk,t,1.05,0.9,3.13,'rect')
    for t in [0.167, 0.5, 0.833]: s.win(Lf,t,1.0,0.9,3.13,'rect'); s.win(Rt,t,1.0,0.9,3.13,'rect')
    for t in [0.083, 0.25, 0.417, 0.583, 0.75, 0.917]:
        if not (t==0.5 and 1==0): s.win(F,t,1.15,4.5,6.73,'rect')
        s.win(Bk,t,1.05,4.5,6.73,'rect')
    for t in [0.167, 0.5, 0.833]: s.win(Lf,t,1.0,4.5,6.73,'rect'); s.win(Rt,t,1.0,4.5,6.73,'rect')
    s.win(F,0.5,1.7,0.12,2.75,'door')
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.5,EAVE,mat='trim',off=0.09)  # cornice/parapet band
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat='trim',off=0.07)  # foundation/watertable
    s.band(-W2,W2,-D2,D2,3.6,3.82,mat='trim',off=0.06)  # belt course
    s.box(-3.4,3.4,D2,D2+2.3,EAVE-0.7,EAVE-0.15,mat='trim')  # portico entablature/pediment base
    s.pyramid(0,D2+1.15,3.6,1.3,EAVE-0.15,EAVE+0.75,mat='trim')
    s.column(-2.7,D2+1.95,0.5,EAVE-0.7,0.19)
    s.column(-0.9,D2+1.95,0.5,EAVE-0.7,0.19)
    s.column(0.9,D2+1.95,0.5,EAVE-0.7,0.19)
    s.column(2.7,D2+1.95,0.5,EAVE-0.7,0.19)
    s.rail(((-3.4,D2+1.9),(3.4,D2+1.9)),3.35,4.25,n=14)  # balcony rail
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.8m/total 8.8m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
