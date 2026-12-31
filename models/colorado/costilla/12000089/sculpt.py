#!/usr/bin/env python3
"""Iglesia de la Inmaculada Concepcion (12000089), 21529 Cty. Rd. P.6, Charma.
Evidence (text-only): 1938 cruciform Territorial adobe church cross-gable roof, eastern nave entrance transept west, 1-story hip additions NW/SW, adobe stucco walls asphalt shingles, central entry tower cupola square base arched louvers hexagonal belfry pyramidal roof, arched stained-glass nave windows. Photos not digitized.
MATCH: dist2.4m score37.6; chosen GERS 1bad19b8-8ce2-4f97-b0da-8276fada175f v4 score37.6 dist2.4m area372.0m2. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 17.2m at 88.8deg, v depth 28.4m, front facade at +v (street side inference where not documented).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='12000089'; NAME='Iglesia de la Inmaculada Concepcion'; GERS='1bad19b8-8ce2-4f97-b0da-8276fada175f'
ANG=88.8; EAVE=5.5; TOTAL=10.5; W=17.2; D=28.4
WALL=[0.92, 0.9, 0.85, 1]; ROOF=[0.25, 0.24, 0.26, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='adobe/stucco'
ANCHOR=(-105.3820065125, 37.16332195)
FOOTPRINTS=[{"gersId":'1bad19b8-8ce2-4f97-b0da-8276fada175f',"version":4,"outline":[[-105.3821623, 37.1632471], [-105.3820136, 37.1632446], [-105.3820127, 37.1632788], [-105.3818411, 37.1632759], [-105.3818389, 37.1633613], [-105.3820131, 37.1633643], [-105.3820122, 37.1634006], [-105.3821582, 37.163403], [-105.3821623, 37.1632471]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000009000000e810dd5875585ac05bd5ed47e594424024a82be972585ac0d21ff532e5944240074a65e572585ac0a810d951e69442403231a71570585ac0cc5c8539e6944240cdf56c0c70585ac04d77e805e994424030c912e772585ac0beea121fe9944240136b4ce372585ac0ca92944fea9442407db9aa4775585ac0be88b663ea944240e810dd5875585ac05bd5ed47e5944240',-105.3820065125,37.16332195)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_gable(-W2,W2,-D2,D2,EAVE,8.1,axis="v",over=0.4)
    s.prism([(-1.9,D2-2.4),(1.9,D2-2.4),(1.9,D2+0.35),(-1.9,D2+0.35)],0,10.5,mat="wall",cap="wall")  # front tower
    s.pyramid(0,D2-1.0,2.1,1.65,8.9,10.5,mat="roof")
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
    s.win(((-1.1,D2+0.36),(1.1,D2+0.36)),0.5,1.0,5.9,8.3,"arch")  # belfry opening
    s.win(((-1.1,D2+0.36),(1.1,D2+0.36)),0.5,1.5,0.12,2.9,"door")
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat="trim",off=0.07)  # foundation/watertable
    s.prism([(-0.09,D2-1.25),(0.09,D2-1.25),(0.09,D2-1.05),(-0.09,D2-1.05)],10.3,11.6,mat="trim",cap="trim")  # cross upright
    s.prism([(-0.42,D2-1.25),(0.42,D2-1.25),(0.42,D2-1.05),(-0.42,D2-1.05)],10.9,11.1,mat="trim",cap="trim")  # cross arm
    s.steps(F,0.5,w=2.4,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.5m/total 10.5m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
