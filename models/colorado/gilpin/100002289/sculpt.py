#!/usr/bin/env python3
"""Bain Cabin (100002289), 501 Shoshoni Camp Rd., Rollinsville.
Evidence (text-only (Photos PDF not digitized)): 1935 one-story stone cabin 16x24ft rectangular east-west, side-gable roof log rafters exposed, log-stacked gable ends, hand-stacked uncut mortared local stone walls, north rear no fenestration stone fireplace chimney near west end, west two large picture windows, south front chamfered SW corner picture window, wood deck west half, French door, sliding/fixed windows east, two small east additions (shed + plywood gable bathroom) not modelled in detail. Photos PDF not digitized.
MATCH: score38.7 dist1.3m sole candidate; footprint 11.1x7.4m vs cabin 7.3x4.9m+deck/additions, oversize flagged.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u=11.1m at -157.7deg, v=7.4m, front at +v unless noted in build.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="100002289"; NAME='Bain Cabin'; GERS="161d4387-3e02-4e09-8be3-a3a2b1d3e1be"
ANG=-157.7; EAVE=2.9; TOTAL=4.6; W=11.1; D=7.4
WALL=[0.5, 0.46, 0.4, 1]; ROOF=[0.35, 0.28, 0.22, 1]; ACCENT=[0.4, 0.3, 0.2, 1]; TEXTURE="stone"
ANCHOR=(-105.49252575,39.926336475)
FOOTPRINTS=[
 {'gersId': '161d4387-3e02-4e09-8be3-a3a2b1d3e1be', 'version': 1, 'outline': [[-105.4925696, 39.9262865], [-105.4924489, 39.9263246], [-105.4924819, 39.9263865], [-105.4926026, 39.9263483], [-105.4925696, 39.9262865]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000003ec0a442865f5ac0f81c588e90f64340e01c6448845f5ac07a3df3cd91f64340ce97cdd2845f5ac05b7a34d593f643402c3b0ecd865f5ac0449ac29492f643403ec0a442865f5ac0f81c588e90f64340",-105.49252575,39.926336475)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-W2+1.6,W2-1.2,-D2+0.8,D2-1.0,0,EAVE)
    s.roof_gable(-W2+1.6,W2-1.2,-D2+0.8,D2-1.0,EAVE,TOTAL,axis='u',over=0.4)
    #STAGE2
    s.win(Lf,0.38,1.5,0.8,2.5); s.win(Lf,0.68,1.5,0.8,2.5)
    for t in (0.3,0.72,0.86): s.win(((-W2+1.6,D2-1.0),(W2-1.2,D2-1.0)),t,1.1,1.0,2.4)
    s.win(((-W2+1.6,D2-1.0),(W2-1.2,D2-1.0)),0.52,1.1,0.15,2.25,'door')
    #STAGE3
    s.box(-W2+1.2,0.5,D2-1.0,D2+0.3,0.3,0.5,mat='trim')
    s.rail(((-W2+1.2,D2+0.25),(0.5,D2+0.25)),0.5,1.35,n=10)
    s.chimney(-W2+2.6,-D2+1.1,2.4,5.3,0.9,mat='wall')
    s.walls(W2-1.2,W2,-D2+0.6,D2-0.6,0,2.2,mat='accent'); s.roof_shed_u(W2-1.2,W2,-D2+0.6,D2-0.6,2.7,2.2,over=0.15)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 2.9/total 4.6m inferred one-story cabin.',photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
