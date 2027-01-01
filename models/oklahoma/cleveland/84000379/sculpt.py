#!/usr/bin/env python3
"""Moore Public School Building (84000379), NW First and Broadway, Moore.
Evidence: Moore Public School 1928: two-story T-shaped brick Gothic entry stone ornament, east front 133 ft N-S 57 ft deep, auditorium shaft 70 ft west 76 ft wide, 1938/1941 classroom extensions matching brick/stone, metal sash banks of three, flat tar roof brick smokestack. Photos viewed.
MATCH: Score 103.0 point-in+name margin 101.9, 1523m2 T-plan. Identity confidence high. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 39.0m at 179.9deg, v depth 61.2m, front facade at +v.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="84000379"; NAME='Moore Public School Building'; GERS="88f0fbd8-87a2-409e-add8-0d9cd77105df"
ANG=179.89; EAVE=8.2; TOTAL=10.2; W=39.02; D=61.20
WALL=[0.52, 0.26, 0.2, 1]; ROOF=[0.38, 0.36, 0.34, 1]; ACCENT=[0.72, 0.68, 0.6, 1]; TEXTURE="brick"
ANCHOR=(-97.48718519,35.33990889)
FOOTPRINTS=[{'gersId': '88f0fbd8-87a2-409e-add8-0d9cd77105df', 'version': 2, 'outline': [[-97.486962, 35.3396299], [-97.4869607, 35.3401835], [-97.4871551, 35.3401838], [-97.4871557, 35.339975], [-97.4872229, 35.3399752], [-97.4872228, 35.340015], [-97.4873908, 35.3400152], [-97.4873913, 35.3398046], [-97.4872243, 35.3398044], [-97.4872242, 35.339845], [-97.487156, 35.3398449], [-97.4871565, 35.3396302], [-97.486962, 35.3396299]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d0000004419aa622a5f58c0339f18fe78ab4140fc3b365d2a5f58c0c59107228bab414018a5958c2d5f58c083d08b248bab4140d7e3198f2d5f58c0933a014d84ab41403057f5a82e5f58c0bcb9ae4e84ab414065f789a82e5f58c021938c9c85ab4140c3972e69315f58c04b123a9e85ab4140b776476b315f58c0e30396b77eab41404194d4ae2e5f58c0b984e8b57eab4140773469ae2e5f58c0c45a7c0a80ab414036035c902d5f58c0309ba50980ab41402ae274922d5f58c0f2dd9c0079ab41404419aa622a5f58c0339f18fe78ab4140",-97.48718519,35.33990889)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.box(-W2-0.15,W2+0.15,-D2-0.15,D2+0.15,EAVE,TOTAL,mat='roof')
    s.band(-W2,W2,-D2,D2,EAVE-0.25,EAVE+0.25,mat='wall',off=0.09)
    s.box(-3.2,3.2,D2-0.5,D2+1.3,0,10.0,mat='wall')
    # Stage 2: openings/features
    for t in (0.056, 0.167, 0.278, 0.389, 0.5, 0.611, 0.722, 0.833, 0.944):
        if abs(t-0.5)>0.08 or 1.1>3.5: s.win(F,t,0.95,1.1,3.7,'rect')
    for t in (0.083, 0.25, 0.417, 0.583, 0.75, 0.917):
        s.win(Lf,t,1.0,1.1,3.7,'rect'); s.win(Rt,t,1.0,1.1,3.7,'rect')
    for t in (0.062, 0.188, 0.312, 0.438, 0.562, 0.688, 0.812, 0.938): s.win(Bk,t,1.0,1.1,3.7,'rect')
    for t in (0.056, 0.167, 0.278, 0.389, 0.5, 0.611, 0.722, 0.833, 0.944):
        if abs(t-0.5)>0.08 or 4.9>3.5: s.win(F,t,0.95,4.9,7.5,'rect')
    for t in (0.083, 0.25, 0.417, 0.583, 0.75, 0.917):
        s.win(Lf,t,1.0,4.9,7.5,'rect'); s.win(Rt,t,1.0,4.9,7.5,'rect')
    for t in (0.062, 0.188, 0.312, 0.438, 0.562, 0.688, 0.812, 0.938): s.win(Bk,t,1.0,4.9,7.5,'rect')
    s.win(F,0.5,1.7,0.15,2.85,'door')
    # Stage 3: materials/refinement
    s.win(F,0.5,2.6,0.2,4.6,'gothic')
    s.chimney(-W2*0.6,-D2*0.5,7.5,12.0,1.1)
    s.band(-W2,W2,-D2,D2,7.75,8.2,mat='trim',off=0.12)
    s.column(0,D2+0.4,10.0,12.2,0.07)
    s.band(-W2,W2,-D2,D2,0,0.45,mat='trim',off=0.07)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.2m/total 10.2m from nomination form, story count and photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
