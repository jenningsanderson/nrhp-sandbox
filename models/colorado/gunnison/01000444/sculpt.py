#!/usr/bin/env python3
"""Sculpt Crested Butte Denver and Rio Grande Railroad Depot (01000444), 716 Elk Ave., Crested Butte.
Evidence (text+photos): There is a central red brick chimney with a corbelled cap, and the roof has wood shingle roofing. At the apex of each of the four gable faces is a pediment ornamented with a sunburst motif decoration in the tympanum; there are louvered vents on the north and south gables. Paired two-over-two-light double-hung sash windows are placed immediately beneath the thick horizontal molding at the base of the sunburst on the north, east, and west gables, while two small, two-light windows are on the south gable. The north gable face beneath the molding is ornamented with fishscale shingles, while the east, west, and south faces have coursed square shingles. The gable face flares outward above the first story on the north gable end, and a course of molding divides the upper and lower stories. The first story has horizontal siding on the upper walls to sill level, and vertical board siding on the lower walls from sill level to the foundation.
MATCH: score 34.1 dist 5.9m area 381m2 margin 18.8; chosen GERS ad055cfe-afed-42d8-95f2-1135e21312cb v2. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 32.8m at 90.0deg, v depth 11.6m, front facade at +v (street side inference where not documented).
Form: 1-story gable roof, wood; depot, cross gable, wide eaves. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='01000444'; NAME='Crested Butte Denver and Rio Grande Railroad Depot'; GERS='ad055cfe-afed-42d8-95f2-1135e21312cb'
ANG=90.0; EAVE=4.1; TOTAL=8.0; W=32.8; D=11.6
WALL=[0.85, 0.8, 0.7, 1]; ROOF=[0.32, 0.3, 0.3, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='wood'
ANCHOR=(-106.97856158125,38.86945533125)
FOOTPRINTS=[{"gersId":'ad055cfe-afed-42d8-95f2-1135e21312cb',"version":2,"outline":[[-106.9785007, 38.8696509], [-106.978651, 38.8696515], [-106.9786517, 38.8695473], [-106.9786247, 38.8695472], [-106.9786263, 38.8693133], [-106.9785555, 38.869313], [-106.9785551, 38.8693646], [-106.9784995, 38.8693643], [-106.9784991, 38.8694179], [-106.9785548, 38.8694182], [-106.9785547, 38.8694325], [-106.978567, 38.8694326], [-106.9785668, 38.869453], [-106.9785382, 38.8694529], [-106.9785382, 38.8694631], [-106.978502, 38.869463], [-106.9785007, 38.8696509]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000110000003d6766c19fbe5ac0ef377fb8506f4340a7cccd37a2be5ac06cb587bd506f4340306bbd3aa2be5ac09de96f534d6f4340b3637ec9a1be5ac0082a99524d6f43405a6034d0a1be5ac02abd80a8456f43408a743fa7a0be5ac06b7efca5456f434060f591a5a0be5ac06aa6d656476f4340c0e95dbc9fbe5ac0ac675254476f4340966ab0ba9fbe5ac04c87f315496f434001d64fa4a0be5ac00ac67718496f43403776e4a3a0be5ac02eca6c90496f4340787c7bd7a0be5ac0c3894391496f4340e3bca4d6a0be5ac05d34643c4a6f4340c0b8af5ea0be5ac0c8748d3b4a6f4340c0b8af5ea0be5ac015ca1d914a6f43408544dac69fbe5ac0810a47904a6f43403d6766c19fbe5ac0ef377fb8506f4340',-106.97856158125,38.86945533125)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_gable(-W2,W2,-D2,D2,EAVE,TOTAL,axis='u',over=0.45)
    # Stage 2: openings/features
    s.win(F,0.056,1.05,0.9,2.8,'arch')
    s.win(Bk,0.056,1.0,0.9,2.8,'arch')
    s.win(F,0.167,1.05,0.9,2.8,'arch')
    s.win(Bk,0.167,1.0,0.9,2.8,'arch')
    s.win(F,0.278,1.05,0.9,2.8,'arch')
    s.win(Bk,0.278,1.0,0.9,2.8,'arch')
    s.win(F,0.389,1.05,0.9,2.8,'arch')
    s.win(Bk,0.389,1.0,0.9,2.8,'arch')
    s.win(F,0.5,1.5,0.12,2.75,'door')
    s.win(Bk,0.5,1.0,0.9,2.8,'arch')
    s.win(F,0.611,1.05,0.9,2.8,'arch')
    s.win(Bk,0.611,1.0,0.9,2.8,'arch')
    s.win(F,0.722,1.05,0.9,2.8,'arch')
    s.win(Bk,0.722,1.0,0.9,2.8,'arch')
    s.win(F,0.833,1.05,0.9,2.8,'arch')
    s.win(Bk,0.833,1.0,0.9,2.8,'arch')
    s.win(F,0.944,1.05,0.9,2.8,'arch')
    s.win(Bk,0.944,1.0,0.9,2.8,'arch')
    s.win(Lf,0.167,1.0,0.9,2.8,'arch'); s.win(Rt,0.167,1.0,0.9,2.8,'arch')
    s.win(Lf,0.5,1.0,0.9,2.8,'arch'); s.win(Rt,0.5,1.0,0.9,2.8,'arch')
    s.win(Lf,0.833,1.0,0.9,2.8,'arch'); s.win(Rt,0.833,1.0,0.9,2.8,'arch')
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.45,EAVE,mat='trim',off=0.09)  # cornice/eave band
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat='trim',off=0.07)  # foundation/watertable
    s.chimney(9.2,0,EAVE-0.4,TOTAL+0.55,0.75)
    s.steps(F,0.5,w=2.3,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.1m/total 8.0m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
