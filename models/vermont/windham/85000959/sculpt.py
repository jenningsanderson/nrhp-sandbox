#!/usr/bin/env python3
"""Pond Road Chapel (85000959), Vernon, Windham County, VT.
Evidence: Pond Road/Advent Chapel: 3x3-bay 1-story vernacular Greek Revival clapboard 24x34ft brick foundation, slate gable roof pedimented east front, box cornice returns, 6/6 sash louvered shutters, central entrance, rear ridge chimney.
Match: Chosen 05064004 score 28.9, dist 11.1m, area 84m2; evidence ['dist 11.1m']. Rejected neighbours: 1bc28a99 (0, 295m), 0a615319 (0, 298m).
Footprint problem: assumptive nearest 11m, size matches 24x34ft
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 15 deg
(long axis of footprint), front facade on E side. Explicit dimensions
from evidence; stage-5 fix of the independent judge largest discrepancy
(rounds/stage-5.gltf; awaiting independent re-judge, no score claimed)."""
import math, sys
from pathlib import Path
REF="85000959"; NAME='Pond Road Chapel'; GERS="05064004-d3de-425c-96e4-8ee8615b9032"
ANG=15; EAVE=4.0; TOTAL=7.6; FRONT="E"
WALL=[0.93, 0.92, 0.88, 1]; ROOF=[0.32, 0.34, 0.38, 1]; ACCENT=[0.25, 0.27, 0.25, 1]; TEXTURE="clapboard"
ANCHOR=(-72.51137012000001, 42.74716814)
FOOTPRINTS=[{'gersId': '05064004-d3de-425c-96e4-8ee8615b9032', 'version': 1, 'outline': [[-72.5114275, 42.7471105], [-72.5113054, 42.7471375], [-72.5113298, 42.7472051], [-72.5113359, 42.7472051], [-72.511452, 42.7471825], [-72.5114275, 42.7471105]]}]
U0,U1,V0,V1=(-6.18, 4.24, -4.94, 3.27)  # footprint bounds in frame (m)
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000060000009ab1683abb2052c0c5ff1d51a15f45402ad1483ab92052c0bf0e9c33a25f4540181ea0a0b92052c0c4f3ad6aa45f454054f135bab92052c0c4f3ad6aa45f4540535e2ba1bb2052c05fd218ada35f45409ab1683abb2052c0c5ff1d51a15f4540",-72.51137012000001,42.74716814)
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
    def cren(a,b,c,d,h):
        s.band(a,b,c,d,h-0.28,h,mat='trim',off=0.13)
        for x in [a+0.45+i*0.95 for i in range(max(1,int((b-a-0.4)//0.95)))]:
            s.box(x-0.24,x+0.24,c-0.14,c+0.14,h,h+0.55,mat='trim')
            s.box(x-0.24,x+0.24,d-0.14,d+0.14,h,h+0.55,mat='trim')
        for y in [c+0.45+i*0.95 for i in range(max(1,int((d-c-0.4)//0.95)))]:
            s.box(a-0.14,a+0.14,y-0.24,y+0.24,h,h+0.55,mat='trim')
            s.box(b-0.14,b+0.14,y-0.24,y+0.24,h,h+0.55,mat='trim')
    def pinn(a,b,c,d,h0,h1):
        for u,v in ((a,c),(a,d),(b,c),(b,d)):
            s.cyl(u,v,0.23,h0,h1-0.75,mat='trim',seg=8)
            s.cone(u,v,0.36,h1-0.75,h1,seg=8)
    def shut(seg,n,h0,h1,w=0.95):
        (a1,b1),(a2,b2) = seg; L = math.hypot(a2-a1,b2-b1)
        du,dv = (a2-a1)/L,(b2-b1)/L
        for i in range(n):
            t = (i+0.5)/n; cu,cv = a1+(a2-a1)*t,b1+(b2-b1)*t
            for sg in (-1,1):
                x,y = cu+du*sg*(w/2+0.26),cv+dv*sg*(w/2+0.26)
                s.box(x-0.17,x+0.17,y-0.17,y+0.17,h0,h1,mat='roof')

    blk(-6.0,4.2,-4.4,2.9,4.0,7.0)                  # 10.2x7.3m = 34x24ft
    s.band(-6.0,4.2,-4.4,2.9,0,0.7,mat='roof',off=0.08)   # brick foundation
    W(fN(-6.0,4.2,2.9),3,1.1,3.4,1.0); shut(fN(-6.0,4.2,2.9),3,1.1,3.4,1.0)
    W(fS(-6.0,4.2,-4.4),3,1.1,3.4,1.0); shut(fS(-6.0,4.2,-4.4),3,1.1,3.4,1.0)
    W(fE(4.2,-4.4,2.9),3,1.1,3.4,1.0,skip=(1,)); shut(fE(4.2,-4.4,2.9),3,1.1,3.4,1.0)
    s.win(fE(4.2,-4.4,2.9),0.5,1.35,0.15,3.1,'door')      # central entrance
    s.steps(fE(4.2,-4.4,2.9),0.5,w=2.4,top=0.6,n=3)
    s.B.g.triangle('trim',P(T(4.34,-4.4),4.0),P(T(4.34,2.9),4.0),P(T(4.34,-0.75),7.0))
    for i in range(4):                               # louvered gable vents
        s.box(4.34,4.46,-1.35,0.15,4.75+i*0.34,4.92+i*0.34,mat='accent')
    s.box(3.3,4.4,-4.62,-4.28,3.82,4.14,mat='trim') # box-cornice returns
    s.box(3.3,4.4,2.78,3.12,3.82,4.14,mat='trim')
    s.box(4.28,4.44,-4.55,3.05,3.82,4.14,mat='trim')
    s.chimney(-5.3,-0.75,6.2,7.6,w=0.6,mat='roof')  # small rear ridge chimney
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.0m/total 7.0m from documented stories/roof form in Section 7; Overture height 7.6 corroborates order of magnitude (towers/spires excluded there).',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__": main()
