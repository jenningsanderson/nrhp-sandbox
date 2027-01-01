#!/usr/bin/env python3
"""Paramount Theater (86002906), 125 Fourth Ave. NE, Austin.
Evidence: NPS nomination Section 7 + Photos PDF viewed. 1920s Spanish Colonial Revival theatre, 2.5 stories concrete, red/tan brick front limestone trim, cream common brick sides/rear, shaped Baroque parapet stone coping, central window in ceramic-tile pseudo-Baroque field, triple-arched stone arcade below, two glazed-tile story bands (lower patterned squares/circles), offset-west entry double doors ticket office black marble, marquee (later). Photo viewed.
MATCH: Named candidate score53.1 dist6.6m area861m2, margin24.4 over adjacent 816m2 block rejected. Deep theatre outline fits.
Frame: u width 19.57m at 177.26deg, v depth 45.91m, front facade at +v, centre offset (-2.73,-3.46).
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="86002906"; NAME='Paramount Theater'; GERS="c4123248-836e-4f73-9fae-dfd7d78a4db6"
ANG=177.26; EAVE=11.5; TOTAL=14.5; W=19.57; D=45.91; CU=-2.73; CV=-3.46
WALL=[0.55, 0.34, 0.26, 1]; ROOF=[0.25, 0.24, 0.23, 1]; ACCENT=[0.82, 0.76, 0.62, 1]; TEXTURE="brick"
ANCHOR=(-92.97362605,43.67018521666666)
FOOTPRINTS=[{'gersId': 'c4123248-836e-4f73-9fae-dfd7d78a4db6', 'version': 1, 'outline': [[-92.9734551, 43.6704185], [-92.9736918, 43.6704185], [-92.9737127, 43.670201], [-92.9737129, 43.6700431], [-92.9737024, 43.6700113], [-92.9734814, 43.6700189], [-92.9734551, 43.6704185]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000f6a79e164d3e57c01211fe45d0d54540895869f7503e57c01211fe45d0d54540ca8c124f513e57c08d5f7825c9d545405f4ce94f513e57c08ab4e8f8c3d545405902df23513e57c0a8b926eec2d54540ea10ee844d3e57c0d899e72dc3d54540f6a79e164d3e57c01211fe45d0d54540",-92.97362605,43.67018521666666)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
# shift frame origin to building centre within footprint
_T0=T
def T(u,v): return _T0(u+CU,v+CV)
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE); s.box(-W2-0.2,W2+0.2,-D2-0.2,D2+0.2,EAVE,EAVE+0.5,mat='wall')
    # Stage 2: openings/features
    for t in (0.18,0.5,0.82): s.win(F,t,1.25,7.6,9.6)
    for t in (0.42,0.56,0.7): s.win(F,t,1.35,0.5,3.6,'arch')
    s.win(F,0.16,2.6,0.2,3.6,'door')
    for t in (0.15,0.35,0.55,0.75,0.92): s.win(Lf,t,1.0,5.5,8.0); s.win(Rt,t,1.0,5.5,8.0)
    # Stage 3: materials/refinement
    s.box(-2.3,2.3,D2,D2+0.28,6.4,12.6,mat='trim'); s.win((( -2.3,D2+0.29),(2.3,D2+0.29)),0.5,1.25,8.2,10.6)
    s.pyramid(0,D2+0.1,W2*0.62,0.55,12.0,14.5,mat='wall')
    s.band(-W2,W2,-D2,D2,4.35,5.15,mat='accent',off=0.1); s.band(-W2,W2,-D2,D2,9.95,10.55,mat='trim',off=0.1)
    for t in (0.1,0.25,0.4,0.6,0.75,0.9): s.win(F,t,0.8,4.45,5.05,'disc')
    s.box(-W2+0.4,1.5,D2,D2+2.3,3.9,5.15,mat='accent'); s.box(-W2+0.4,1.5,D2+2.25,D2+2.45,3.55,5.5,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 11.5m/total 14.5m from nomination dimensions/storeys + photo proportion; Overture height not used as authority.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
