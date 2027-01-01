#!/usr/bin/env python3
"""United States Post Office Watonga (09000213), 121 N. Noble Ave., Watonga.
Evidence: 1930s Colonial Revival brick post office, asphalt roof; symmetrical east front, keyed round-arch fanlight over double doors with sidelights/transom, steps with lampposts/planters, 6/6 windows, half-story windows; interior mural photo 1, exterior in Photos PDF.
MATCH: chosen GERS b8e70412-ddba-4574-a72a-7f2254b0c706 v1, score 29.7, dist 10.3m, area 181.1m2, sources ['OpenStreetMap']. identity_held: nearest footprint 10.3m, score<34, assumptive match; awaiting judge.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u=19.3m at -3.2deg, v=9.4m (PCA bbox scaled to footprint area), front=long face.
Explicit per-building specification from evidence above; no procedural generator."""
import math, sys
from pathlib import Path
REF="09000213"; NAME='United States Post Office Watonga'; GERS="b8e70412-ddba-4574-a72a-7f2254b0c706"
ANG=-3.2; EAVE=4.6; TOTAL=7.0; W=19.3; D=9.4
WALL=[0.48, 0.26, 0.2, 1]; ROOF=[0.25, 0.25, 0.27, 1]; ACCENT=[0.85, 0.82, 0.75, 1]; TEXTURE="brick"
ANCHOR=(-98.41333586,35.84561328)
FOOTPRINTS=[{'gersId': 'b8e70412-ddba-4574-a72a-7f2254b0c706', 'version': 1, 'outline': [[-98.4132427, 35.845658], [-98.4134642, 35.8456611], [-98.4134665, 35.8455787], [-98.4132623, 35.8455758], [-98.4132436, 35.8455928], [-98.4132427, 35.845658]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000006000000e3738291729a58c0e6cc76853eec414047448c32769a58c0ecff779f3eec414076df313c769a58c0db583fec3bec4140ddcab7e3729a58c0ffa4ebd33bec414001d24895729a58c0d5dd86623cec4140e3738291729a58c0e6cc76853eec4140",-98.41333586,35.84561328)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # STAGE1 massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_gable(-W2,W2,-D2,D2,EAVE,TOTAL,axis='u',over=0.35)
    s.band(-W2,W2,-D2,D2,0,0.55,mat='trim',off=0.06)
    # STAGE2 openings
    for t in [0.167, 0.333, 0.5, 0.667, 0.833]: s.win(F,t,1.05,1.0,4.1)
    for t in [0.25, 0.5, 0.75]: s.win(Lf,t,0.95,1.0,4.1); s.win(Rt,t,0.95,1.0,4.1)
    for t in [0.2, 0.4, 0.6, 0.8]: s.win(Bk,t,0.95,1.0,4.1)
    # STAGE3 features/materials
    s.win(F,0.5,1.8,0.3,3.4,'door'); s.box(-1.6,1.6,D2,D2+0.5,3.5,3.75,mat='trim'); s.steps(F,0.5,w=3.0,top=0.45,n=3); s.column(-2.2,D2+0.8,0,2.6,0.06,mat='accent'); s.column(2.2,D2+0.8,0,2.6,0.06,mat='accent')
    s.band(-W2,W2,-D2,D2,EAVE-0.42,EAVE,mat='trim',off=0.07)
    # STAGE5 fix (judge largest discrepancy)
    s.win(F,0.5,2.4,3.35,4.45,'arch'); [s.win(F,t,0.5,0.3,3.0) for t in (0.435,0.565)]
    [s.box(x-0.55,x+0.55,D2+0.55,D2+1.35,0,0.65,mat='trim') for x in (-3.1,3.1)]
    [s.column(x,D2+1.15,0,3.0,0.09,mat='accent') for x in (-2.2,2.2)]; [s.box(x-0.18,x+0.18,D2+0.97,D2+1.33,3.0,3.45,mat='accent') for x in (-2.2,2.2)]
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.6m/total 7.0m from documented storeys + photo proportion; Overture height None noted not relied on.",photo_credit="NRHP nomination Photos PDF / cited summary")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
