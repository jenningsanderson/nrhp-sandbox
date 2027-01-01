#!/usr/bin/env python3
"""LeRoy Public Library (86000447), Luella St. and Broadway, LeRoy.
Evidence: NPS nomination Section 7 + Photos PDF viewed. 1915 Classical Revival library, 1.5 stories incl raised basement, rough red-brown-orange brick red grout, limestone trim, white wood portico: symmetrical front, pedimented projecting gable dentilled frieze, two smooth limestone Tuscan columns, oak bevelled-glass door, limestone PUBLIC LIBRARY header, crossed-muntin transom, triple 1/1 windows each side, basement windows, hipped roof. Photo viewed.
MATCH: Point-in-footprint score90 dist0 area206m2, margin67.6. Outline includes portico/steps; identity confident.
Frame: u width 14.72m at 180.15deg, v depth 22.19m, front facade at +v, centre offset (-0.38,-0.03).
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="86000447"; NAME='LeRoy Public Library'; GERS="e6b8b5a4-43b2-4a1d-9964-9f43ea4d5947"
ANG=180.15; EAVE=4.9; TOTAL=7.4; W=14.72; D=22.19; CU=-0.38; CV=-0.03
WALL=[0.52, 0.32, 0.24, 1]; ROOF=[0.25, 0.24, 0.23, 1]; ACCENT=[0.92, 0.9, 0.84, 1]; TEXTURE="brick"
ANCHOR=(-92.50389124,43.511261790000006)
FOOTPRINTS=[{'gersId': 'e6b8b5a4-43b2-4a1d-9964-9f43ea4d5947', 'version': 4, 'outline': [[-92.5038718, 43.5113624], [-92.503978, 43.5113623], [-92.5039778, 43.5113027], [-92.5039459, 43.5113028], [-92.5039454, 43.5111616], [-92.5038657, 43.5111618], [-92.5038658, 43.5112019], [-92.5037951, 43.5112021], [-92.5037954, 43.5112802], [-92.5038715, 43.5112801], [-92.5038718, 43.5113624]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b0000001b98816f3f2057c0b933b85274c14540d3f9f02c412057c02474e15174c145403e3a1a2c412057c0a26deb5d72c1454003dd4da6402057c0372dc25e72c145400ffe34a4402057c04b7c49be6dc14540e0c4eb553f2057c075fbf6bf6dc14540aa2457563f2057c0981359106fc14540a598cd2d3e2057c0c19206126fc1454004b80f2f3e2057c0d20b2da171c14540bc783f6e3f2057c03d4c56a071c145401b98816f3f2057c0b933b85274c14540",-92.50389124,43.511261790000006)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
# shift frame origin to building centre within footprint
_T0=T
def T(u,v): return _T0(u+CU,v+CV)
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE); s.roof_hip(-W2,W2,-D2,D2,EAVE,TOTAL,3.2,over=0.4)
    # Stage 2: openings/features
    s.win(F,0.5,1.45,1.0,3.55,'door')
    for t in (0.13,0.22,0.31,0.69,0.78,0.87): s.win(F,t,0.92,1.75,4.15); s.win(F,t,0.85,0.25,1.0)
    for t in (0.22,0.5,0.78): s.win(Lf,t,1.0,1.75,4.15); s.win(Rt,t,1.0,1.75,4.15)
    # Stage 3: materials/refinement
    for u in (-1.55,1.55): s.column(u,D2+1.15,1.0,4.85,0.21)
    s.box(-2.25,2.25,D2-0.2,D2+1.55,4.85,5.3,mat='trim'); s.pyramid(0,D2+0.65,2.45,0.95,5.3,6.7,mat='wall')
    s.box(-1.15,1.15,D2,D2+0.16,3.85,4.25,mat='trim')
    s.band(-W2,W2,-D2,D2,4.55,4.9,mat='trim',off=0.1); s.band(-W2,W2,-D2,D2,1.25,1.5,mat='trim',off=0.07)
    s.steps(F,0.5,w=2.6,top=1.0,n=5)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.9m/total 7.4m from nomination dimensions/storeys + photo proportion; Overture height not used as authority.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
