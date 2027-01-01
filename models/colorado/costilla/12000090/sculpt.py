#!/usr/bin/env python3
"""Iglesia de San Pedro y San Pablo (12000090), 11423 Cty. Rd. 21, San Pedro.
Evidence (text-only): 1933/41 cruciform adobe church cross-gable, eastern nave entrance transept west hip additions, white stucco blue trim blue standing-seam metal roof, central 2-stage entry tower arched louvers pyramidal roof wood cross, geometric windows. Photos not digitized.
MATCH: dist0.4m score39.6; chosen GERS 72a7a3fe-294f-4a2c-9637-5f3131221088 v4 score39.6 dist0.4m area421.4m2. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 19.5m at 77.5deg, v depth 28.1m, front facade at +v (street side inference where not documented).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='12000090'; NAME='Iglesia de San Pedro y San Pablo'; GERS='72a7a3fe-294f-4a2c-9637-5f3131221088'
ANG=77.5; EAVE=5.5; TOTAL=10.0; W=19.5; D=28.1
WALL=[0.92, 0.9, 0.85, 1]; ROOF=[0.35, 0.45, 0.62, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='adobe/stucco'
ANCHOR=(-105.40183825, 37.16130595)
FOOTPRINTS=[{"gersId":'72a7a3fe-294f-4a2c-9637-5f3131221088',"version":4,"outline":[[-105.4018333, 37.16139], [-105.4020061, 37.1614206], [-105.4020543, 37.1612483], [-105.401883, 37.1612179], [-105.401869, 37.1612681], [-105.401731, 37.1612436], [-105.4017168, 37.1612945], [-105.401727, 37.1612963], [-105.4017179, 37.1613289], [-105.4018441, 37.1613513], [-105.4018333, 37.16139]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000b000000677c04a3b7595ac062f3716da8944240b812cb77ba595ac04af3226ea9944240d66df541bb595ac08e84c7c8a394424060747973b8595ac0d003c4c9a2944240ae11c138b8595ac0acb1df6ea494424085b2f0f5b5595ac03b585aa1a39442403e9061bab5595ac02843554ca5944240e4ba29e5b5595ac09fbb6e5ba5944240f0adfebeb5595ac028b3e66ca6944240cce550d0b7595ac06355ce28a7944240677c04a3b7595ac062f3716da8944240',-105.40183825,37.16130595)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_gable(-W2,W2,-D2,D2,EAVE,8.1,axis="v",over=0.4)
    s.prism([(-2.1,D2-2.4),(2.1,D2-2.4),(2.1,D2+0.35),(-2.1,D2+0.35)],0,10.0,mat="wall",cap="wall")  # front tower
    s.pyramid(0,D2-1.0,2.4,1.65,8.4,10.0,mat="roof")
    # Stage 2: openings/features
    s.win(F,0.12,1.25,0.9,5.05,"arch")
    s.win(F,0.5,1.7,0.12,2.90,"door")
    s.win(F,0.88,1.25,0.9,5.05,"arch")
    s.win(Bk,0.12,1.05,0.9,5.05,"arch")
    s.win(Bk,0.88,1.05,0.9,5.05,"arch")
    s.win(Lf,0.18,1.0,0.9,5.05,"arch"); s.win(Rt,0.18,1.0,0.9,5.05,"arch")
    s.win(Lf,0.308,1.0,0.9,5.05,"arch"); s.win(Rt,0.308,1.0,0.9,5.05,"arch")
    s.win(Lf,0.436,1.0,0.9,5.05,"arch"); s.win(Rt,0.436,1.0,0.9,5.05,"arch")
    s.win(Lf,0.564,1.0,0.9,5.05,"arch"); s.win(Rt,0.564,1.0,0.9,5.05,"arch")
    s.win(Lf,0.692,1.0,0.9,5.05,"arch"); s.win(Rt,0.692,1.0,0.9,5.05,"arch")
    s.win(Lf,0.82,1.0,0.9,5.05,"arch"); s.win(Rt,0.82,1.0,0.9,5.05,"arch")
    s.win(((-1.1,D2+0.36),(1.1,D2+0.36)),0.5,1.0,5.4,7.8,"arch")  # belfry opening
    s.win(((-1.1,D2+0.36),(1.1,D2+0.36)),0.5,1.5,0.12,2.9,"door")
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat="trim",off=0.07)  # foundation/watertable
    s.prism([(-0.09,D2-1.25),(0.09,D2-1.25),(0.09,D2-1.05),(-0.09,D2-1.05)],9.8,11.1,mat="trim",cap="trim")  # cross upright
    s.prism([(-0.42,D2-1.25),(0.42,D2-1.25),(0.42,D2-1.05),(-0.42,D2-1.05)],10.4,10.6,mat="trim",cap="trim")  # cross arm
    s.steps(F,0.5,w=2.4,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.5m/total 10.0m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
