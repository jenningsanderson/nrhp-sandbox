#!/usr/bin/env python3
"""Gimeno, Patricio, House (91001902), 800 Elm St., Norman.
Evidence: Patricio Gimeno House 1927: two-story Spanish Colonial Revival stucco concrete, 52 ft east facade 50 ft deep, cross-gabled variegated mission tile roof, Spanish Baroque limestone entry quoins/palmette, diamond-paned steel casements limestone surrounds balconets, 44x6 ft uncovered porch low wall urn posts, gable-wall chimney bell-tower cap. Photos viewed.
MATCH: Score 39.8 dist 0.2m margin 22.0, 256m2 vs 52x50ft=241m2; current name Saint Anselm center. Identity confidence high. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 18.8m at 89.3deg, v depth 24.2m, front facade at +v.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="91001902"; NAME='Gimeno, Patricio, House'; GERS="69b7d1f4-bd56-42d8-8490-cf3ee5ac55ec"
ANG=89.25; EAVE=7.0; TOTAL=9.6; W=18.78; D=24.24
WALL=[0.9, 0.86, 0.78, 1]; ROOF=[0.62, 0.32, 0.22, 1]; ACCENT=[0.72, 0.68, 0.6, 1]; TEXTURE="stucco"
ANCHOR=(-97.44820655,35.20551194)
FOOTPRINTS=[{'gersId': '69b7d1f4-bd56-42d8-8490-cf3ee5ac55ec', 'version': 1, 'outline': [[-97.4481041, 35.2055836], [-97.4481759, 35.2055843], [-97.4481763, 35.2055589], [-97.448371, 35.2055609], [-97.4483721, 35.2054909], [-97.4481725, 35.2054888], [-97.4481737, 35.2054144], [-97.4481068, 35.2054137], [-97.4481041, 35.2055836]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000900000006add1bcad5c58c0064c3b90509a4140be56f8e9ae5c58c018891a96509a4140e8d5a5ebae5c58c06c7308c14f9a4140635e471cb25c58c00d6bcfd14f9a4140167ce420b25c58c014909b864d9a4140dc9db5dbae5c58c0ded8fd744d9a4140591bbee0ae5c58c05110e1044b9a414060c724c8ad5c58c03fd301ff4a9a414006add1bcad5c58c0064c3b90509a4140",-97.44820655,35.20551194)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_gable(-W2,W2,-D2,D2,EAVE,TOTAL,axis='u',over=0.4)
    # Stage 2: openings/features
    for t in (0.083, 0.25, 0.417, 0.583, 0.75, 0.917):
        if abs(t-0.5)>0.08 or 1.0>3.5: s.win(F,t,1.15,1.0,3.3,'rect')
    for t in (0.125, 0.375, 0.625, 0.875):
        s.win(Lf,t,1.0,1.0,3.3,'rect'); s.win(Rt,t,1.0,1.0,3.3,'rect')
    for t in (0.1, 0.3, 0.5, 0.7, 0.9): s.win(Bk,t,1.0,1.0,3.3,'rect')
    for t in (0.083, 0.25, 0.417, 0.583, 0.75, 0.917):
        if abs(t-0.5)>0.08 or 4.3>3.5: s.win(F,t,1.15,4.3,6.6,'rect')
    for t in (0.125, 0.375, 0.625, 0.875):
        s.win(Lf,t,1.0,4.3,6.6,'rect'); s.win(Rt,t,1.0,4.3,6.6,'rect')
    for t in (0.1, 0.3, 0.5, 0.7, 0.9): s.win(Bk,t,1.0,4.3,6.6,'rect')
    s.win(F,0.5,1.7,0.15,2.85,'door')
    # Stage 3: materials/refinement
    s.box(-W2*0.85,W2*0.85,D2+1.7,D2+2.0,0,1.0,mat='wall')
    for u in (-W2*0.85,W2*0.85): s.cyl(u,D2+1.85,0.42,1.0,1.75,mat='trim',seg=8)
    s.box(-1.3,1.3,D2,D2+0.35,0,4.6,mat='trim')
    s.chimney(-W2+0.6,0,6.4,9.8,0.9)
    s.band(-W2,W2,-D2,D2,6.7,7.0,mat='trim',off=0.12)
    s.band(-W2,W2,-D2,D2,0,0.45,mat='trim',off=0.07)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.0m/total 9.6m from nomination form, story count and photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
