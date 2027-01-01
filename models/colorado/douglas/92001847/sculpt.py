#!/usr/bin/env python3
"""Sculpt Hammar, Benjamin, House (92001847), 203 Cantril St., Castle Rock.
Evidence (text+photos): 1887 of native Douglas County Rhyolite stone, the house follows a an irregular plan. The rectangular stone section has a high-pitched side gable roof with a small front gable on the center of the principal south facade. On the second story in the center of the front gable is a glazed and paneled wooden door which opens onto a wooden porch with a balustrade of square posts and railings. The porch, which has a frieze of flat, cut-out boards, covers the main entrance to the house, a recessed panel door with one light and a transom. A photograph and a drawing indicate that the porch was installed after 1889 and before 1900. The windows of the symmetrically arranged three bay south facade are four over four double hung wood sash with heavy, dressed stone sills.
MATCH: score 90.0 dist 0.0m area 159m2 margin 61.9; chosen GERS 3914bffd-c076-48c0-babd-066c31bb464c v2. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 12.4m at 2.2deg, v depth 12.9m, front facade at +v (street side inference where not documented).
Form: 2-story gable roof, stone; stone house, balcony porch. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='92001847'; NAME='Hammar, Benjamin, House'; GERS='3914bffd-c076-48c0-babd-066c31bb464c'
ANG=2.2; EAVE=6.8; TOTAL=11.0; W=12.4; D=12.9
WALL=[0.62, 0.52, 0.42, 1]; ROOF=[0.32, 0.3, 0.3, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='stone'
ANCHOR=(-104.85648796666668,39.371583316666666)
FOOTPRINTS=[{"gersId":'3914bffd-c076-48c0-babd-066c31bb464c',"version":2,"outline":[[-104.8564507, 39.3715981], [-104.8564526, 39.3716366], [-104.8565824, 39.3716328], [-104.8565767, 39.3715148], [-104.8564308, 39.371519], [-104.8564346, 39.3715986], [-104.8564507, 39.3715981]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000007000000b9c89816d0365ac0bc60cb8690af4340bfe4901ed0365ac0927fc1c991af43401195fc3ed2365ac07a0fe1a991af434000411427d2365ac070fd05cc8daf4340605221c3cf365ac0db6b41ef8daf43406c8a11d3cf365ac0a41efd8a90af4340b9c89816d0365ac0bc60cb8690af4340',-104.85648796666668,39.371583316666666)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_gable(-W2,W2,-D2,D2,EAVE,TOTAL,axis='v',over=0.45)
    # Stage 2: openings/features
    s.win(F,0.167,1.05,0.9,2.8,'arch')
    s.win(Bk,0.167,1.0,0.9,2.8,'arch')
    s.win(F,0.5,1.5,0.12,2.75,'door')
    s.win(Bk,0.5,1.0,0.9,2.8,'arch')
    s.win(F,0.833,1.05,0.9,2.8,'arch')
    s.win(Bk,0.833,1.0,0.9,2.8,'arch')
    s.win(Lf,0.125,1.0,0.9,2.8,'arch'); s.win(Rt,0.125,1.0,0.9,2.8,'arch')
    s.win(Lf,0.375,1.0,0.9,2.8,'arch'); s.win(Rt,0.375,1.0,0.9,2.8,'arch')
    s.win(Lf,0.625,1.0,0.9,2.8,'arch'); s.win(Rt,0.625,1.0,0.9,2.8,'arch')
    s.win(Lf,0.875,1.0,0.9,2.8,'arch'); s.win(Rt,0.875,1.0,0.9,2.8,'arch')
    s.win(F,0.167,1.05,4.05,5.95,'arch')
    s.win(Bk,0.167,1.0,4.05,5.95,'arch')
    s.win(F,0.5,1.05,4.05,5.95,'arch')
    s.win(Bk,0.5,1.0,4.05,5.95,'arch')
    s.win(F,0.833,1.05,4.05,5.95,'arch')
    s.win(Bk,0.833,1.0,4.05,5.95,'arch')
    s.win(Lf,0.125,1.0,4.05,5.95,'arch'); s.win(Rt,0.125,1.0,4.05,5.95,'arch')
    s.win(Lf,0.375,1.0,4.05,5.95,'arch'); s.win(Rt,0.375,1.0,4.05,5.95,'arch')
    s.win(Lf,0.625,1.0,4.05,5.95,'arch'); s.win(Rt,0.625,1.0,4.05,5.95,'arch')
    s.win(Lf,0.875,1.0,4.05,5.95,'arch'); s.win(Rt,0.875,1.0,4.05,5.95,'arch')
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.45,EAVE,mat='trim',off=0.09)  # cornice/eave band
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat='trim',off=0.07)  # foundation/watertable
    s.band(-W2,W2,-D2,D2,3.5,3.75,mat='trim',off=0.05)  # stringcourse
    s.prism([(-3.4,D2),(3.4,D2),(3.4,D2+1.9),(-3.4,D2+1.9)],2.95,3.18,mat='roof',cap='roof')  # porch roof
    s.prism([(-3.4,D2),(3.4,D2),(3.4,D2+1.9),(-3.4,D2+1.9)],0.25,0.45,mat='trim',cap='trim')  # porch deck
    s.column(-3.15,D2+1.65,0.45,2.95,0.12)
    s.column(0,D2+1.65,0.45,2.95,0.12)
    s.column(3.15,D2+1.65,0.45,2.95,0.12)
    s.chimney(3.5,0,EAVE-0.4,TOTAL+0.55,0.75)
    s.steps(F,0.5,w=2.3,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.8m/total 11.0m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
