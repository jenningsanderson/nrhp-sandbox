#!/usr/bin/env python3
"""Diamond Point Lookout Cabin (87002493), Tonto National Forest, Tonto Village.
Evidence: Small wood lookout cabin beside steel fire tower: steep gable roof, vertical/board siding, single front window and door, small chimney/stovepipe. Text PDF not digitized; photos viewed (cabin right of tower).
MATCH: Only candidate, dist 15.0m, area 22.8m2 cabin-sized; assumptive nearest. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 3.4m at 161.0deg, v depth 6.8m, front facade at +v.
Stage-5 fix applied (see README). No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="87002493"; NAME="Diamond Point Lookout Cabin"; GERS="86008617-eacb-4be7-a957-2475a95f9c76"
ANG=161.0; EAVE=2.8; TOTAL=4.4; W=3.4; D=6.8
WALL=[0.5, 0.42, 0.32, 1]; ROOF=[0.42, 0.38, 0.34, 1]; ACCENT=[0.25, 0.2, 0.15, 1]; TEXTURE="wood"
ANCHOR=(-111.1928105,34.28765325)
FOOTPRINTS=[{'gersId':'86008617-eacb-4be7-a957-2475a95f9c76','version':1,'outline':[[-111.192805, 34.28762], [-111.192781, 34.287677], [-111.192816, 34.287687], [-111.19284, 34.287629], [-111.192805, 34.28762]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000005760c8ea56cc5bc077d66ebbd024414092921e8656cc5bc0dc679599d22441405089eb1857cc5bc0ff3d78edd22441401557957d57cc5bc0cb30ee06d12441405760c8ea56cc5bc077d66ebbd0244140",-111.1928105,34.28765325)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage-5 fix: small cabin, one door + one front window, stovepipe
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_gable(-W2,W2,-D2,D2,EAVE,TOTAL,axis='v',over=0.3)
    s.win(F,0.30,0.95,0.12,2.35,'door')
    s.win(F,0.74,0.85,1.05,2.25,'rect')
    s.win(Lf,0.5,0.8,1.05,2.2,'rect'); s.win(Rt,0.5,0.8,1.05,2.2,'rect')
    s.cyl(W2*0.4,-1.2,TOTAL-0.8,TOTAL+0.5,0.08,mat='accent',seg=8)  # stovepipe
    s.box(-1.15,-0.05,D2,D2+0.55,0,0.18,mat='trim')  # single low step
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 2.8m/total 4.4m from nomination description + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
