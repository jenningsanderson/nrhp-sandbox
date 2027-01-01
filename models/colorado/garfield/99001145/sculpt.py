#!/usr/bin/env python3
"""Sculpt Missouri Heights School (99001145), Cty Rd. 102, 0.5 mi. E of jct. with Cty Rd. 100, Carbondale.
Evidence (text+photos): The open grounds have been cleared of sagebrush and are planted with native grass, with old concrete walkways connecting the school building with the teacherage, the outhouses, a water cistern and the coal shed. DESCRIPTION OF THE SCHOOL BUILDING________ The one-story, rectangular school building is located in the northeast corner of the site. Rising from a concrete foundation that is covered above grade by a separate poured concrete water table, the exterior walls of the wood frame building are finished with white drop siding with green corner boards. Impressed into the concrete water table on the west side of the schoolhouse is the date Nov. 1, 1917. In addition to the perimeter foundation, the building is supported by three massive log beams brought from nearby Basalt Mountain and installed in 1917 to provide floor strength for community dances. The north and south gable end walls are finished with square butt wood shingles, and the gabled roof is covered with asphalt shingles (installed over much older wood shingles), a tin ridge cap and shallow boxed eaves.
MATCH: score 35.9 dist 4.1m area 126m2 margin 35.9; chosen GERS 9db6c77b-1e9b-4cfa-b19d-bf58e8adb087 v2. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 14.3m at 90.0deg, v depth 8.8m, front facade at +v (street side inference where not documented).
Form: 1-story gable roof, wood; one-room schoolhouse. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='99001145'; NAME='Missouri Heights School'; GERS='9db6c77b-1e9b-4cfa-b19d-bf58e8adb087'
ANG=90.0; EAVE=3.6; TOTAL=6.6; W=14.3; D=8.8
WALL=[0.8, 0.76, 0.68, 1]; ROOF=[0.32, 0.3, 0.3, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='wood'
ANCHOR=(-107.137757,39.432244499999996)
FOOTPRINTS=[{"gersId":'9db6c77b-1e9b-4cfa-b19d-bf58e8adb087',"version":2,"outline":[[-107.137808, 39.432309], [-107.137808, 39.43218], [-107.137706, 39.43218], [-107.137706, 39.432309], [-107.137808, 39.432309]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000050000002448a5d8d1c85ac01b62bce655b743402448a5d8d1c85ac01efe9aac51b74340a19dd32cd0c85ac01efe9aac51b74340a19dd32cd0c85ac01b62bce655b743402448a5d8d1c85ac01b62bce655b74340',-107.137757,39.432244499999996)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_gable(-W2,W2,-D2,D2,EAVE,TOTAL,axis='u',over=0.45)
    # Stage 2: openings/features
    s.win(F,0.125,1.05,0.9,2.8,'rect')
    s.win(Bk,0.125,1.0,0.9,2.8,'rect')
    s.win(F,0.375,1.5,0.12,2.75,'door')
    s.win(Bk,0.375,1.0,0.9,2.8,'rect')
    s.win(F,0.625,1.5,0.12,2.75,'door')
    s.win(Bk,0.625,1.0,0.9,2.8,'rect')
    s.win(F,0.875,1.05,0.9,2.8,'rect')
    s.win(Bk,0.875,1.0,0.9,2.8,'rect')
    s.win(Lf,0.25,1.0,0.9,2.8,'rect'); s.win(Rt,0.25,1.0,0.9,2.8,'rect')
    s.win(Lf,0.75,1.0,0.9,2.8,'rect'); s.win(Rt,0.75,1.0,0.9,2.8,'rect')
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.45,EAVE,mat='trim',off=0.09)  # cornice/eave band
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat='trim',off=0.07)  # foundation/watertable
    s.prism([(-3.95,D2),(3.95,D2),(3.95,D2+1.9),(-3.95,D2+1.9)],2.95,3.18,mat='roof',cap='roof')  # porch roof
    s.prism([(-3.95,D2),(3.95,D2),(3.95,D2+1.9),(-3.95,D2+1.9)],0.25,0.45,mat='trim',cap='trim')  # porch deck
    s.column(-3.7,D2+1.65,0.45,2.95,0.12)
    s.column(0,D2+1.65,0.45,2.95,0.12)
    s.column(3.7,D2+1.65,0.45,2.95,0.12)
    s.chimney(4.0,0,EAVE-0.4,TOTAL+0.55,0.75)
    s.steps(F,0.5,w=2.3,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 6.6m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
