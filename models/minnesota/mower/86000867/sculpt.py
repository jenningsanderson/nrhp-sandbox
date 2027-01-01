#!/usr/bin/env python3
"""Freund Store (86000867), Co. Hwy. 7, Adams.
Evidence: NPS nomination Section 7 + Photos PDF viewed. Freund store+house L complex, wood frame clapboard, cornerboards, corniced moldings, wide frieze paired brackets, sandstone foundation: store two tall stories hipped roof narrow front, symmetrical, intact storefront fluted corner pilasters/finials, display windows, central angled entry glass transom, platform porch; attached house two shorter stories hipped, long side to street, paired windows, central door small gabled portico (original full porch replaced). Photo viewed (store front/side).
MATCH: identity_held assumptive: 564m2 north candidate rejected as church/school complex immediately north per nomination; chosen 118m2 score17.7 dist22.3m fits narrow-front deep store. Attached house not in chosen footprint - omitted and flagged; identity/footprint unverified.
Frame: u width 12.47m at 89.41deg, v depth 9.42m, front facade at +v, centre offset (0.0,-0.0).
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="86000867"; NAME='Freund Store'; GERS="ad412056-f078-4ea4-a4f2-4eb9537b68c0"
ANG=89.41; EAVE=7.8; TOTAL=10.0; W=12.47; D=9.42; CU=0.0; CV=-0.0
WALL=[0.92, 0.9, 0.84, 1]; ROOF=[0.25, 0.24, 0.23, 1]; ACCENT=[0.4, 0.3, 0.22, 1]; TEXTURE="wood"
ANCHOR=(-92.76927055,43.50508375)
FOOTPRINTS=[{'gersId': 'ad412056-f078-4ea4-a4f2-4eb9537b68c0', 'version': 4, 'outline': [[-92.7693297, 43.5050278], [-92.769213, 43.5050269], [-92.7692114, 43.5051397], [-92.7693281, 43.5051406], [-92.7693297, 43.5050278]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000db55a3b23c3157c011493ec0a4c045401daa29c93a3157c0d58cb1b8a4c0454077ad73c23a3157c0a4b4ed6aa8c045403459edab3c3157c0df707a72a8c04540db55a3b23c3157c011493ec0a4c04540",-92.76927055,43.50508375)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
# shift frame origin to building centre within footprint
_T0=T
def T(u,v): return _T0(u+CU,v+CV)
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE); s.roof_hip(-W2,W2,-D2,D2,EAVE,TOTAL,2.6,over=0.4)
    # Stage 2: openings/features
    s.win(F,0.24,2.3,0.75,3.35); s.win(F,0.76,2.3,0.75,3.35); s.win(F,0.5,1.25,0.2,3.1,'door')
    s.win(F,0.3,1.0,4.7,7.1); s.win(F,0.7,1.0,4.7,7.1)
    for t in (0.2,0.45,0.7,0.9): s.win(Rt,t,0.95,4.7,7.0); s.win(Lf,t,0.95,4.7,7.0)
    # Stage 3: materials/refinement
    s.brackets(F,7.75,n=8); s.band(-W2,W2,-D2,D2,3.55,3.95,mat='trim',off=0.1); s.band(-W2,W2,-D2,D2,7.35,7.8,mat='trim',off=0.1)
    for u in (-W2+0.25,W2-0.25): s.column(u,D2+0.12,0.2,3.55,0.14)
    s.box(-W2,W2,D2,D2+1.0,0,0.28,mat='trim'); s.steps(F,0.5,w=1.8,top=0.3,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.8m/total 10.0m from nomination dimensions/storeys + photo proportion; Overture height not used as authority.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
