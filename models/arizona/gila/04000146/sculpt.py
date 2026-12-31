#!/usr/bin/env python3
"""Miller, Pryor, House (04000146), 3800 AZ 87, Pine.
Evidence: 1898 sandstone house approx 36x34 ft, T/cross-wing double-gable facade giving dormer impression, composition shingles, full-width post-and-beam front porch (replacement), bay window south side, fixed glass windows replacing dual sets. Photos viewed (looking west).
MATCH: Score 39.0, dist 1.0m, area 124.8m2 vs documented ~114m2; margin 7.8 over 6.9m2 shed. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 11.3m at 89.4deg, v depth 11.1m, front facade at +v.
Stage-5 fix applied (see README). No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="04000146"; NAME="Miller, Pryor, House"; GERS="64dcc067-2093-41e9-ae03-c69047380c7c"
ANG=89.4; EAVE=3.6; TOTAL=6.4; W=11.3; D=11.1
WALL=[0.72, 0.6, 0.45, 1]; ROOF=[0.45, 0.42, 0.4, 1]; ACCENT=[0.25, 0.2, 0.15, 1]; TEXTURE="stone"
ANCHOR=(-111.45507448,34.38551623)
FOOTPRINTS=[{'gersId':'64dcc067-2093-41e9-ae03-c69047380c7c','version':2,'outline':[[-111.4551341, 34.3855677], [-111.4551355, 34.3854659], [-111.4550148, 34.3854647], [-111.4550135, 34.3855666], [-111.4551341, 34.3855677]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000d7b2c6ea20dd5bc06df24a485a314140e9efa5f020dd5bc0921c55f2563141408b4c65f61edd5bc0982144e856314140446ff1f01edd5bc007b7103f5a314140d7b2c6ea20dd5bc06df24a485a314140",-111.45507448,34.38551623)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage-5 fix: T-plan cross wings, not dormers on a plain side-gable
    s.walls(-5.2,5.2,-D2,1.2,0,EAVE)
    s.roof_gable(-5.2,5.2,-D2,1.2,EAVE,TOTAL,axis='u',over=0.3)
    for u0,u1 in ((-5.2,-1.3),(1.3,5.2)):
        s.walls(u0,u1,1.2,4.3,0,EAVE)
        s.roof_gable(u0,u1,1.2,4.3,EAVE,TOTAL,axis='v',over=0.25)  # double-gable facade
        seg=((u0,4.3),(u1,4.3)); s.win(seg,0.5,1.1,0.95,2.9,'rect')
        s.win(seg,0.5,0.7,4.3,5.4,'rect')  # gable window
    s.win(((-1.3,1.2),(1.3,1.2)),0.5,1.15,0.12,2.55,'door')  # single centre door
    for t in (0.25,0.6):
        s.win(Lf,t,0.95,0.95,2.9,'rect')
    # south bay window on east/south side, inside footprint width
    s.box(5.2,5.62,-2.2,0.8,0.35,3.0,mat='wall')
    s.pyramid(5.35,-0.7,0.55,1.75,3.0,3.55,mat='roof')
    s.win(((5.63,-2.0),(5.63,0.6)),0.5,1.7,0.95,2.7,'rect')
    s.win(Rt,0.82,0.95,0.95,2.9,'rect')
    # full-width replacement porch across cross wings
    s.box(-5.4,5.4,4.3,5.5,0.1,0.28,mat='trim')
    s.roof_shed_v(-5.4,5.4,4.2,5.6,3.25,2.9,over=0.12)
    [s.column(u,5.35,0.28,2.9,0.09) for u in (-5.1,-2.6,0,2.6,5.1)]
    s.steps(((-5.4,5.5),(5.4,5.5)),0.5,w=1.8,top=0.3,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 6.4m from nomination description + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
