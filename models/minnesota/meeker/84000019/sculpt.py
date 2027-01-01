#!/usr/bin/env python3
"""Litchfield Opera House (84000019), 136 N. Marshall Ave., Litchfield.
Evidence: NPS nomination Section 7 + Photos PDF viewed. One-story Renaissance Revival opera house/community building 52x107ft, soft yellow local clay brick running bond contrasting red brick/red terracotta patterns on two elevations; rusticated/striped lower wall, arched openings with circular/wreath terracotta ornaments, pedimented entrance bay dated 1900 with LITCHFIELD lettering, hipped roof with finials, raised rear stage block. Historic photo viewed.
MATCH: Named candidate score61.9 dist3.1m area459m2, margin52.5; 31x15m outline converges with documented 107x52ft. Identity confident.
Frame: u width 14.64m at -90.0deg, v depth 31.18m, front facade at +v, centre offset (0.0,0.0).
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="84000019"; NAME='Litchfield Opera House'; GERS="dbf58be6-6a14-4391-a334-681c303d5fab"
ANG=-90.0; EAVE=6.2; TOTAL=8.0; W=14.64; D=31.18; CU=0.0; CV=0.0
WALL=[0.82, 0.72, 0.5, 1]; ROOF=[0.45, 0.46, 0.48, 1]; ACCENT=[0.55, 0.3, 0.24, 1]; TEXTURE="brick"
ANCHOR=(-94.5262867,45.1272917)
FOOTPRINTS=[{'gersId': 'dbf58be6-6a14-4391-a334-681c303d5fab', 'version': 2, 'outline': [[-94.5260882, 45.1273579], [-94.5264852, 45.1273579], [-94.5264852, 45.1272255], [-94.5260882, 45.1272255], [-94.5260882, 45.1273579]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000f073d76daba157c091b17f434d904640fef4faeeb1a157c091b17f434d904640fef4faeeb1a157c0cfdbd8ec48904640f073d76daba157c0cfdbd8ec48904640f073d76daba157c091b17f434d904640",-94.5262867,45.1272917)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
# shift frame origin to building centre within footprint
_T0=T
def T(u,v): return _T0(u+CU,v+CV)
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE); s.roof_hip(-W2,W2,-D2,D2,EAVE,TOTAL,4.5,over=0.35)
    s.walls(-W2,-W2+8,-D2+1,D2-1,EAVE-0.5,7.6); s.roof_hip(-W2,-W2+8,-D2+1,D2-1,7.6,8.8,2.5,over=0.25)
    # Stage 2: openings/features
    for t in (0.14,0.32,0.68,0.86): s.win(F,t,1.6,1.0,4.6,'arch')
    s.win(F,0.5,2.2,0.2,3.6,'door')
    for t in (0.12,0.3,0.5,0.7,0.88): s.win(Rt,t,1.4,1.2,4.4,'arch'); s.win(Lf,t,1.4,1.2,4.4,'arch')
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,0.4,2.2,mat='accent',off=0.05); s.band(-W2,W2,-D2,D2,5.7,6.2,mat='trim',off=0.1)
    for t in (0.14,0.32,0.5,0.68,0.86): s.win(F,t,0.85,4.95,5.8,'disc')
    s.box(-3.2,3.2,D2,D2+0.25,6.2,6.7,mat='trim'); s.pyramid(0,D2+0.1,3.4,0.5,6.7,8.0,mat='wall')
    s.column(0,D2+0.1,8.0,9.0,0.09,mat='trim'); s.steps(F,0.5,w=3.0,top=0.4,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.2m/total 8.0m from nomination dimensions/storeys + photo proportion; Overture height not used as authority.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
