#!/usr/bin/env python3
"""Carr, Raymond, House (86001118), 620 E. Oak St., Kingman.
Evidence: 1916 Neo-Colonial Revival adobe house 40x45ft 2 stories, stucco, native-stone foundation/lower wall, medium gable asphalt shingles boxed bracketed broad eaves, multi-light discrete windows, central entry in offset porch with balcony above on 3 square cut-stone columns, 2nd-story French doors. Form+photo (sheet) read.
MATCH: Ambiguous pair: chosen 230.9m2 dist6.2m NW of point (Kingman point-offset pattern) + near-square 16.7x14.9m vs form 40x45ft; rival 185.8m2 dist6.6m east is long 19x9.8m. Scores 33.8/33.4, identity_held. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 16.7m at -13.2deg, v depth 14.9m, front facade at +v unless noted in stage-3 comments.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="86001118"; NAME="Carr, Raymond, House"; GERS="470b82e0-cea9-4ebe-bf4e-41120c080145"
ANG=-13.2; EAVE=6.8; TOTAL=9.2; W=16.7; D=14.9
WALL=[0.84, 0.8, 0.72, 1]; ROOF=[0.46, 0.43, 0.4, 1]; ACCENT=[0.36, 0.3, 0.25, 1]; TEXTURE="stucco"
ANCHOR=(-114.04802292,35.18962487)
FOOTPRINTS=[
 {'gersId': '470b82e0-cea9-4ebe-bf4e-41120c080145', 'version': 4, 'outline': [[-114.0479893, 35.1896732], [-114.0481062, 35.1896957], [-114.0481439, 35.1895649], [-114.0479661, 35.1895306], [-114.0479355, 35.1896365], [-114.0479965, 35.1896483], [-114.0479893, 35.1896732]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000b583b64112835cc0be761f364798414008ef062c14835cc08ed8ddf2479841401f0027ca14835cc019fca2a94398414044b467e011835cc0ae4be8894298414050340f6011835cc05fd0420246984140a374e95f12835cc0fa1e3f6546984140b583b64112835cc0be761f3647984140",-114.04802292,35.18962487)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_gable(-W2,W2,-D2,D2,EAVE,TOTAL,axis='u',over=0.4)
    # Stage 2: openings/features (on modelled walls)
    s.win(F,0.18,1.15,1.15,3.0,'rect')
    s.win(F,0.82,1.15,1.15,3.0,'rect')
    s.win(F,0.18,1.15,4.25,6.1,'rect')
    s.win(F,0.82,1.15,4.25,6.1,'rect')
    s.win(F,0.5,1.15,0.25,2.45,'door')
    s.win(Lf,0.25,1.15,1.15,3.0,'rect')
    s.win(Lf,0.5,1.15,1.15,3.0,'rect')
    s.win(Lf,0.75,1.15,1.15,3.0,'rect')
    s.win(Lf,0.25,1.15,4.25,6.1,'rect')
    s.win(Lf,0.5,1.15,4.25,6.1,'rect')
    s.win(Lf,0.75,1.15,4.25,6.1,'rect')
    s.win(Rt,0.25,1.15,1.15,3.0,'rect')
    s.win(Rt,0.5,1.15,1.15,3.0,'rect')
    s.win(Rt,0.75,1.15,1.15,3.0,'rect')
    s.win(Rt,0.25,1.15,4.25,6.1,'rect')
    s.win(Rt,0.5,1.15,4.25,6.1,'rect')
    s.win(Rt,0.75,1.15,4.25,6.1,'rect')
    s.win(Bk,0.25,1.15,1.15,3.0,'rect')
    s.win(Bk,0.5,1.15,1.15,3.0,'rect')
    s.win(Bk,0.75,1.15,1.15,3.0,'rect')
    s.win(Bk,0.25,1.15,4.25,6.1,'rect')
    s.win(Bk,0.5,1.15,4.25,6.1,'rect')
    s.win(Bk,0.75,1.15,4.25,6.1,'rect')
    # Stage 3: materials/refinement + documented features
    s.band(-W2,W2,-D2,D2,0,1.05,mat='accent',off=0.07)  # stone lower wall
    s.box(-3.4,1.2,D2,D2+2.1,3.35,3.58,mat='trim')  # porch roof / balcony floor
    for u in (-3.1,-1.1,0.9): s.box(u-0.24,u+0.24,D2+1.8,D2+2.1,0.25,3.35,mat='trim')  # cut-stone columns
    s.rail(((-3.4,D2+2.05),(1.2,D2+2.05)),3.58,4.45,n=10)
    s.win(F,0.44,1.5,3.7,6.0,'door')  # French doors to balcony
    s.steps(F,0.44,w=2.0,top=0.3,n=2)
    # Stage 5 fix: documented features strengthened (identity margin still held)
    s.band(-W2,W2,-D2,D2,0,1.25,mat='accent',off=0.14)  # native-stone lower wall, stronger
    for h in (0.45,0.85): s.band(-W2,W2,-D2,D2,h,h+0.13,mat='trim',off=0.16)
    s.brackets(F,6.75,n=12)  # bracketed broad eaves
    for u in (-3.1,-1.1,0.9): s.box(u-0.34,u+0.34,D2+1.72,D2+2.18,0.25,3.4,mat='accent')  # cut-stone columns enlarged
    s.box(-3.6,1.4,D2,D2+2.2,3.35,3.62,mat='trim'); s.rail(((-3.55,D2+2.12),(1.35,D2+2.12)),3.62,4.55,n=11)
    s.win(F,0.44,1.7,3.7,6.15,'door')  # French doors to balcony
    s.win(F,0.44,1.35,0.3,3.1,'door')
    for t in (0.16,0.72,0.86): s.win(F,t,1.05,4.0,6.1)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.8m/total 9.2m from nomination form stories + photo proportion; Overture height 5.298400402069092 not relied on.",photo_credit="NRHP nomination Photos PDF / inventory form")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
