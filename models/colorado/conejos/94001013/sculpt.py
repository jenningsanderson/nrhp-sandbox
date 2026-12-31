#!/usr/bin/env python3
"""Palace Hotel (94001013), 429 Main St., Antonito.
Evidence (text+photos): 1890 two-story late-19th-c commercial hotel rectangular, stuccoed/painted brick, east facade 7 bays sandstone columns (5 original recessed center entry +2 addition), display windows clerestories, dentil cornice, 2nd story quarry-faced sandstone/tan brick. Photo 1 viewed: stone-front 2-story hotel.
MATCH: REJECT nearest shared SPMDTU footprint 8.2m; named Palace Hotel 448m2 dist97.9m name-sim1.00, NPS point offset; chosen GERS fe0e6d77-374e-40c2-96f0-5a393330bfb6 v2 score25.0 dist97.9m area448.1m2. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 31.8m at 179.6deg, v depth 14.1m, front facade at +v (street side inference where not documented).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='94001013'; NAME='Palace Hotel'; GERS='fe0e6d77-374e-40c2-96f0-5a393330bfb6'
ANG=179.6; EAVE=7.6; TOTAL=8.4; W=31.8; D=14.1
WALL=[0.72, 0.66, 0.58, 1]; ROOF=[0.45, 0.22, 0.18, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='sandstone/brick'
ANCHOR=(-106.00910565, 37.07555908333333)
FOOTPRINTS=[{"gersId":'fe0e6d77-374e-40c2-96f0-5a393330bfb6',"version":2,"outline":[[-106.0090823, 37.0756228], [-106.0092639, 37.075624], [-106.0092648, 37.0754962], [-106.009208, 37.0754959], [-106.0089088, 37.0754946], [-106.0089061, 37.075621], [-106.0090823, 37.0756228]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000070000003d5eedcd94805ac07d6a0602ae89424023e29cc797805ac07765170cae894240414063cb97805ac074fc06dca989424024b726dd96805ac0b5bd82d9a9894240622937f691805ac026039bcea9894240090fe4ea91805ac006f2ecf2ad8942403d5eedcd94805ac07d6a0602ae894240',-106.00910565,37.07555908333333)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.prism([(-W2,-D2),(W2,-D2),(W2,D2),(-W2,D2)],EAVE,TOTAL,mat="roof",cap="roof")
    # Stage 2: openings/features
    s.win(F,0.12,1.05,0.9,3.35,"arch")
    s.win(F,0.247,1.05,0.9,3.35,"arch")
    s.win(F,0.373,1.05,0.9,3.35,"arch")
    s.win(F,0.5,1.7,0.12,2.90,"door")
    s.win(F,0.627,1.05,0.9,3.35,"arch")
    s.win(F,0.753,1.05,0.9,3.35,"arch")
    s.win(F,0.88,1.05,0.9,3.35,"arch")
    s.win(Bk,0.12,1.05,0.9,3.35,"arch")
    s.win(Bk,0.272,1.05,0.9,3.35,"arch")
    s.win(Bk,0.424,1.05,0.9,3.35,"arch")
    s.win(Bk,0.576,1.05,0.9,3.35,"arch")
    s.win(Bk,0.728,1.05,0.9,3.35,"arch")
    s.win(Bk,0.88,1.05,0.9,3.35,"arch")
    s.win(Lf,0.18,1.0,0.9,3.35,"arch"); s.win(Rt,0.18,1.0,0.9,3.35,"arch")
    s.win(Lf,0.393,1.0,0.9,3.35,"arch"); s.win(Rt,0.393,1.0,0.9,3.35,"arch")
    s.win(Lf,0.607,1.0,0.9,3.35,"arch"); s.win(Rt,0.607,1.0,0.9,3.35,"arch")
    s.win(Lf,0.82,1.0,0.9,3.35,"arch"); s.win(Rt,0.82,1.0,0.9,3.35,"arch")
    s.win(F,0.12,1.05,4.8,7.15,"arch")
    s.win(F,0.247,1.05,4.8,7.15,"arch")
    s.win(F,0.373,1.05,4.8,7.15,"arch")
    s.win(F,0.5,1.05,4.8,7.15,"arch")
    s.win(F,0.627,1.05,4.8,7.15,"arch")
    s.win(F,0.753,1.05,4.8,7.15,"arch")
    s.win(F,0.88,1.05,4.8,7.15,"arch")
    s.win(Bk,0.12,1.05,4.8,7.15,"arch")
    s.win(Bk,0.272,1.05,4.8,7.15,"arch")
    s.win(Bk,0.424,1.05,4.8,7.15,"arch")
    s.win(Bk,0.576,1.05,4.8,7.15,"arch")
    s.win(Bk,0.728,1.05,4.8,7.15,"arch")
    s.win(Bk,0.88,1.05,4.8,7.15,"arch")
    s.win(Lf,0.18,1.0,4.8,7.15,"arch"); s.win(Rt,0.18,1.0,4.8,7.15,"arch")
    s.win(Lf,0.393,1.0,4.8,7.15,"arch"); s.win(Rt,0.393,1.0,4.8,7.15,"arch")
    s.win(Lf,0.607,1.0,4.8,7.15,"arch"); s.win(Rt,0.607,1.0,4.8,7.15,"arch")
    s.win(Lf,0.82,1.0,4.8,7.15,"arch"); s.win(Rt,0.82,1.0,4.8,7.15,"arch")
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.55,EAVE,mat="trim",off=0.1)
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat="trim",off=0.07)  # foundation/watertable
    s.band(-W2,W2,-D2,D2,3.62,3.85,mat="trim",off=0.06)
    s.prism([(-7.0,D2),(7.0,D2),(7.0,D2+1.9),(-7.0,D2+1.9)],3.05,3.25,mat="roof",cap="roof")  # porch/canopy roof
    s.prism([(-7.0,D2),(7.0,D2),(7.0,D2+1.9),(-7.0,D2+1.9)],0.28,0.48,mat="trim",cap="trim")  # porch deck
    s.column(-7.0,D2+1.65,0.48,3.05,0.12)
    s.column(-3.5,D2+1.65,0.48,3.05,0.12)
    s.column(0.0,D2+1.65,0.48,3.05,0.12)
    s.column(3.5,D2+1.65,0.48,3.05,0.12)
    s.column(7.0,D2+1.65,0.48,3.05,0.12)
    s.steps(F,0.5,w=2.4,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.6m/total 8.4m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
