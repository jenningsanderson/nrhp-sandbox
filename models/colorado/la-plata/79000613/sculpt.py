#!/usr/bin/env python3
"""Newman Block (79000613), 801--813 Main Ave., Durango.
Evidence (text+photos): Richardsonian Romanesque 3-story brick/sandstone block, east facade 6 bays commercial front, south 5 bays street/12 above, rubble courses + stringcourses, double-hung windows, radiating voussoirs, cornice + decorative parapet, NEWMAN BLOCK lettering (not modelled). Photo 1 viewed: rusticated stone corner block.
MATCH: point-in score90; chosen GERS 7100f97f-cd42-4f3f-bba2-83bc85a5c90e v2 score90.0 dist0.0m area894.4m2. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 62.0m at 166.2deg, v depth 14.7m, front facade at +v (street side inference where not documented).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='79000613'; NAME='Newman Block'; GERS='7100f97f-cd42-4f3f-bba2-83bc85a5c90e'
ANG=166.2; EAVE=11.5; TOTAL=12.4; W=62.0; D=14.7
WALL=[0.45, 0.22, 0.18, 1]; ROOF=[0.72, 0.66, 0.58, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='brick/sandstone'
ANCHOR=(-107.8815231, 37.2726192)
FOOTPRINTS=[{"gersId":'7100f97f-cd42-4f3f-bba2-83bc85a5c90e',"version":2,"outline":[[-107.8811613, 37.2724793], [-107.881118, 37.2726078], [-107.8817295, 37.2727252], [-107.8817979, 37.27274], [-107.8818349, 37.2726175], [-107.881497, 37.2725454], [-107.8811613, 37.2724793]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000070000000e805df264f85ac0222b099ae0a24240af7ac03c64f85ac038d1f8cfe4a24240c89a91416ef85ac0c465cba8e8a242409d8b75606ff85ac0d027f224e9a242402cfea5fb6ff85ac09d685721e5a242406aa164726af85ac06ed685c4e2a242400e805df264f85ac0222b099ae0a24240',-107.8815231,37.2726192)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.prism([(-W2,-D2),(W2,-D2),(W2,D2),(-W2,D2)],EAVE,TOTAL,mat="roof",cap="roof")
    # Stage 2: openings/features
    s.win(F,0.12,1.05,0.9,3.38,"arch")
    s.win(F,0.272,1.05,0.9,3.38,"arch")
    s.win(F,0.424,1.05,0.9,3.38,"arch")
    s.win(F,0.576,1.05,0.9,3.38,"arch")
    s.win(F,0.728,1.05,0.9,3.38,"arch")
    s.win(F,0.88,1.05,0.9,3.38,"arch")
    s.win(Bk,0.12,1.05,0.9,3.38,"arch")
    s.win(Bk,0.31,1.05,0.9,3.38,"arch")
    s.win(Bk,0.5,1.05,0.9,3.38,"arch")
    s.win(Bk,0.69,1.05,0.9,3.38,"arch")
    s.win(Bk,0.88,1.05,0.9,3.38,"arch")
    s.win(Lf,0.18,1.0,0.9,3.38,"arch"); s.win(Rt,0.18,1.0,0.9,3.38,"arch")
    s.win(Lf,0.393,1.0,0.9,3.38,"arch"); s.win(Rt,0.393,1.0,0.9,3.38,"arch")
    s.win(Lf,0.607,1.0,0.9,3.38,"arch"); s.win(Rt,0.607,1.0,0.9,3.38,"arch")
    s.win(Lf,0.82,1.0,0.9,3.38,"arch"); s.win(Rt,0.82,1.0,0.9,3.38,"arch")
    s.win(F,0.12,1.05,4.83,7.22,"arch")
    s.win(F,0.272,1.05,4.83,7.22,"arch")
    s.win(F,0.424,1.05,4.83,7.22,"arch")
    s.win(F,0.576,1.05,4.83,7.22,"arch")
    s.win(F,0.728,1.05,4.83,7.22,"arch")
    s.win(F,0.88,1.05,4.83,7.22,"arch")
    s.win(Bk,0.12,1.05,4.83,7.22,"arch")
    s.win(Bk,0.31,1.05,4.83,7.22,"arch")
    s.win(Bk,0.5,1.05,4.83,7.22,"arch")
    s.win(Bk,0.69,1.05,4.83,7.22,"arch")
    s.win(Bk,0.88,1.05,4.83,7.22,"arch")
    s.win(Lf,0.18,1.0,4.83,7.22,"arch"); s.win(Rt,0.18,1.0,4.83,7.22,"arch")
    s.win(Lf,0.393,1.0,4.83,7.22,"arch"); s.win(Rt,0.393,1.0,4.83,7.22,"arch")
    s.win(Lf,0.607,1.0,4.83,7.22,"arch"); s.win(Rt,0.607,1.0,4.83,7.22,"arch")
    s.win(Lf,0.82,1.0,4.83,7.22,"arch"); s.win(Rt,0.82,1.0,4.83,7.22,"arch")
    s.win(F,0.12,1.05,8.67,11.05,"arch")
    s.win(F,0.272,1.05,8.67,11.05,"arch")
    s.win(F,0.424,1.05,8.67,11.05,"arch")
    s.win(F,0.576,1.05,8.67,11.05,"arch")
    s.win(F,0.728,1.05,8.67,11.05,"arch")
    s.win(F,0.88,1.05,8.67,11.05,"arch")
    s.win(Bk,0.12,1.05,8.67,11.05,"arch")
    s.win(Bk,0.31,1.05,8.67,11.05,"arch")
    s.win(Bk,0.5,1.05,8.67,11.05,"arch")
    s.win(Bk,0.69,1.05,8.67,11.05,"arch")
    s.win(Bk,0.88,1.05,8.67,11.05,"arch")
    s.win(Lf,0.18,1.0,8.67,11.05,"arch"); s.win(Rt,0.18,1.0,8.67,11.05,"arch")
    s.win(Lf,0.393,1.0,8.67,11.05,"arch"); s.win(Rt,0.393,1.0,8.67,11.05,"arch")
    s.win(Lf,0.607,1.0,8.67,11.05,"arch"); s.win(Rt,0.607,1.0,8.67,11.05,"arch")
    s.win(Lf,0.82,1.0,8.67,11.05,"arch"); s.win(Rt,0.82,1.0,8.67,11.05,"arch")
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.55,EAVE,mat="trim",off=0.1)
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat="trim",off=0.07)  # foundation/watertable
    s.band(-W2,W2,-D2,D2,3.65,3.88,mat="trim",off=0.06)
    s.band(-W2,W2,-D2,D2,7.49,7.72,mat="trim",off=0.06)
    s.prism([(-7.0,D2),(7.0,D2),(7.0,D2+1.9),(-7.0,D2+1.9)],3.05,3.25,mat="roof",cap="roof")  # porch/canopy roof
    s.prism([(-7.0,D2),(7.0,D2),(7.0,D2+1.9),(-7.0,D2+1.9)],0.28,0.48,mat="trim",cap="trim")  # porch deck
    s.column(-7.0,D2+1.65,0.48,3.05,0.12)
    s.column(-3.5,D2+1.65,0.48,3.05,0.12)
    s.column(0.0,D2+1.65,0.48,3.05,0.12)
    s.column(3.5,D2+1.65,0.48,3.05,0.12)
    s.column(7.0,D2+1.65,0.48,3.05,0.12)
    s.steps(F,0.5,w=2.4,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 11.5m/total 12.4m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
