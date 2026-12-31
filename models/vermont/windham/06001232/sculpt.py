#!/usr/bin/env python3
"""Estey Organ Company Factory (Boundary Increase) (06001232), Brattleboro, Windham County, VT.
Evidence: 1936 Daly Brothers Shoe Co. building (Estey boundary increase): U-plan 2-story post-and-beam wood frame clapboard, flat roof, bands of 6/6 windows, 2-story front/west blocks + east wing raised 1950, loading platform, pent roof. Photos PDF not digitized.
Match: Chosen 1d1ae214 score 33.1, dist 6.9m, area 198m2; evidence ['dist 6.9m']. Rejected neighbours: de3da5b3 (26, 14m), 794861ba (23, 17m).
Footprint problem: footprint split into U-plan fragments; modelled largest front block only, wings are separate footprints not modelled
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 34 deg
(long axis of footprint), front facade on S side. Explicit dimensions
from evidence; stage-5 fix of the independent judge largest discrepancy
(rounds/stage-5.gltf; awaiting independent re-judge, no score claimed)."""
import math, sys
from pathlib import Path
REF="06001232"; NAME='Estey Organ Company Factory (Boundary Increase)'; GERS="1d1ae214-23ce-48b6-828b-cc5d17e00136"
ANG=34; EAVE=7.2; TOTAL=8.4; FRONT="S"
WALL=[0.9, 0.86, 0.76, 1]; ROOF=[0.25, 0.25, 0.27, 1]; ACCENT=[0.25, 0.25, 0.27, 1]; TEXTURE="clapboard"
ANCHOR=(-72.56545173571429, 42.84835869285714)
FOOTPRINTS=[{'gersId': '1d1ae214-23ce-48b6-828b-cc5d17e00136', 'version': 1, 'outline': [[-72.5653053, 42.8483844], [-72.5653534, 42.8484378], [-72.5653994, 42.8484154], [-72.5654055, 42.8484222], [-72.5654676, 42.848392], [-72.56546, 42.8483834], [-72.5655273, 42.8483506], [-72.5655325, 42.8483565], [-72.5656101, 42.8483187], [-72.5655687, 42.8482728], [-72.5655079, 42.8483024], [-72.5654863, 42.8482784], [-72.5653448, 42.8483472], [-72.5653555, 42.8483599], [-72.5653053, 42.8483844]]}]
U0,U1,V0,V1=(-11.54, 13.22, -3.78, 5.93)  # footprint bounds in frame (m)
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000f0000005af047f62d2452c0e2372adc976c4540adeb06c02e2452c058d81d9c996c4540650bf7802f2452c01d3636e0986c4540a0de8c9a2f2452c0a6194119996c4540a63c049f302452c01118eb1b986c45408ecc237f302452c012bcc6d3976c4540b19f6a99312452c06045a1c0966c4540cf143aaf312452c0ad6c1ff2966c45406372b4f4322452c0e98a08b5956c45400a890f47322452c00d0bff33946c45404c080c48312452c0258f4c2c956c4540823573ed302452c09cf3f862946c4540adbdf49b2e2452c09bd31ba4966c454047c7d5c82e2452c071dea40e976c45405af047f62d2452c0e2372adc976c4540",-72.56545173571429,42.84835869285714)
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

    blk(-13.1,11.4,-2.5,3.5,7.2,7.2,roof='flat')     # front block
    blk(-7.2,-2.0,-5.8,-2.4,6.4,6.4,roof='flat')     # west leg of U
    blk(6.6,11.4,-4.2,2.7,8.4,8.4,roof='flat')       # raised east wing (1950)
    for h0,h1 in ((1.1,3.1),(4.4,6.5)):
        W(fN(-13.1,11.4,3.5),11,h0,h1,1.25); W(fS(-13.1,-7.2,-2.5),3,h0,h1,1.25)
        W(fS(-2.0,6.6,-2.5),4,h0,h1,1.25); W(fW(-13.1,-2.5,3.5),3,h0,h1,1.25)
    for h0,h1 in ((1.1,3.1),(4.4,6.0)):
        W(fS(-7.2,-2.0,-5.8),3,h0,h1,1.15); W(fW(-7.2,-5.8,-2.4),2,h0,h1,1.15)
    for h0,h1 in ((1.1,3.1),(4.4,6.5),(6.9,8.1)):
        W(fE(11.4,-4.2,2.7),3,h0,h1,1.15); W(fS(6.6,11.4,-4.2),3,h0,h1,1.15)
    s.box(-1.8,6.4,-6.2,-4.5,0,1.0,mat='trim')       # loading platform
    s.roof_shed_v(-1.8,6.4,-6.5,-4.3,3.1,3.9)        # pent roof
    for u in (-1.5,1.2,3.9,6.1): s.column(u,-6.25,1.0,3.15,r=0.1)
    s.win(fS(-2.0,6.6,-2.5),0.5,2.6,1.0,3.6,'door')  # loading doors
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.2m/total 7.9m from documented stories/roof form in Section 7; Overture height 7.7 corroborates order of magnitude (towers/spires excluded there).',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__": main()
