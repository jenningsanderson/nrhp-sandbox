#!/usr/bin/env python3
"""Booth Post No. 130--Grand Army of the Republic Hall (86001278), S. Main St. between First and Second Sts., Grand Meadow.
Evidence: NPS nomination Section 7 + Photos PDF viewed. 1891 GAR hall, simple frame clapboard, front-facing steep gable, projecting gabled front portico diamond shingles/Eastlake columns (later enclosed, storm door), cant front corners with scroll brackets and windows, diamond-shingle frieze band, sill course over vertical sheathing, 1/1 boarded windows, asphalt roof, concrete-block foundation, brick chimney. Photo viewed.
MATCH: Named candidate score41.9 dist15.4m area74m2 name-sim0.69, margin26.7; cant-corner outline matches. Identity confident.
Frame: u width 6.14m at 269.16deg, v depth 13.05m, front facade at +v, centre offset (0.04,-2.29).
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="86001278"; NAME='Booth Post No. 130--Grand Army of the Republic Hall'; GERS="5d328c91-83ae-4380-8bd0-e4bc493f8b8d"
ANG=269.16; EAVE=3.8; TOTAL=7.6; W=6.14; D=13.05; CU=0.04; CV=-2.29
WALL=[0.92, 0.9, 0.84, 1]; ROOF=[0.25, 0.24, 0.23, 1]; ACCENT=[0.4, 0.3, 0.22, 1]; TEXTURE="wood"
ANCHOR=(-92.5729665,43.7043058625)
FOOTPRINTS=[{'gersId': '5d328c91-83ae-4380-8bd0-e4bc493f8b8d', 'version': 2, 'outline': [[-92.5729406, 43.704333], [-92.5730755, 43.7043344], [-92.5730766, 43.7042789], [-92.5729354, 43.7042774], [-92.5729351, 43.7042934], [-92.5729142, 43.7042931], [-92.5729137, 43.7043182], [-92.5729409, 43.7043185], [-92.5729406, 43.704333]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000090000003de30c0fab2457c02d3f709527da4540e3a8dc44ad2457c051b92ea127da454095c67949ad2457c0a5619dcf25da4540206e3df9aa2457c0ed2708c325da4540c04efbf7aa2457c0f2e43f4926da45407f1a52a0aa2457c034a6bb4626da45408b3b399eaa2457c0227d491927da45409d024f10ab2457c0e0bbcd1b27da45403de30c0fab2457c02d3f709527da4540",-92.5729665,43.7043058625)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
# shift frame origin to building centre within footprint
_T0=T
def T(u,v): return _T0(u+CU,v+CV)
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE); s.roof_gable(-W2,W2,-D2,D2,EAVE,TOTAL,axis='v',over=0.35)
    # Stage 2: openings/features
    s.win(F,0.5,1.1,0.45,2.75,'door'); s.win(F,0.12,0.85,1.1,2.9); s.win(F,0.88,0.85,1.1,2.9)
    for t in (0.28,0.55,0.82): s.win(Lf,t,0.9,1.1,2.9); s.win(Rt,t,0.9,1.1,2.9)
    # Stage 3: materials/refinement
    s.walls(-1.35,1.35,D2,D2+1.9,0.35,3.15); s.roof_gable(-1.35,1.35,D2,D2+1.9,3.15,4.85,axis='v',over=0.22)
    s.win(((-1.35,D2+1.91),(1.35,D2+1.91)),0.5,1.05,0.65,2.9,'door')
    s.band(-W2,W2,-D2,D2,3.35,3.8,mat='accent',off=0.08); s.band(-W2,W2,-D2,D2,0.75,1.0,mat='trim',off=0.06)
    s.chimney(1.6,-D2+2.4,5.4,7.7,0.6); s.steps(((-1.35,D2+1.91),(1.35,D2+1.91)),0.5,w=1.6,top=0.55,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.8m/total 7.6m from nomination dimensions/storeys + photo proportion; Overture height not used as authority.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
