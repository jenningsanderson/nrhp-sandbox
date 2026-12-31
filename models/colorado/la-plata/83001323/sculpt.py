#!/usr/bin/env python3
"""Colorado Ute Power Plant (83001323), 14th St. and Animas River, Durango.
Evidence (text+photos): Two-story Mission Style power plant, stepped gable north flanked by bell tower to ridge height + smaller tower, pyramidal tower roof/finial, 3 arched windows each tower side, stucco masonry, rectilinear windows; boundary 132x108ft. Photo 1 viewed: stepped parapet + towers.
MATCH: nearest 20.3m assumptive named Powerhouse Science Centre; chosen GERS 862696e6-68c0-43c5-b141-9998e117bb81 v3 score19.7 dist20.3m area786.5m2. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 21.6m at 163.4deg, v depth 42.3m, front facade at +v (street side inference where not documented).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='83001323'; NAME='Colorado Ute Power Plant'; GERS='862696e6-68c0-43c5-b141-9998e117bb81'
ANG=163.4; EAVE=8.5; TOTAL=11.0; W=21.6; D=42.3
WALL=[0.92, 0.9, 0.85, 1]; ROOF=[0.62, 0.36, 0.28, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='stucco'
ANCHOR=(-107.87997765, 37.27879613)
FOOTPRINTS=[{"gersId":'862696e6-68c0-43c5-b141-9998e117bb81',"version":3,"outline":[[-107.8800957, 37.2787105], [-107.8801375, 37.2785831], [-107.8799696, 37.2785481], [-107.8798634, 37.2788507], [-107.8798536, 37.2788484], [-107.879832, 37.2789091], [-107.8798981, 37.2789229], [-107.8799013, 37.278914], [-107.8800707, 37.27895], [-107.8801546, 37.2787245], [-107.8800957, 37.2787105]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000b0000006a36ea7c53f85ac0a24621c9aca34240ed9e3c2c54f85ac0f1db6b9ca8a34240595e036c51f85ac075eed176a7a34240a2fc93ae4ff85ac0bd7b3661b1a34240255179854ff85ac05e45eb4db1a342405a7ee02a4ff85ac045871b4bb3a3424001d41e4050f85ac080cddebeb3a342404ecd8a4d50f85ac0c2323674b3a34240beaa0e1453f85ac00f9c33a2b4a34240229bf57354f85ac0070c923eada342406a36ea7c53f85ac0a24621c9aca34240',-107.87997765,37.27879613)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_gable(-W2,W2,-D2,D2,EAVE,11.1,axis="v",over=0.4)
    s.prism([(-2.1,D2-2.4),(2.1,D2-2.4),(2.1,D2+0.35),(-2.1,D2+0.35)],0,12.0,mat="wall",cap="wall")  # front tower
    s.pyramid(0,D2-1.0,2.4,1.65,10.4,12.0,mat="roof")
    # Stage 2: openings/features
    s.win(F,0.12,1.25,0.9,3.8,"arch")
    s.win(F,0.31,1.25,0.9,3.8,"arch")
    s.win(F,0.5,1.7,0.12,2.90,"door")
    s.win(F,0.69,1.25,0.9,3.8,"arch")
    s.win(F,0.88,1.25,0.9,3.8,"arch")
    s.win(Bk,0.12,1.05,0.9,3.8,"arch")
    s.win(Bk,0.373,1.05,0.9,3.8,"arch")
    s.win(Bk,0.627,1.05,0.9,3.8,"arch")
    s.win(Bk,0.88,1.05,0.9,3.8,"arch")
    s.win(Lf,0.18,1.0,0.9,3.8,"arch"); s.win(Rt,0.18,1.0,0.9,3.8,"arch")
    s.win(Lf,0.308,1.0,0.9,3.8,"arch"); s.win(Rt,0.308,1.0,0.9,3.8,"arch")
    s.win(Lf,0.436,1.0,0.9,3.8,"arch"); s.win(Rt,0.436,1.0,0.9,3.8,"arch")
    s.win(Lf,0.564,1.0,0.9,3.8,"arch"); s.win(Rt,0.564,1.0,0.9,3.8,"arch")
    s.win(Lf,0.692,1.0,0.9,3.8,"arch"); s.win(Rt,0.692,1.0,0.9,3.8,"arch")
    s.win(Lf,0.82,1.0,0.9,3.8,"arch"); s.win(Rt,0.82,1.0,0.9,3.8,"arch")
    s.win(F,0.12,1.25,5.25,8.05,"arch")
    s.win(F,0.31,1.25,5.25,8.05,"arch")
    s.win(F,0.5,1.25,5.25,8.05,"arch")
    s.win(F,0.69,1.25,5.25,8.05,"arch")
    s.win(F,0.88,1.25,5.25,8.05,"arch")
    s.win(Bk,0.12,1.05,5.25,8.05,"arch")
    s.win(Bk,0.373,1.05,5.25,8.05,"arch")
    s.win(Bk,0.627,1.05,5.25,8.05,"arch")
    s.win(Bk,0.88,1.05,5.25,8.05,"arch")
    s.win(Lf,0.18,1.0,5.25,8.05,"arch"); s.win(Rt,0.18,1.0,5.25,8.05,"arch")
    s.win(Lf,0.308,1.0,5.25,8.05,"arch"); s.win(Rt,0.308,1.0,5.25,8.05,"arch")
    s.win(Lf,0.436,1.0,5.25,8.05,"arch"); s.win(Rt,0.436,1.0,5.25,8.05,"arch")
    s.win(Lf,0.564,1.0,5.25,8.05,"arch"); s.win(Rt,0.564,1.0,5.25,8.05,"arch")
    s.win(Lf,0.692,1.0,5.25,8.05,"arch"); s.win(Rt,0.692,1.0,5.25,8.05,"arch")
    s.win(Lf,0.82,1.0,5.25,8.05,"arch"); s.win(Rt,0.82,1.0,5.25,8.05,"arch")
    s.win(((-1.1,D2+0.36),(1.1,D2+0.36)),0.5,1.0,7.4,9.8,"arch")  # belfry opening
    s.win(((-1.1,D2+0.36),(1.1,D2+0.36)),0.5,1.5,0.12,2.9,"door")
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat="trim",off=0.07)  # foundation/watertable
    s.band(-W2,W2,-D2,D2,4.07,4.30,mat="trim",off=0.06)
    s.steps(F,0.5,w=2.4,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.5m/total 11.0m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
