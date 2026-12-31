#!/usr/bin/env python3
"""McGinnis, J. S., Building (82000340), 1st and Commercial Sts., Glenns Ferry, Idaho.
Evidence read/viewed: NPS nomination Section 7 + photos (see README).
One-story concrete McGinnis Building with brick-veneer facade and concrete trim: three shops 50 ft deep, one double-wide, in 70 ft quadrisected frontage; brick pilasters with plain concrete capitals and dropped tabs, centered inset entries in single fronts, plate-glass display windows, mezzanine strips, row of four narrow lateral outset-header rectangles above, two outermost bays low-peaked pediment-like parapet forms with concrete coping. Photo viewed from east at SW corner of First & Commercial.
MATCH: Nearest 18.9 m (score 21.1) but dimensions are decisive: 21.3x14.7 m = documented 70x50 ft almost exactly - assumptive-by-distance, high dimensional confidence. Rejected 117 m2 block north and 1185/1138 m2 merged blocks east/west.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 106deg.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="82000340"; NAME='McGinnis, J. S., Building'; GERS="61a4a3d7-0ce7-4016-bf75-2fd0b843c705"
ANG=106; EAVE=4.9; TOTAL=5.5; W=21.2; D=14.7
WALL=[0.55, 0.34, 0.26, 1]; ROOF=[0.4, 0.37, 0.34, 1]; ACCENT=[0.82, 0.76, 0.66, 1]; TEXTURE="brick"
ANCHOR=(-115.3005354,42.9540453)
FOOTPRINTS=[
 {'gersId': '61a4a3d7-0ce7-4016-bf75-2fd0b843c705', 'version': 4, 'outline': [[-115.3004377, 42.9539855], [-115.3005076, 42.9541704], [-115.300682, 42.9541351], [-115.3006122, 42.9539502], [-115.3004377, 42.9539855]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000012ff0b5f3ad35cc0daad65321c7a4540c48c3a843bd35cc0d7677341227a4540bc1fb75f3ed35cc09c3b5519217a4540d5f1f33a3dd35cc09f81470a1b7a454012ff0b5f3ad35cc0daad65321c7a4540",-115.3005354,42.9540453)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.box(-W2-0.12,W2+0.12,-D2-0.12,D2+0.12,EAVE,5.15,mat='roof')
    # openings/features
    F=((-W2,-D2),(W2,-D2))
    for c in (-7.95,-2.65,5.3):
        s.win(F,(c+W2)/W,1.2,0.25,3.0,'door')
        for du in (-1.85,1.85): s.win(F,(c+du+W2)/W,2.3,0.5,3.0,'rect')
        s.win(F,(c+W2)/W,4.6,3.25,3.95,'rect')
    # refinement
    for u in (-W2,-5.3,0,10.6-5.3,W2): s.box(u-0.3,u+0.3,-D2-0.24,-D2+0.05,0,4.25,mat='wall')
    for c in (-7.95,-2.65,2.65,7.95): s.box(c-1.7,c+1.7,-D2-0.16,-D2+0.02,4.35,4.75,mat='accent')
    for c in (-7.95,7.95): s.pyramid(c,-D2+0.4,2.65,0.55,5.15,5.75,mat='wall')
    s.band(-W2,W2,-D2,D2,4.9,5.12,mat='accent',off=0.08)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.9m/total 5.5m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
