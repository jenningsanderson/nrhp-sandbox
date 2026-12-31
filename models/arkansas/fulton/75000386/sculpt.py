#!/usr/bin/env python3
"""County Line School and Lodge (75000386), NW of Gepp on E side of Baxter-Fulton county line, 2 mi. S of state line, Gepp.
Evidence: c.1879 two-storey frame school/lodge, rectangular approx 40x25ft, white clapboard, shingle gable roof (ridge lowered ~4ft in 1972 rebuild), pediment-suggestive trim over openings, double-door entry with concrete porch (c.1920), three window openings along east and west elevations first floor, six-light double-hung sash second floor, 14in sill cover over cast stone foundation fill c.1920, brick flue/chimney NW interior corner c.1920. Text PDF; Photos PDF not digitized.
MATCH: only candidate, score 27.9 dist 12.1m area 160.9m2 L-outline larger than documented 93m2 rectangle (ML/porch merge likely); isolated rural building, assumptive identity_held, Stage-5 fix: massing shrunk within footprint to documented 12.2x7.6m (40x25ft) rectangle, footprint oversize documented not modelled; pediment-suggestive lintel trim added over openings. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: footprint u 15.5m at 0deg, v depth 10.5m; model 12.2x7.6m centred within it.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="75000386"; NAME='County Line School and Lodge'; GERS="c32295ea-d6ba-467e-a6b7-ee019a0ccdc4"
ANG=0; EAVE=6.4; TOTAL=8.6; W=12.2; D=7.6  # documented 40x25ft; footprint bbox 15.5x10.5 oversize
WALL=[0.93, 0.91, 0.86, 1]; ROOF=[0.42, 0.4, 0.38, 1]; ACCENT=[0.3, 0.32, 0.3, 1]; TEXTURE="wood"
ANCHOR=(-92.15020515,36.48689258)
FOOTPRINTS=[
 {'gersId': 'c32295ea-d6ba-467e-a6b7-ee019a0ccdc4', 'version': 4, 'outline': [[-92.1501231, 36.4869546], [-92.1503054, 36.4869551], [-92.1503058, 36.4868753], [-92.1501865, 36.4868749], [-92.1501866, 36.4868479], [-92.1501235, 36.4868477], [-92.1501231, 36.4869546]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000f237eb9d9b0957c081d14087543e4240615a8a9a9e0957c06a8f728b543e42408bd9379c9e0957c0775d09ee513e42403f73d6a79c0957c0235faeea513e424009d341a89c0957c02a503008513e42401cb7989f9b0957c000d18206513e4240f237eb9d9b0957c081d14087543e4240",-92.15020515,36.48689258)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_gable(-W2,W2,-D2,D2,EAVE,TOTAL,axis='u',over=0.4)
    s.box(-W2,W2,-D2,D2,0,0.55,mat='trim')  # cast stone foundation / sill cover
    # Stage 2: openings/features
    F=((-W2,-D2),(-W2,D2)); Bk=((W2,D2),(W2,-D2)); Lf=((-W2,-D2),(W2,-D2)); Rt=((W2,D2),(-W2,D2))
    s.win(F,0.5,1.7,0.4,2.9,'door')
    for seg in (Lf,Rt):
        for t in (0.22,0.5,0.78):
            s.win(seg,t,1.0,1.1,2.9); s.win(seg,t,1.0,4.0,5.8)
    for t in (0.3,0.7):
        s.win(F,t,0.95,4.0,5.8); s.win(Bk,t,0.95,1.1,2.9); s.win(Bk,t,0.95,4.0,5.8)
    # Stage 3: materials/refinement
    for seg in (Lf,Rt):  # pediment-suggestive lintel trim over side openings
        for t in (0.22,0.5,0.78):
            u=-W2+t*W; vv=seg[0][1]
            s.box(u-0.7,u+0.7,vv-0.09,vv+0.09,2.95,3.12,mat='trim')
            s.box(u-0.7,u+0.7,vv-0.09,vv+0.09,5.85,6.02,mat='trim')
    s.box(-W2-1.6,-W2,-2.4,2.4,0,0.45,mat='trim')  # concrete entry porch
    s.steps(F,0.5,w=2.4,top=0.45,n=2)
    s.chimney(-W2+1.1,D2-1.1,6.0,8.9,0.65)  # NW brick chimney
    s.band(-W2,W2,-D2,D2,3.25,3.45,mat='trim',off=0.06)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.4m/total 8.6m two storeys + lowered gable ridge; ML height 4.1m disregarded.',photo_credit="NRHP nomination Text PDF (photos embedded where digitized)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
