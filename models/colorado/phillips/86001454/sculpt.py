#!/usr/bin/env python3
"""First National Bank of Haxtun (86001454), 145 S. Colorado Ave., Haxtun.
Evidence (text+photos): 1917 1-story red brick Neo-Classical bank white marble trim, flat roof parapet marble coping denticulated entablature, paired marble pilasters central bay, tripartite windows transoms, pedimented entrance. Photo1 viewed. Shared merged block with Shirley Hotel.
MATCH: candidate#0 score90.0 dist0.0m area2528m2 name=None evidence=['point-in-footprint', 'dist 0.0m']; problem: shared/merged block footprint 2528m2 with 02000263; modelled bank portion offset south. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 20m at 93.3deg, v depth 14m, front facade at +v (street side inference where not documented).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='86001454'; NAME='First National Bank of Haxtun'; GERS='a6f50944-ed25-428e-a155-950ad1437764'
ANG=93.3; EAVE=5.6; TOTAL=6.4; W=20; D=14
WALL=[0.55, 0.28, 0.21, 1]; ROOF=[0.45, 0.42, 0.4, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='brick/marble'
ANCHOR=(-102.62898009444444, 40.64184558888889)
FOOTPRINTS=[{"gersId":'a6f50944-ed25-428e-a155-950ad1437764',"version":1,"outline":[[-102.628894, 40.6414544], [-102.6286926, 40.6414537], [-102.6286897, 40.6422891], [-102.6291034, 40.6422905], [-102.6291037, 40.6422129], [-102.6289263, 40.6422123], [-102.6289266, 40.6421426], [-102.6289272, 40.6419535], [-102.6290453, 40.6419539], [-102.6290456, 40.6418852], [-102.6292351, 40.6418859], [-102.6292356, 40.641745], [-102.6290744, 40.6417444], [-102.6290746, 40.6416723], [-102.6289399, 40.6416718], [-102.6289402, 40.6415994], [-102.6288935, 40.6415993], [-102.628894, 40.6414544]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000012000000a4a99ecc3fa859c00af0822d1b5244402e0fe37f3ca859c0f8b2a3271b5244404035b9733ca859c0e4897b87365244405b33e83a43a859c008043a9336524440ba522a3c43a859c0df484508345244400986185440a859c062cb3c033452444068a55a5540a859c0282f8dba3152444027e4de5740a859c0c00644882b524440f6cc374742a859c013059f8b2b52444055ec794842a859c0a9e4524b29524440b3ff4b6345a859c0bb21325129524440a7de646545a859c08eaf3db3245244400db045c142a859c0113235ae24524440a26f1cc242a859c0e39f6351225244409269238d40a859c0fae1314d22524440f188658e40a859c00d11dced1f524440b0ca85ca3fa859c0795105ed1f524440a4a99ecc3fa859c00af0822d1b524440',-102.62898009444444,40.64184558888889)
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
        if not (t==0.5 and 0==0): s.win(F,t,1.35,0.9,4.0,'rect')
        s.win(Bk,t,1.05,0.9,4.0,'rect')
    for t in [0.167, 0.5, 0.833]: s.win(Lf,t,1.0,0.9,4.0,'rect'); s.win(Rt,t,1.0,0.9,4.0,'rect')
    s.win(F,0.5,1.7,0.12,2.75,'door')
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.5,EAVE,mat='trim',off=0.09)  # cornice/parapet band
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat='trim',off=0.07)  # foundation/watertable
    s.steps(F,0.5,w=2.6,top=0.55,n=4)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.6m/total 6.4m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
