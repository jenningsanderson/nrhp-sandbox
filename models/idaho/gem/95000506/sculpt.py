#!/usr/bin/env python3
"""Oregon Short Line Railway Depot (95000506), 119 N. Commercial Ave., Emmett, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche1-4).
1924 one-story combination depot approx 108x26.5ft, rectangular one bay wide by four bays long (restrooms/lounges, waiting room, ticket office, express/baggage, freight), eastern freight room 36.5x24.5ft retained from 1902 depot raised 4ft with large cross-brace sliding loading doors and bracketed boxed cornice, balloon frame shiplap on concrete, moderate-pitch hipped cedar-shingle roof, waiting-room bay outset north and south with paired glass/panel doors, five-light transom, round-arched pressed-tin hood on ornate brackets, paired 9/9 sash near entrance, sill beltcourse except freight, west double/triple 9-light casements, boxed cornice wide overhangs, two gable-end brick chimneys. Photo south facade viewed.
MATCH: Chosen named 'Thunder Mountain Line' e7417a59 point-in-footprint (true dist 0.0m recomputed), area 345.1m2, rotated long axis ~20deg matching 108ft depot; no competing candidate within 32m. Original score/distM not trusted (offset bug).
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 20deg from east,
v 90deg CCW; X(f)/Y(f) are fractions across footprint u/v bounds (rooted in outline).
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="95000506"; NAME="Oregon Short Line Railway Depot"; GERS="e7417a59-9c65-4b5b-a207-e8ab98cbab02"
ANG=20; EAVE=4.4; TOTAL=7.2
WALL=[0.88, 0.84, 0.74, 1]; ROOF=[0.36, 0.32, 0.29, 1]; ACCENT=[0.4, 0.38, 0.34, 1]; TEXTURE="clapboard"
ANCHOR=(-116.501407225,43.87639785)
FOOTPRINTS=[
 {'gersId': 'e7417a59-9c65-4b5b-a207-e8ab98cbab02', 'version': 2, 'outline': [[-116.5011866, 43.8764037], [-116.5012349, 43.8764926], [-116.5016265, 43.8763901], [-116.5015809, 43.876305], [-116.5011866, 43.8764037]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000610cf67013205dc0f4cb16ff2df0454049c78b3b14205dc0cf17d6e830f04540a51309a61a205dc0e304018d2df045401673c6e619205dc0202922c32af04540610cf67013205dc0f4cb16ff2df04540",-116.501407225,43.87639785)
T,_th=uv_transform(ANG)
_c,_s=math.cos(math.radians(ANG)),math.sin(math.radians(ANG))
_UV=[(x*_c+y*_s,-x*_s+y*_c) for x,y in PTS]
U0,U1=min(p[0] for p in _UV),max(p[0] for p in _UV)
V0,V1=min(p[1] for p in _UV),max(p[1] for p in _UV)
W,D=U1-U0,V1-V0
def X(f): return U0+f*W
def Y(f): return V0+f*D
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing/roof
    s.walls(X(0),X(1),Y(.08),Y(.92),0,EAVE)
    s.roof_hip(X(0),X(1),Y(.08),Y(.92),EAVE,6.9,7.0,over=0.65)
    s.walls(X(.30),X(.48),Y(0),Y(1),0,EAVE)
    s.walls(X(.72),X(1),Y(.04),Y(.96),1.1,4.7)
    s.roof_hip(X(.72),X(1),Y(.04),Y(.96),4.7,6.2,3.0,over=0.6)
    # Stage 2: openings / identity
    for seg in (((X(.30),Y(0)),(X(.48),Y(0))),((X(.30),Y(1)),(X(.48),Y(1)))):
        s.win(seg,.5,1.8,0.35,3.1,'door')
    for t in (.10,.20,.56,.65):
        s.win(((X(0),Y(.08)),(X(1),Y(.08))),t,1.25,1.5,3.6)
        s.win(((X(0),Y(.92)),(X(1),Y(.92))),t,1.25,1.5,3.6)
    for t in (.30,.55,.80):
        s.win(((X(0),Y(.08)),(X(0),Y(.92))),t,1.1,1.5,3.5)
    s.win(((X(.72),Y(.04)),(X(1),Y(.04))),.5,3.0,1.35,4.1,'door')
    s.win(((X(.72),Y(.96)),(X(1),Y(.96))),.5,3.0,1.35,4.1,'door')
    s.win(((X(1),Y(.04)),(X(1),Y(.96))),.5,2.6,1.35,4.0,'door')
    # Stage 3: materials refinement / features (candidate)
    s.band(X(0),X(.72),Y(.08),Y(.92),1.35,1.55,mat='trim',off=0.07)
    s.brackets(((X(0),Y(.05)),(X(1),Y(.05))),4.35,n=16)
    s.brackets(((X(0),Y(.95)),(X(1),Y(.95))),4.35,n=16)
    s.chimney(X(.06),Y(.5),6.2,TOTAL+0.3,0.8)
    s.chimney(X(.94),Y(.5),5.8,7.3,0.8)
    s.box(X(.33),X(.45),Y(-.03),Y(0),3.25,3.75,mat='trim')
    s.box(X(.33),X(.45),Y(1),Y(1.03),3.25,3.75,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.4m/total 7.2m from nomination form, stated dimensions and photo proportion; Overture height not used as authority.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
