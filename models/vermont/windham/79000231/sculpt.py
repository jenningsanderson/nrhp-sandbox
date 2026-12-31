#!/usr/bin/env python3
"""Naulakha (79000231), Dummerston, Windham County, VT.
Evidence: Naulakha, Kipling Shingle Style house: originally 70x22ft, 2.5 stories rough stone foundation, shingle-clad, hipped dark slate roof with dormers, broad veranda, elliptical entrance/porte-cochere west, c.1915 additions; carriage house/barn/greenhouse separate.
Match: Chosen 6c748b55 score 55.0, dist 41.0m, area 225m2, named 'Naulakha'; evidence ['polygon-overlap 1.00', "name-sim 1.00 'Naulakha'"]. Rejected neighbours: 22b00971 (43, 94m), e04d107f (30, 175m).
Footprint problem: named footprint; estate outbuildings separate, not modelled; Overture height is eave-scale only
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 101 deg
(long axis of footprint), front facade on S side. Explicit dimensions
from evidence; stage-5 fix of the independent judge largest discrepancy
(rounds/stage-5.gltf; awaiting independent re-judge, no score claimed)."""
import math, sys
from pathlib import Path
REF="79000231"; NAME='Naulakha'; GERS="6c748b55-ce0b-44d3-beae-b417841842d6"
ANG=101; EAVE=6.4; TOTAL=10.15; FRONT="S"
WALL=[0.45, 0.34, 0.26, 1]; ROOF=[0.32, 0.34, 0.38, 1]; ACCENT=[0.55, 0.52, 0.48, 1]; TEXTURE="shingle"
ANCHOR=(-72.5642656, 42.898237625)
FOOTPRINTS=[{'gersId': '6c748b55-ce0b-44d3-beae-b417841842d6', 'version': 2, 'outline': [[-72.5643479, 42.8983485], [-72.5642843, 42.8981122], [-72.5641833, 42.8981267], [-72.5642469, 42.8983631], [-72.5643479, 42.8983485]]}]
U0,U1,V0,V1=(-13.32, 13.32, -4.25, 4.25)  # footprint bounds in frame (m)
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000050000003e84a7461e2452c090f46915fd7245405c89e53b1d2452c0be912f57f5724540c29c45941b2452c00b15d2d0f5724540a497079f1c2452c07237e38ffd7245403e84a7461e2452c090f46915fd724540",-72.5642656,42.898237625)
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

    blk(-13.2,8.1,-4.1,4.1,6.4,9.6,roof='hip')       # original 21.3m = 70ft
    blk(8.1,13.2,-3.6,3.6,5.2,7.8,roof='hip')        # c.1915 addition
    s.band(-13.2,8.1,-4.1,4.1,0,1.15,mat='accent',off=0.14)  # rough stone foundation
    s.band(8.1,13.2,-3.6,3.6,0,1.0,mat='accent',off=0.14)
    for h0,h1 in ((1.35,3.1),(4.3,5.95)):
        W(fS(-13.2,8.1,-4.1),7,h0,h1,1.05,skip=(3,) if h0<2 else ())
        W(fN(-13.2,8.1,4.1),7,h0,h1,1.05)
    W(fS(8.1,13.2,-3.6),3,1.3,2.9,1.0); W(fN(8.1,13.2,3.6),3,1.3,2.9,1.0); W(fE(13.2,-3.6,3.6),3,1.3,2.9,1.0)
    s.win(fS(-13.2,8.1,-4.1),0.5,1.4,0.4,3.0,'door')
    s.box(-13.2,8.1,-6.0,-4.1,0,0.4,mat='trim')      # broad veranda
    s.box(-13.2,8.1,-6.05,-4.1,3.35,3.6,mat='roof')
    for i in range(8): s.column(-12.6+i*2.95,-5.8,0.4,3.35,r=0.12)
    s.rail(((-13.0,-5.8),(7.9,-5.8)),0.45,1.3,n=25)
    s.cyl(-12.7,0.0,1.85,0,3.5,mat='wall',seg=18)    # elliptical west entrance
    s.cone(-12.7,0.0,2.1,3.5,4.7,seg=18)
    s.win(fW(-14.55,-1.2,1.2),0.5,1.3,0.3,2.9,'door')
    for v in (-3.4,3.4): s.column(-14.6,v,0,3.1,r=0.12)   # porte-cochere
    s.box(-15.0,-13.0,-3.9,3.9,3.1,3.35,mat='roof')
    for u in (-9.5,-4.5,0.5,5.5):
        s.dormer(u,-3.3,'S',6.55,w=1.25,h=1.5); s.dormer(u,3.3,'N',6.55,w=1.25,h=1.5)
    s.chimney(-7.0,0.0,8.2,10.15,w=0.9,mat='accent'); s.chimney(3.5,0.0,8.2,10.15,w=0.9,mat='accent')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.4m/total 9.6m from documented stories/roof form in Section 7; Overture height 4.130123138427734 corroborates order of magnitude (towers/spires excluded there).',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__": main()
