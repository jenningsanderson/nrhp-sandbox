#!/usr/bin/env python3
"""Harris, William, House (78000250), Brattleboro, Windham County, VT.
Evidence: 1768 William Harris/Joseph Caruso Cape Cod house 41x31ft 1.5-story post-and-beam clapboard, asphalt gable roof, central chimney, 8/12 and 12/12 sash asymmetrical, pedimented entry, screened porch/picture window south gable.
Match: Chosen 1c7db2c7 score 15.7, dist 24.3m, area 95m2; evidence ['dist 24.3m']. Rejected neighbours: 5e237ddb (30, 10m), 64c79658 (0, 244m).
Footprint problem: reassigned by size: nearest 52m2 is fragment; chosen 95m2/14.5x8.4m footprint 24m east matches 41x31ft
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 90 deg
(long axis of footprint), front facade on N side. Explicit dimensions
from evidence; stage-5 fix of the independent judge largest discrepancy
(rounds/stage-5.gltf; awaiting independent re-judge, no score claimed)."""
import math, sys
from pathlib import Path
REF="78000250"; NAME='Harris, William, House'; GERS="1c7db2c7-c1a4-43b6-b9c8-fa17a0b066c1"
ANG=90; EAVE=3.8; TOTAL=7.35; FRONT="N"
WALL=[0.93, 0.92, 0.88, 1]; ROOF=[0.25, 0.25, 0.27, 1]; ACCENT=[0.25, 0.25, 0.27, 1]; TEXTURE="clapboard"
ANCHOR=(-72.58764102142858, 42.85031083571429)
FOOTPRINTS=[{'gersId': '1c7db2c7-c1a4-43b6-b9c8-fa17a0b066c1', 'version': 2, 'outline': [[-72.5876259, 42.8503483], [-72.5876259, 42.8503816], [-72.5876749, 42.8503815], [-72.5876748, 42.8503482], [-72.5876919, 42.8503482], [-72.5876918, 42.850269], [-72.5876869, 42.850269], [-72.5876869, 42.8502501], [-72.5876123, 42.8502501], [-72.5876123, 42.8502691], [-72.5876086, 42.8502691], [-72.5876087, 42.8503096], [-72.5875867, 42.8503096], [-72.5875867, 42.8503483], [-72.5876259, 42.8503483]]}]
U0,U1,V0,V1=(-6.71, 7.82, -4.43, 4.15)  # footprint bounds in frame (m)
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000f00000016b2a9a99b2552c0c75a8d36d86c454016b2a9a99b2552c0618fe44dd96c4540860b2f779c2552c0cccf0d4dd96c4540bcabc3769c2552c0329bb635d86c4540f1a77cbe9c2552c0329bb635d86c4540274811be9c2552c0bce6559dd56c454068f283a99c2552c0bce6559dd56c454068f283a99c2552c0da75cafed46c45408dce9e709b2552c0da75cafed46c45408dce9e709b2552c051a62c9ed56c45404bf619619b2552c051a62c9ed56c4540165685619b2552c0c8bce9f1d66c454022043f059b2552c0c8bce9f1d66c454022043f059b2552c0c75a8d36d86c454016b2a9a99b2552c0c75a8d36d86c4540",-72.58764102142858,42.85031083571429)
T,_th=uv_transform(ANG)
def build():
    s = UVSculptor(PTS, T, _th)
    def blk(a,b,c,d,e,r,roof='gu',mat='wall'):
        s.walls(a,b,c,d,0,e,mat=mat)
        if roof=='gu': s.roof_gable(a,b,c,d,e,r,axis='u',gable=mat)
        elif roof=='gv': s.roof_gable(a,b,c,d,e,r,axis='v',gable=mat)
        elif roof=='hip': s.roof_hip(a,b,c,d,e,r,inset=min(b-a,d-c)*0.32)
        elif roof=='flat': s.box(a,b,c,d,e-0.18,e,mat='roof')
        elif roof=='shedv': s.roof_shed_v(a,b,c,d,e,r)
        s.band(a,b,c,d,0,0.55,mat='accent',off=0.06)
        s.band(a,b,c,d,e-0.32,e,mat='trim',off=0.09)
    def W(seg,n,h0,h1,w=0.95,kind='rect',mat='accent',skip=()):
        for i in range(n):
            if i not in skip: s.win(seg,(i+0.5)/n,w,h0,h1,kind,mat=mat)
    def fN(a,b,v): return ((a,v),(b,v))
    def fS(a,b,v): return ((b,v),(a,v))
    def fE(u,c,d): return ((u,c),(u,d))
    def fW(u,c,d): return ((u,d),(u,c))

    blk(-6.6,5.9,-4.3,4.1,3.8,6.8)                   # 12.5m = 41ft cape
    blk(5.9,7.8,-2.5,2.7,2.6,3.4,roof='shedv')       # screened porch, gable end
    for u,w in ((-5.4,0.85),(-3.4,1.05),(2.6,0.85),(4.7,1.15)):   # asymmetrical sash
        s.win(fN(-6.6,5.9,4.1), (u+6.6)/12.5, w, 1.0, 2.7, 'rect')
        s.win(fS(-6.6,5.9,-4.3), (u+6.6)/12.5, w, 1.0, 2.7, 'rect')
    s.win(fN(-6.6,5.9,4.1),0.5,1.25,0.15,2.7,'door')
    for u in (-1.15,0.55): s.column(u,5.15,0,2.95,r=0.11)
    s.roof_gable(-1.45,0.85,4.05,5.45,2.95,3.95,axis='v',gable='trim')  # pedimented entry
    s.win(fW(-6.6,-4.3,4.1),0.5,0.9,1.0,2.7,'rect'); s.win(fW(-6.6,-4.3,4.1),0.5,0.8,4.3,5.7,'rect')
    W(fN(5.9,7.8,2.7),2,0.7,2.3,0.95); W(fS(5.9,7.8,-2.5),2,0.7,2.3,0.95)  # screens
    s.win(fE(7.8,-2.5,2.7),0.5,2.6,0.7,2.35,'rect')  # picture window
    s.chimney(-0.35,-0.1,5.2,7.35,w=1.15,mat='accent')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 3.8m/total 6.8m from documented stories/roof form in Section 7; Overture height 7.18561315536499 corroborates order of magnitude (towers/spires excluded there).',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__": main()
