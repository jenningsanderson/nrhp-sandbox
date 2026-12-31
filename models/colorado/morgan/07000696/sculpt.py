#!/usr/bin/env python3
"""Rankin Presbyterian Church (07000696), 420 Clayton St., Brush.
Evidence (text+photos): Red brick church irregular approx 75x50ft, steep cross-gable grey asphalt roof, 2-story square bell tower crenellated sandstone coping lancets, Tudor-arch stained glass, gabled entry porch stickwork. Photo1 viewed. Footprint includes additions.
MATCH: candidate#0 score37.7 dist2.3m area617m2 name=None evidence=['dist 2.3m']; problem: oversize footprint 617m2 vs text 348m2, additions merged. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 22.9m at 40.3deg, v depth 15.2m, front facade at +v (street side inference where not documented).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='07000696'; NAME='Rankin Presbyterian Church'; GERS='0f52048f-ce10-4f12-ad4e-c1cfd6b62fa4'
ANG=40.3; EAVE=7.8; TOTAL=11.8; W=22.9; D=15.2
WALL=[0.52, 0.25, 0.19, 1]; ROOF=[0.4, 0.4, 0.42, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='brick'
ANCHOR=(-103.62363716153847, 40.2581511)
FOOTPRINTS=[{"gersId":'0f52048f-ce10-4f12-ad4e-c1cfd6b62fa4',"version":4,"outline":[[-103.623735, 40.2581291], [-103.6238449, 40.2581279], [-103.6238423, 40.2579847], [-103.6236332, 40.2579869], [-103.6236356, 40.2581219], [-103.623523, 40.2581231], [-103.6235237, 40.258162], [-103.6234539, 40.2581628], [-103.6234555, 40.2582467], [-103.6235815, 40.2582453], [-103.623582, 40.2582732], [-103.6237375, 40.2582716], [-103.623735, 40.2581291]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000d000000b7973446ebe759c0ad52d55f0a214440b0d12813ede759c0b357c4550a21444022174108ede759c027af84a405214440caac399be9e759c0f125f9b605214440c4a74aa5e9e759c0d1706f230a214440725303cde7e759c0cb6b802d0a214440fbf1f2cfe7e759c0f488d1730b21444013c42fabe6e759c09b85877a0b214440bac0e5b1e6e759c06466553a0e214440003961c2e8e759c040ec962e0e214440f4177ac4e8e759c075b7a1180f2144407cf2b050ebe759c028be350b0f214440b7973446ebe759c0ad52d55f0a214440',-103.62363716153847,40.2581511)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_gable(-W2,W2,-D2,D2,EAVE,TOTAL,axis='u',over=0.4)
    # Stage 2: openings/features
    for t in [0.167, 0.5, 0.833]:
        if not (t==0.5 and 0==0): s.win(F,t,1.35,0.9,5.36,'gothic')
        s.win(Bk,t,1.05,0.9,5.36,'gothic')
    for t in [0.167, 0.5, 0.833]: s.win(Lf,t,1.0,0.9,5.36,'gothic'); s.win(Rt,t,1.0,0.9,5.36,'gothic')
    s.win(F,0.5,1.7,0.12,2.75,'door')
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.5,EAVE,mat='trim',off=0.09)  # cornice/parapet band
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat='trim',off=0.07)  # foundation/watertable
    s.steps(F,0.5,w=2.6,top=0.55,n=4)
    s.box(W2-3.4,W2-0.2,D2-3.4,D2+0.4,0,12.4,mat='wall')  # tower
    s.pyramid(W2-1.8,D2-1.5,1.9,1.9,12.4,14.0,mat='roof')
    s.win(F,0.92,0.8,10.6,12.0,'gothic')
    s.box(-W2,W2,D2,D2+2.1,2.95,3.18,mat='roof')  # porch roof
    s.box(-W2,W2,D2,D2+2.1,0.28,0.5,mat='trim')  # porch deck
    s.column(-9.5,D2+1.85,0.5,2.95,0.12)
    s.column(-5.7,D2+1.85,0.5,2.95,0.12)
    s.column(-1.9,D2+1.85,0.5,2.95,0.12)
    s.column(1.9,D2+1.85,0.5,2.95,0.12)
    s.column(5.7,D2+1.85,0.5,2.95,0.12)
    s.column(9.5,D2+1.85,0.5,2.95,0.12)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.8m/total 11.8m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
