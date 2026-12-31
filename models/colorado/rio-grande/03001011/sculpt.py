#!/usr/bin/env python3
"""First Methodist Episcopal Church (03001011), 215 Washington St., Monte Vista.
Evidence (text+photos): 1922 two-story Prairie/Queen Anne church 78x86-6ft raised stone basement dark tapestry brick light stone/concrete trim, near-level roof behind stepped/crenellated parapet stone coping, 1/1 sash concrete sills; 1904 parsonage south not modelled. Photo 1 viewed: large brick church block parapet.
MATCH: REJECT nearest 313m2 (parsonage-scale); 2nd 664m2 dist18.5m dims match text; chosen GERS aecde948-e500-422d-b18c-e12c1a4b45aa v2 score21.5 dist18.5m area664.1m2. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 27.2m at 179.3deg, v depth 24.3m, front facade at +v (street side inference where not documented).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='03001011'; NAME='First Methodist Episcopal Church'; GERS='aecde948-e500-422d-b18c-e12c1a4b45aa'
ANG=179.3; EAVE=8.5; TOTAL=9.4; W=27.2; D=24.3
WALL=[0.45, 0.22, 0.18, 1]; ROOF=[0.25, 0.24, 0.26, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='brick'
ANCHOR=(-106.14861132499999, 37.57896205)
FOOTPRINTS=[{"gersId":'aecde948-e500-422d-b18c-e12c1a4b45aa',"version":2,"outline":[[-106.1484553, 37.5790703], [-106.1487637, 37.5790735], [-106.1487674, 37.5788538], [-106.1484589, 37.5788506], [-106.1484553, 37.5790703]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000005000000be9aa84a80895ac0de4ac0f91eca42403f952e5885895ac0793d98141fca4240806db36785895ac029159ee117ca42403513c25980895ac08f22c6c617ca4240be9aa84a80895ac0de4ac0f91eca4240',-106.14861132499999,37.57896205)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.prism([(-W2,-D2),(W2,-D2),(W2,D2),(-W2,D2)],EAVE,TOTAL,mat="roof",cap="roof")
    # Stage 2: openings/features
    s.win(F,0.12,1.05,0.9,3.8,"arch")
    s.win(F,0.272,1.05,0.9,3.8,"arch")
    s.win(F,0.424,1.05,0.9,3.8,"arch")
    s.win(F,0.576,1.05,0.9,3.8,"arch")
    s.win(F,0.728,1.05,0.9,3.8,"arch")
    s.win(F,0.88,1.05,0.9,3.8,"arch")
    s.win(Bk,0.12,1.05,0.9,3.8,"arch")
    s.win(Bk,0.31,1.05,0.9,3.8,"arch")
    s.win(Bk,0.5,1.05,0.9,3.8,"arch")
    s.win(Bk,0.69,1.05,0.9,3.8,"arch")
    s.win(Bk,0.88,1.05,0.9,3.8,"arch")
    s.win(Lf,0.18,1.0,0.9,3.8,"arch"); s.win(Rt,0.18,1.0,0.9,3.8,"arch")
    s.win(Lf,0.308,1.0,0.9,3.8,"arch"); s.win(Rt,0.308,1.0,0.9,3.8,"arch")
    s.win(Lf,0.436,1.0,0.9,3.8,"arch"); s.win(Rt,0.436,1.0,0.9,3.8,"arch")
    s.win(Lf,0.564,1.0,0.9,3.8,"arch"); s.win(Rt,0.564,1.0,0.9,3.8,"arch")
    s.win(Lf,0.692,1.0,0.9,3.8,"arch"); s.win(Rt,0.692,1.0,0.9,3.8,"arch")
    s.win(Lf,0.82,1.0,0.9,3.8,"arch"); s.win(Rt,0.82,1.0,0.9,3.8,"arch")
    s.win(F,0.12,1.05,5.25,8.05,"arch")
    s.win(F,0.272,1.05,5.25,8.05,"arch")
    s.win(F,0.424,1.05,5.25,8.05,"arch")
    s.win(F,0.576,1.05,5.25,8.05,"arch")
    s.win(F,0.728,1.05,5.25,8.05,"arch")
    s.win(F,0.88,1.05,5.25,8.05,"arch")
    s.win(Bk,0.12,1.05,5.25,8.05,"arch")
    s.win(Bk,0.31,1.05,5.25,8.05,"arch")
    s.win(Bk,0.5,1.05,5.25,8.05,"arch")
    s.win(Bk,0.69,1.05,5.25,8.05,"arch")
    s.win(Bk,0.88,1.05,5.25,8.05,"arch")
    s.win(Lf,0.18,1.0,5.25,8.05,"arch"); s.win(Rt,0.18,1.0,5.25,8.05,"arch")
    s.win(Lf,0.308,1.0,5.25,8.05,"arch"); s.win(Rt,0.308,1.0,5.25,8.05,"arch")
    s.win(Lf,0.436,1.0,5.25,8.05,"arch"); s.win(Rt,0.436,1.0,5.25,8.05,"arch")
    s.win(Lf,0.564,1.0,5.25,8.05,"arch"); s.win(Rt,0.564,1.0,5.25,8.05,"arch")
    s.win(Lf,0.692,1.0,5.25,8.05,"arch"); s.win(Rt,0.692,1.0,5.25,8.05,"arch")
    s.win(Lf,0.82,1.0,5.25,8.05,"arch"); s.win(Rt,0.82,1.0,5.25,8.05,"arch")
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.55,EAVE,mat="trim",off=0.1)
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat="trim",off=0.07)  # foundation/watertable
    s.band(-W2,W2,-D2,D2,4.07,4.30,mat="trim",off=0.06)
    s.steps(F,0.5,w=2.4,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.5m/total 9.4m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
