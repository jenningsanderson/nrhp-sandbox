#!/usr/bin/env python3
"""Gates, J. M., House (86001140), 714 E. Oak St., Kingman.
Evidence: 1915 Bungalow wood house 50x25ft 1 story clapboard, medium gable asphalt shingles open carved rafter ends, 1/1 double-hung discrete, corner entry steps up covered shed roof open eave, west porch house roof extends over, enclosed north porch. Form read; photo render truncated, form description used.
MATCH: Ambiguous: chosen 274.5m2 dist10.8m NW of point (Kingman offset pattern, cf Brown/Carr north-side Oak St) score29.2 assumptive identity_held; rivals 84.5m2 south across street and 95.3m2 east rejected on position despite closer area to 50x25ft. Footprint likely merged/too-big, flagged. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 17.9m at 74.9deg, v depth 15.8m, front facade at +v unless noted in stage-3 comments.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="86001140"; NAME="Gates, J. M., House"; GERS="6e521da6-76f6-450e-9772-0a0bb3ed2e7e"
ANG=74.9; EAVE=3.9; TOTAL=6.3; W=17.9; D=15.8
WALL=[0.78, 0.74, 0.66, 1]; ROOF=[0.46, 0.43, 0.4, 1]; ACCENT=[0.34, 0.29, 0.24, 1]; TEXTURE="clapboard"
ANCHOR=(-114.04721090,35.18944648)
FOOTPRINTS=[
 {'gersId': '6e521da6-76f6-450e-9772-0a0bb3ed2e7e', 'version': 4, 'outline': [[-114.0472697, 35.189507], [-114.0473171, 35.1893627], [-114.0471495, 35.1893259], [-114.0470984, 35.1894813], [-114.0472135, 35.1895065], [-114.0472172, 35.1894955], [-114.0472697, 35.189507]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000dfe57d7706835cc079aeefc341984140a9424d3e07835cc087ca75093d9841407521567f04835cc09464c2d43b98414069ec01a903835cc00e5a59ec40984140809bc58b05835cc091f0bdbf41984140c2734a9b05835cc09d9e776341984140dfe57d7706835cc079aeefc341984140",-114.04721090,35.18944648)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-7.6,D2),(7.6,D2)); Bk=((7.6,-3.8),(-7.6,-3.8)); Lf=((-7.6,-3.8),(-7.6,D2)); Rt=((7.6,D2),(7.6,-3.8))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-7.6,7.6,-3.8,D2,0,EAVE)  # documented 50x25ft core
    s.roof_gable(-7.6,7.6,-3.8,D2,EAVE,TOTAL,axis='u',over=0.45)
    # Stage 2: openings/features (on modelled walls)
    s.win(F,0.25,1.0,1.05,2.9,'rect')
    s.win(F,0.75,1.0,1.05,2.9,'rect')
    s.win(F,0.18,1.15,0.25,2.45,'door')
    s.win(Lf,0.25,1.0,1.05,2.9,'rect')
    s.win(Lf,0.5,1.0,1.05,2.9,'rect')
    s.win(Lf,0.75,1.0,1.05,2.9,'rect')
    s.win(Rt,0.25,1.0,1.05,2.9,'rect')
    s.win(Rt,0.5,1.0,1.05,2.9,'rect')
    s.win(Rt,0.75,1.0,1.05,2.9,'rect')
    s.win(Bk,0.33,1.0,1.05,2.9,'rect')
    s.win(Bk,0.67,1.0,1.05,2.9,'rect')
    # Stage 3: materials/refinement + documented features
    s.chimney(3.8,0,5.0,6.8,0.65)
    # Stage 5 fix: documented 50x25 core; remainder low enclosed porch/addition
    s.walls(-W2,W2,-D2,-3.8,0,2.65,mat='wall')  # enclosed north porch / merged remainder, low
    s.roof_shed_v(-W2,W2,-D2,-3.8,2.65,3.15,over=0.15)
    s.brackets(F,3.85,n=12)  # carved rafter ends
    seg=((-7.6,D2),(-3.0,D2))
    s.win(seg,0.35,1.25,0.5,2.85,'door')  # corner entry
    s.roof_shed_v(-8.0,-2.6,D2-0.2,D2+2.3,3.75,3.1,over=0.18)  # shed cover over corner entry/west porch
    for u in (-7.5,-3.1): s.column(u,D2+2.05,0.5,3.2,0.14,mat='accent')
    s.steps(seg,0.35,w=2.0,top=0.5,n=3)
    for t in (0.3,0.52,0.74,0.9): s.win(F,t,1.0,1.05,2.9)  # 1/1 rhythm on core front
    for h in (1.3,2.1,2.9): s.band(-7.6,7.6,-3.8,D2,h,h+0.09,mat='accent',off=0.03)  # clapboard
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.9m/total 6.3m from nomination form stories + photo proportion; Overture height 4.447862148284912 not relied on.",photo_credit="NRHP nomination Photos PDF / inventory form")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
