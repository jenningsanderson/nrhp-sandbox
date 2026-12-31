#!/usr/bin/env python3
"""Camp Methodist Church (97000402), AK 9, approximately 6 mi. E of Salem, Camp.
Evidence: c.1878 single-story frame church, white weatherboard, new continuous stone foundation, steeply pitched metal gable roof, bell tower projecting centre of front (north) facade capped metal end-gable roof, double-leaf 5-panel entry in tower under small metal shed roof, no front windows, 2 pointed-arch louvered vents in tower/gable + 2 small side vents, sides identical 3 symmetrically placed 1/1 pointed-arch windows, no chimneys; 1959 rear classroom addition drop-sided shed/saltbox wider than church, side 6/6 windows + inset porches, rear 5x 6/6 windows. Text PDF; Photos PDF not digitized.
MATCH: nearest score 32.3 dist 7.7m area 133.6m2; rival 16.9m 287.5m2 merged/oversize rejected. Diagonal footprint on AR 9, front taken NE (+u). Assumptive identity_held. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u 15.0m at 57deg, v depth 11.0m.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="97000402"; NAME='Camp Methodist Church'; GERS="3fe5ed1c-6003-4663-bf2a-062527bf9a9b"
ANG=57; EAVE=4.0; TOTAL=9.4; W=15.0; D=11.0
WALL=[0.94, 0.92, 0.88, 1]; ROOF=[0.52, 0.54, 0.55, 1]; ACCENT=[0.3, 0.32, 0.3, 1]; TEXTURE="wood"
ANCHOR=(-91.73819872,36.41215500)
FOOTPRINTS=[
 {'gersId': '3fe5ed1c-6003-4663-bf2a-062527bf9a9b', 'version': 4, 'outline': [[-91.7382908, 36.4120987], [-91.7381916, 36.4120615], [-91.7381305, 36.4121673], [-91.738182, 36.4121866], [-91.7381748, 36.412199], [-91.7382226, 36.4122169], [-91.7382908, 36.4120987]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000033c0e2840ef56c0b09c73a6bf344240a40bfb873eef56c06938656ebe344240876bb5873def56c085fde8e5c1344240bc1fb75f3eef56c0ba6ccf87c2344240ce2e84413eef56c0d238d4efc2344240c20a010a3fef56c0e32dfc85c3344240033c0e2840ef56c0b09c73a6bf344240",-91.73819872,36.41215500)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2+3.4,W2,-D2+1.2,D2-1.2,0,EAVE)  # original church, front +u
    s.roof_gable(-W2+3.4,W2,-D2+1.2,D2-1.2,EAVE,7.6,axis='u',over=0.4)
    s.walls(-W2,-W2+3.6,-D2,D2,0,3.1)  # 1959 rear addition, wider than church
    s.roof_shed_u(-W2,-W2+3.6,-D2,D2,3.9,3.1,over=0.3)
    s.box(W2-0.4,W2+1.5,-1.25,1.25,0,7.4)  # bell tower projecting front
    s.roof_gable(W2-0.5,W2+1.6,-1.4,1.4,7.4,TOTAL,axis='u',over=0.25)
    # Stage 2: openings/features
    F=((W2+1.5,-1.25),(W2+1.5,1.25)); Bk=((-W2,D2),(-W2,-D2))
    Lf=((-W2+3.4,-D2+1.2),(W2,-D2+1.2)); Rt=((W2,D2-1.2),(-W2+3.4,D2-1.2))
    s.win(F,0.5,1.6,0.25,2.7,'door')
    s.win(F,0.5,0.75,5.6,7.1,'gothic')  # tower louver vent
    for seg in (Lf,Rt):
        for t in (0.22,0.5,0.78): s.win(seg,t,0.95,1.15,3.55,'gothic')
    for t in (0.14,0.32,0.5,0.68,0.86): s.win(Bk,t,0.95,1.0,2.6)
    # Stage 3: materials/refinement
    s.box(W2+1.35,W2+2.15,-1.15,1.15,2.85,3.05,mat='roof')  # entry shed roof
    s.box(W2-0.15,W2+0.05,-0.4,0.4,5.0,6.1,mat='accent')  # gable vent behind tower
    s.steps(F,0.5,w=2.2,top=0.4,n=2)
    s.band(-W2+3.4,W2,-D2+1.2,D2-1.2,0,0.5,mat='trim',off=0.05)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.0m, church ridge 7.6m, total 9.4m bell tower, steep metal gable from description; ML height 3.2m disregarded.',photo_credit="NRHP nomination Text PDF (photos embedded where digitized)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
