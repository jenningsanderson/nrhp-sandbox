#!/usr/bin/env python3
"""St. Mark United Presbyterian Church (80000899), 225 Main St., Elbert.
Evidence (text+photos): 1.5-story clapboard church wood foundation, high gable roof, straddle-ridge brick chimney, projecting east tower/spire with 4-sided cupola forming narthex, stained-glass lancets. Photo1 viewed: white church steep spire.
MATCH: candidate#0 score24.9 dist15.1m area215m2 name=None evidence=['dist 15.1m']; problem: assumptive nearest 15.1m; footprint larger than nave+tower. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 18m at 16.1deg, v depth 10m, front facade at +v (street side inference where not documented).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='80000899'; NAME='St. Mark United Presbyterian Church'; GERS='a811492e-afee-44b5-8966-9a80378a5051'
ANG=16.1; EAVE=4.6; TOTAL=8.8; W=18; D=10
WALL=[0.92, 0.9, 0.85, 1]; ROOF=[0.25, 0.23, 0.22, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='wood'
ANCHOR=(-104.537738475, 39.22053495)
FOOTPRINTS=[{"gersId":'a811492e-afee-44b5-8966-9a80378a5051',"version":2,"outline":[[-104.5378156, 39.2206244], [-104.5378177, 39.2204484], [-104.5377076, 39.2204476], [-104.5376521, 39.2204472], [-104.537651, 39.2205317], [-104.5377247, 39.2205322], [-104.5377235, 39.2206237], [-104.5378156, 39.2206244]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000008000000d5511f926b225ac08d599b6b3d9c4340702dee9a6b225ac04f3a36a7379c4340e23323cd69225ac0a83d80a0379c43400c885ae468225ac0553f259d379c4340596abddf68225ac09b9dfb613a9c43401730dc146a225ac0835b2d663a9c43409ab2d30f6a225ac07b1cbc653d9c4340d5511f926b225ac08d599b6b3d9c4340',-104.537738475,39.22053495)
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
        if not (t==0.5 and 0==0): s.win(F,t,1.35,0.9,3.38,'gothic')
        s.win(Bk,t,1.05,0.9,3.38,'gothic')
    for t in [0.25, 0.75]: s.win(Lf,t,1.0,0.9,3.38,'gothic'); s.win(Rt,t,1.0,0.9,3.38,'gothic')
    s.win(F,0.5,1.7,0.12,2.75,'door')
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.5,EAVE,mat='trim',off=0.09)  # cornice/parapet band
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat='trim',off=0.07)  # foundation/watertable
    s.steps(F,0.5,w=2.6,top=0.55,n=4)
    s.chimney(5.0,0,EAVE-0.4,TOTAL+0.9,0.85)
    s.box(W2-3.4,W2-0.2,D2-3.4,D2+0.4,0,10.4,mat='wall')  # tower
    s.pyramid(W2-1.8,D2-1.5,1.9,1.9,10.4,12.0,mat='roof')
    s.win(F,0.92,0.8,8.6,10.0,'gothic')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.6m/total 8.8m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
