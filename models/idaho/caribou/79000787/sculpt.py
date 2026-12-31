#!/usr/bin/env python3
"""Hopkins, William, House (79000787), E. Hooper Ave., Soda Springs, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF. 1896 modest one-story black basalt house, limestone quoins/window frames, brick segmental arches over windows, carved brackets on front-porch posts, frame shed rear addition (kitchen/dining), later cinder-block bathroom right rear, two stone rooms. Photo viewed front from south: gable end with tall arched window, south porch, brick chimney.
MATCH: Chosen 4c149219 v1 name-sim 'William Hopkins House' area62.5m2 9.9x6.4m at NRHP point, exact-name identity (distM field 118.6 inconsistent with centroid at point). Rejected unnamed distant blocks.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u width 9.9m at 0deg, v depth 6.4m.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="79000787"; NAME='Hopkins, William, House'; GERS="4c149219-77cf-4d44-a23f-14cb729e23ba"
ANG=0; EAVE=3.1; TOTAL=5.4; W=9.9; D=6.4
WALL=[0.2, 0.19, 0.18, 1]; ROOF=[0.42, 0.36, 0.3, 1]; ACCENT=[0.82, 0.78, 0.68, 1]; TEXTURE="stone"
ANCHOR=(-111.593155475,42.659247)
FOOTPRINTS=[
 {'gersId': '4c149219-77cf-4d44-a23f-14cb729e23ba', 'version': 1, 'outline': [[-111.5930949, 42.6592753], [-111.5932154, 42.659276], [-111.5932161, 42.6592187], [-111.5930955, 42.659218], [-111.5930949, 42.6592753]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000029bb4f44f5e55bc0c1470e2263544540f39eb93df7e55bc0d384ed27635445407c3da940f7e55bc0b0b4424761544540e8f9d346f5e55bc09f7763416154454029bb4f44f5e55bc0c1470e2263544540",-111.593155475,42.659247)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_gable(-W2,W2,-D2,D2,EAVE,TOTAL,axis='u',over=0.4)
    s.walls(-3.6,2.8,D2,D2+2.6,0,2.55)
    s.roof_shed_v(-3.6,2.8,D2,D2+2.6,3.0,2.5,over=0.25)
    F=((-W2,-D2),(W2,-D2))
    s.win(F,0.38,1.05,0.25,2.65,'door')
    for u in (-3.7,1.2,3.8): s.win(F,(u+W2)/W,0.95,0.95,2.75,'arch')
    s.win(((W2,-D2),(W2,D2)),0.5,0.95,0.95,2.9,'arch')
    s.win(((-W2,D2),(-W2,-D2)),0.5,0.9,1.0,2.6,'arch')
    s.roof_shed_v(-4.6,0.4,-D2-1.7,-D2,2.55,3.05,over=0.2)
    for u in (-4.35,-2.1,0.15): s.column(u,-D2-1.55,0.2,2.6,0.09)
    s.brackets(((-4.6,-D2-1.75),(0.4,-D2-1.75)),2.6,n=6)
    for u,v in ((-W2,-D2),(W2,-D2),(-W2,D2),(W2,D2)):
     s.box(u-0.22,u+0.22,v-0.22,v+0.22,0,EAVE,mat='accent')
    s.chimney(2.6,0.6,4.4,6.1,0.72)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.1m/total 5.4m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
