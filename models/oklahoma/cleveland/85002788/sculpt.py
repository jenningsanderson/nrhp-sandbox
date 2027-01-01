#!/usr/bin/env python3
"""Moore-Lindsay House (85002788), 508 N. Peters, Norman.
Evidence: Moore-Lindsay House 1899 Queen Anne: two-story half-basement/attic ~35x60 ft wood frame clapboard/shingles painted yellow, gabled cedar-shingle roof iron cresting, wraparound porch seven Tuscan columns spindle railing, turret 15/1 windows diagonal muntins, porthole red glass, three dormers two chimneys. Photos viewed.
MATCH: Named candidate 184m2 dist 2.6m score 56.8 vs 35x60ft=195m2; 227m2 neighbour rejected. Identity confidence high. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 16.9m at 24.7deg, v depth 11.9m, front facade at +v.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="85002788"; NAME='Moore-Lindsay House'; GERS="4a13daa9-6ea6-4f5f-ace2-f9cc1e441488"
ANG=24.65; EAVE=7.0; TOTAL=10.0; W=16.91; D=11.89
WALL=[0.88, 0.78, 0.45, 1]; ROOF=[0.38, 0.36, 0.34, 1]; ACCENT=[0.92, 0.9, 0.85, 1]; TEXTURE="clapboard"
ANCHOR=(-97.44470025,35.22548310)
FOOTPRINTS=[{'gersId': '4a13daa9-6ea6-4f5f-ace2-f9cc1e441488', 'version': 2, 'outline': [[-97.444612, 35.2255022], [-97.4446587, 35.2255772], [-97.4448237, 35.2255149], [-97.444775, 35.2254314], [-97.4447371, 35.2254443], [-97.4447286, 35.2254354], [-97.4446281, 35.2254704], [-97.4446388, 35.225489], [-97.444612, 35.2255022]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000900000030dae385745c58c089168f41dd9c41407198c349755c58c0935cb4b6df9c414016ffd2fd775c58c05f2118acdd9c414005c58f31775c58c0e93ea5efda9c414058f49892765c58c0e9c8db5bdb9c41402326f26e765c58c02b2e3311db9c41407d186bc9745c58c0a71bcd36dc9c414018224cf6745c58c0cb4dd4d2dc9c414030dae385745c58c089168f41dd9c4140",-97.44470025,35.22548310)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_gable(-W2,W2,-D2,D2,EAVE,TOTAL,axis='u',over=0.4)
    s.cyl(W2-1.8,D2-1.8,2.0,0,7.8,mat='wall',seg=12)
    s.cone(W2-1.8,D2-1.8,2.4,7.8,10.6,mat='roof',seg=12)
    # Stage 2: openings/features
    for t in (0.125, 0.375, 0.625, 0.875):
        if abs(t-0.5)>0.08 or 1.0>3.5: s.win(F,t,1.15,1.0,3.4,'rect')
    for t in (0.125, 0.375, 0.625, 0.875):
        s.win(Lf,t,1.0,1.0,3.4,'rect'); s.win(Rt,t,1.0,1.0,3.4,'rect')
    for t in (0.167, 0.5, 0.833): s.win(Bk,t,1.0,1.0,3.4,'rect')
    for t in (0.125, 0.375, 0.625, 0.875):
        if abs(t-0.5)>0.08 or 4.4>3.5: s.win(F,t,1.15,4.4,6.6,'rect')
    for t in (0.125, 0.375, 0.625, 0.875):
        s.win(Lf,t,1.0,4.4,6.6,'rect'); s.win(Rt,t,1.0,4.4,6.6,'rect')
    for t in (0.167, 0.5, 0.833): s.win(Bk,t,1.0,4.4,6.6,'rect')
    s.win(F,0.5,1.7,0.15,2.85,'door')
    # Stage 3: materials/refinement
    for u in (-W2+0.7,-W2*0.45,0,W2*0.35): s.column(u,D2+1.8,0.6,3.7,0.14)
    s.box(-W2,W2*0.7,D2,D2+2.0,3.7,3.95,mat='roof')
    s.rail(((-W2,D2+1.9),(W2*0.7,D2+1.9)),0.65,1.55,n=14)
    s.dormer(-W2*0.45,D2-1.4,'N',5.2,w=1.2,h=1.5)
    s.dormer(W2*0.25,D2-1.4,'N',5.2,w=1.2,h=1.5)
    s.chimney(-2.5,0,7.6,9.8,0.65); s.chimney(2.8,-D2*0.4,7.6,9.8,0.65)
    s.win(F,0.38,0.65,1.9,2.6,'disc')
    s.band(-W2,W2,-D2,D2,0,0.45,mat='trim',off=0.07)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.0m/total 10.0m from nomination form, story count and photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
