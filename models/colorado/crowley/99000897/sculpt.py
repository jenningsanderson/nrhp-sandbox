#!/usr/bin/env python3
"""Crowley School (99000897), 301 Main St., Crowley.
Evidence (text+photos): 1-story+raised basement red brick school 42x64ft, truncated hip asphalt roof, dentilled boxed cornice, trios round-arch windows, ornate wood-shingled cupola over front entry, central projecting entrance bay, concrete stairs curved brick sidewalls, white wood trim. Photo1 viewed.
MATCH: candidate#0 score90.0 dist0.0m area283m2 name=The Heritage Center evidence=['point-in-footprint', 'dist 0.0m']; problem: none. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 20.0m at 179.9deg, v depth 14.1m, front facade at +v (street side inference where not documented).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='99000897'; NAME='Crowley School'; GERS='5b70223d-e51c-4f4a-82a4-c472f8aa18c6'
ANG=179.9; EAVE=5.2; TOTAL=7.6; W=20.0; D=14.1
WALL=[0.55, 0.25, 0.2, 1]; ROOF=[0.35, 0.3, 0.28, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='brick'
ANCHOR=(-103.85336582, 38.194737020000005)
FOOTPRINTS=[{"gersId":'5b70223d-e51c-4f4a-82a4-c472f8aa18c6',"version":1,"outline":[[-103.8532741, 38.1947877], [-103.853503, 38.1947881], [-103.8535034, 38.194661], [-103.8532745, 38.1946606], [-103.8532741, 38.1947877]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000050000008681f80a9cf659c0df94a8cdee1843406d020ccb9ff659c0329303d1ee1843409681b9cc9ff659c04167d2a6ea184340b000a60c9cf659c0ed6877a3ea1843408681f80a9cf659c0df94a8cdee184340',-103.85336582,38.194737020000005)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_hip(-W2,W2,-D2,D2,EAVE,TOTAL,3.9,over=0.45)
    # Stage 2: openings/features
    for t in [0.1, 0.3, 0.5, 0.7, 0.9]:
        if not (t==0.5 and 0==0): s.win(F,t,1.15,0.9,3.75,'arch')
        s.win(Bk,t,1.05,0.9,3.75,'arch')
    for t in [0.167, 0.5, 0.833]: s.win(Lf,t,1.0,0.9,3.75,'arch'); s.win(Rt,t,1.0,0.9,3.75,'arch')
    s.win(F,0.5,1.7,0.12,2.75,'door')
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.5,EAVE,mat='trim',off=0.09)  # cornice/parapet band
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat='trim',off=0.07)  # foundation/watertable
    s.steps(F,0.5,w=2.6,top=0.55,n=4)
    s.chimney(5.6,0,EAVE-0.4,TOTAL+0.9,0.85)
    s.box(-1.6,1.6,D2-2.6,D2-0.2,EAVE,TOTAL+1.2,mat='trim')  # cupola base
    s.pyramid(0,D2-1.4,1.9,1.5,TOTAL+1.2,TOTAL+2.6,mat='roof')
    s.win(F,0.5,1.0,EAVE+0.4,TOTAL+0.9,'arch')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.2m/total 7.6m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
