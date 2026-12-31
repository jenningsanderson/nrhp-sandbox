#!/usr/bin/env python3
"""Hope Lutheran Church (78000838), 310 S. 3rd St., Westcliffe.
Evidence (text+photos): 1917 rectangular handmade concrete-block church 35x75 ft facing east, brick quoins, cross-gabled roof, brick chimney west end, 96-ft tower with circular stained-glass window, barred belfry, cross-gabled belfry roof and cross; 14 stained-glass windows, 3 per side + large 3-panel window. Photo 1 viewed: tall spired tower.
MATCH: nearest 10.9m assumptive; 2nd 13m 8.5x20.8 rejected on width (text 35ft=10.7m); chosen GERS b5e753c9-6cc7-4806-9458-21fbeabf6851 v2 score29.1 dist10.9m area152.4m2. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 10.6m at 0.0deg, v depth 15.8m, front facade at +v (street side inference where not documented).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='78000838'; NAME='Hope Lutheran Church'; GERS='b5e753c9-6cc7-4806-9458-21fbeabf6851'
ANG=0.0; EAVE=6.5; TOTAL=29.3; W=10.6; D=15.8
WALL=[0.88, 0.82, 0.72, 1]; ROOF=[0.35, 0.35, 0.38, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='concrete block'
ANCHOR=(-105.46802600000001, 38.13231033333333)
FOOTPRINTS=[{"gersId":'b5e753c9-6cc7-4806-9458-21fbeabf6851',"version":2,"outline":[[-105.468045, 38.132324], [-105.468077, 38.132324], [-105.468077, 38.132232], [-105.467956, 38.132232], [-105.467956, 38.132375], [-105.468045, 38.132375], [-105.468045, 38.132324]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000070000009b030473f45d5ac0ea3c2afeef104340a0c03bf9f45d5ac0ea3c2afeef104340a0c03bf9f45d5ac00abe69faec104340e3fdb8fdf25d5ac00abe69faec104340e3fdb8fdf25d5ac06de7fba9f11043409b030473f45d5ac06de7fba9f11043409b030473f45d5ac0ea3c2afeef104340',-105.46802600000001,38.13231033333333)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_gable(-W2,W2,-D2,D2,EAVE,9.1,axis="v",over=0.4)
    s.prism([(-1.2,D2-2.4),(1.2,D2-2.4),(1.2,D2+0.35),(-1.2,D2+0.35)],0,29.3,mat="wall",cap="wall")  # front tower
    s.pyramid(0,D2-1.0,1.4,1.65,27.7,29.3,mat="roof")
    # Stage 2: openings/features
    s.win(F,0.12,1.25,0.9,6.05,"arch")
    s.win(F,0.5,1.7,0.12,2.90,"door")
    s.win(F,0.88,1.25,0.9,6.05,"arch")
    s.win(Bk,0.12,1.05,0.9,6.05,"arch")
    s.win(Bk,0.88,1.05,0.9,6.05,"arch")
    s.win(Lf,0.18,1.0,0.9,6.05,"arch"); s.win(Rt,0.18,1.0,0.9,6.05,"arch")
    s.win(Lf,0.393,1.0,0.9,6.05,"arch"); s.win(Rt,0.393,1.0,0.9,6.05,"arch")
    s.win(Lf,0.607,1.0,0.9,6.05,"arch"); s.win(Rt,0.607,1.0,0.9,6.05,"arch")
    s.win(Lf,0.82,1.0,0.9,6.05,"arch"); s.win(Rt,0.82,1.0,0.9,6.05,"arch")
    s.win(((-1.1,D2+0.36),(1.1,D2+0.36)),0.5,1.0,24.7,27.1,"arch")  # belfry opening
    s.win(((-1.1,D2+0.36),(1.1,D2+0.36)),0.5,1.5,0.12,2.9,"door")
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat="trim",off=0.07)  # foundation/watertable
    s.chimney(3.9,0,6.9,9.7,0.8)
    s.prism([(-0.09,D2-1.25),(0.09,D2-1.25),(0.09,D2-1.05),(-0.09,D2-1.05)],29.2,30.4,mat="trim",cap="trim")  # cross upright
    s.prism([(-0.42,D2-1.25),(0.42,D2-1.25),(0.42,D2-1.05),(-0.42,D2-1.05)],29.8,29.9,mat="trim",cap="trim")  # cross arm
    s.steps(F,0.5,w=2.4,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.5m/total 29.3m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
