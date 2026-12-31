#!/usr/bin/env python3
"""Wilson, Blanche A., House (96001278), 1671 Galena St., Aurora, Colorado.
Evidence: Section7+Photos: Wilson now Centennial House, 2-story cream-painted brick Queen Anne square plan, steep intersecting gables wood shingle, fishscale gables, segmental-arch 1/1 sash, belt courses/dentils, front porch reconstructed, 2 chimneys, diamond dormer window.
MATCH: named Centennial House candidate score23.7 dist16.3 chosen per text aka; nearest unnamed 13.3m rejected.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -0.6deg, W=10.1m D=7.8m centred CU=0.07 CV=-0.39 (footprint extents); front facade E side.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="96001278"; NAME='Wilson, Blanche A., House'; GERS="e9ef27c5-5725-4208-8136-6c231d40d1c0"
ANG=-0.6; EAVE=5.8; TOTAL=9.4; W=10.1; D=7.8; CU=0.07; CV=-0.39
WALL=[0.9, 0.86, 0.76, 1]; ROOF=[0.4, 0.34, 0.3, 1]; ACCENT=[0.85, 0.5, 0.42, 1]; TEXTURE="brick"
ANCHOR=(-104.869607,39.743600975)
FOOTPRINTS=[
 {'gersId': 'e9ef27c5-5725-4208-8136-6c231d40d1c0', 'version': 1, 'outline': [[-104.8695478, 39.7435616], [-104.869547, 39.7436184], [-104.8695682, 39.7436186], [-104.869568, 39.7436325], [-104.8696647, 39.7436333], [-104.8696653, 39.7435906], [-104.8696473, 39.7435904], [-104.8696477, 39.7435624], [-104.8695478, 39.7435616]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000c3d3d0aba6375ac0dd47c9062ddf43406fd575a8a6375ac0185a42e32edf434010296101a7375ac041d9efe42edf43407b698a00a7375ac011df89592fdf4340153f2196a8375ac0b8db3f602fdf4340d37da598a8375ac0774e0efa2ddf43408023264da8375ac04ecf60f82ddf4340aaa2d34ea8375ac084447f0d2ddf4340c3d3d0aba6375ac0dd47c9062ddf4340",-104.869607,39.743600975)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((W2+CU,-D2+CV),(W2+CU,D2+CV)); Bk=((-W2+CU,D2+CV),(-W2+CU,-D2+CV)); Lf=((-W2+CU,-D2+CV),(W2+CU,-D2+CV)); Rt=((W2+CU,D2+CV),(-W2+CU,D2+CV))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(CU-W2,CU+W2,CV-D2,CV+D2,0,EAVE)
    s.roof_gable(CU-W2,CU+W2,CV-D2,CV+D2,EAVE,TOTAL,axis='u',over=0.35)
    s.roof_gable(CU-W2+1,CU+W2-1,CV-2.6,CV+2.6,5.8,8.8,axis='v',over=0.3)
    # STAGE2 openings/features
    for t in (0.32,0.68):
        s.win(F,t,1.2,1.2,3.5,'arch'); s.win(F,t,1.1,4.2,5.9)
    s.win(F,0.5,1.3,0.5,3.2,'door')
    for seg in (Lf,Rt,Bk):
        for t in (0.3,0.7):
            s.win(seg,t,1.1,1.3,3.5,'arch'); s.win(seg,t,1.1,4.3,5.9)
    # STAGE3 materials/refinement
    s.box(CU+W2,CU+W2+1.9,CV-2.6,CV+2.6,2.9,3.15,mat='roof')
    for v in (CV-2.3,CV,CV+2.3):
        s.column(CU+W2+1.7,v,0.4,2.9,0.1)
    s.rail(((CU+W2+1.8,CV-2.5),(CU+W2+1.8,CV+2.5)),0.5,1.35,n=10)
    s.chimney(CU-2,CV-D2+1.2,7.6,10.1,0.8); s.chimney(CU-W2+1.2,CV+2,7.4,9.9,0.8)
    s.band(CU-W2,CU+W2,CV-D2,CV+D2,3.85,4.1,mat='accent',off=0.09)
    s.dormer(CU+W2-0.4,CV,'E',6.1,w=1.3,h=1.5,depth=1.7)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 5.8m/total 9.4m photo proportion; Overture height 8.5m on chosen candidate corroborates ridge.',photo_credit="NRHP nomination Photos/Text PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
