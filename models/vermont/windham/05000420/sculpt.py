#!/usr/bin/env python3
"""Wyatt, Arthur D. and Emma J., House (05000420), Brattleboro, Windham County, VT.
Evidence: 1893-94 Shingle Style house 23x42ft, 2 stories+attic, brown shingles, asphalt cross-gambrel roof with dominant street gambrel, recessed 2-bay porch, gambrel/shed dormers, bay window, flared walls, brick chimneys. Photos PDF not digitized.
Match: Chosen b29c1769 score 0.0, dist 0.0m, area 139m2; evidence ['reassigned: NRHP point 235m north in 43m2 fragment; chosen footprint at published 125 Putney Rd coordinates, size/form convergence (10x14m); garage separate']. Rejected neighbours: 5240ea38 (90, 0m), ddcb2b65 (30, 10m), b29cedfd (25, 15m).
Footprint problem: reassigned: NRHP point 235m north in 43m2 fragment; chosen footprint at published 125 Putney Rd coordinates, size/form convergence (10x14m); garage separate
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 176 deg
(long axis of footprint), front facade on S side. Explicit dimensions
from evidence; stage-5 fix of the independent judge largest discrepancy
(rounds/stage-5.gltf; awaiting independent re-judge, no score claimed)."""
import math, sys
from pathlib import Path
REF="05000420"; NAME='Wyatt, Arthur D. and Emma J., House'; GERS="b29c1769-865c-4697-93b6-4852615ff6fc"
ANG=176; EAVE=5.6; TOTAL=10.2; FRONT="S"
WALL=[0.45, 0.34, 0.26, 1]; ROOF=[0.36, 0.3, 0.26, 1]; ACCENT=[0.9, 0.86, 0.76, 1]; TEXTURE="shingle"
ANCHOR=(-72.55835615, 42.8589901)
FOOTPRINTS=[{'gersId': 'b29c1769-865c-4697-93b6-4852615ff6fc', 'version': 1, 'outline': [[-72.5582659, 42.8590315], [-72.5584386, 42.8590394], [-72.5584464, 42.8589487], [-72.5582737, 42.8589408], [-72.5582659, 42.8590315]]}]
U0,U1,V0,V1=(-7.09, 7.09, -5.08, 5.08)  # footprint bounds in frame (m)
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000500000035bee5a0ba2352c0ee5d83bef46d4540bdf44075bd2352c0dc7cc800f56d45406924f895bd2352c08ab8ef07f26d4540e2ed9cc1ba2352c09c99aac5f16d454035bee5a0ba2352c0ee5d83bef46d4540",-72.55835615,42.8589901)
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

    blk(-6.4,6.4,-3.5,5.0,5.6,9.6)                   # longitudinal gambrel (steep pitch)
    blk(-3.2,1.2,-5.0,0.5,5.6,10.2,roof='gv')        # dominant street gambrel
    s.band(-6.4,6.4,-3.5,5.0,0,1.05,mat='wall',off=0.24)   # flared walls
    s.band(-3.2,1.2,-5.0,0.5,0,1.05,mat='wall',off=0.24)
    W(fS(-3.2,1.2,-5.0),2,1.1,3.1,1.15); W(fS(-3.2,1.2,-5.0),2,4.0,5.4,1.0)
    s.win(fS(-3.2,1.2,-5.0),0.5,0.9,7.0,8.8,'rect')  # gambrel gable window
    W(fN(-6.4,6.4,5.0),5,1.1,2.9,0.95); W(fN(-6.4,6.4,5.0),5,4.0,5.4,0.95)
    W(fE(6.4,-3.5,5.0),3,1.1,2.9,0.95); W(fW(-6.4,-3.5,5.0),3,1.1,2.9,0.95)
    s.box(1.4,6.3,-5.0,-3.4,0,0.35,mat='trim')       # recessed 2-bay porch
    s.box(1.4,6.3,-5.05,-3.4,3.1,3.35,mat='roof')
    for u in (1.7,3.85,6.0): s.column(u,-4.85,0.35,3.1,r=0.13)
    s.rail(((1.55,-4.85),(6.15,-4.85)),0.4,1.25,n=11)
    s.win(fS(1.4,6.3,-3.5),0.28,1.25,0.35,2.9,'door'); s.win(fS(1.4,6.3,-3.5),0.75,1.1,1.1,2.9,'rect')
    s.prism([(-6.4,-3.5),(-4.6,-3.5),(-4.2,-4.9),(-5.4,-5.5),(-6.6,-4.7)],0,3.3,mat='wall',cap='roof')  # bay window
    s.win(fS(-5.4,-4.2,-5.2),0.5,0.95,1.1,2.9,'rect')
    s.dormer(3.6,-2.6,'S',5.75,w=1.3,h=1.5); s.dormer(-4.9,4.1,'N',5.75,w=1.3,h=1.5); s.dormer(3.6,4.1,'N',5.75,w=1.3,h=1.5)
    s.chimney(-4.8,0.75,8.2,10.75,w=0.85,mat='roof'); s.chimney(4.6,0.75,8.2,10.75,w=0.85,mat='roof')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 5.6m/total 10.2m from documented stories/roof form in Section 7; Overture height 10.0 corroborates order of magnitude (towers/spires excluded there).',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__": main()
