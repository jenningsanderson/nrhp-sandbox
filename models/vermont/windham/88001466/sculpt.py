#!/usr/bin/env python3
"""Dover Town Hall (88001466), Dover, Windham County, VT.
Evidence: 1828 Dover Town Hall/meetinghouse: 1-story 3-bay gable-front clapboard 5 bays deep, slate/asphalt gable roof, 2-stage crenelated pinnacled tower with sign, 20/20 sash blind pointed arches, c.1960 rear wing; hearse house/carriage shed separate.
Match: Chosen cec198c1 score 35.9, dist 4.1m, area 158m2; evidence ['dist 4.1m']. Rejected neighbours: 2a760b09 (14, 26m), 3d9e26ae (0, 277m).
Footprint problem: matched footprint is town hall; hearse house/carriage shed separate, not modelled
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 92 deg
(long axis of footprint), front facade on E side. Explicit dimensions
from evidence; stage-5 fix of the independent judge largest discrepancy
(rounds/stage-5.gltf; awaiting independent re-judge, no score claimed)."""
import math, sys
from pathlib import Path
REF="88001466"; NAME='Dover Town Hall'; GERS="cec198c1-4538-44d8-8329-cebf42d114a6"
ANG=92; EAVE=4.6; TOTAL=12.0; FRONT="E"
WALL=[0.93, 0.92, 0.88, 1]; ROOF=[0.32, 0.34, 0.38, 1]; ACCENT=[0.25, 0.25, 0.27, 1]; TEXTURE="clapboard"
ANCHOR=(-72.8017505, 42.94384775)
FOOTPRINTS=[{'gersId': 'cec198c1-4538-44d8-8329-cebf42d114a6', 'version': 1, 'outline': [[-72.801817, 42.943783], [-72.801678, 42.943787], [-72.801684, 42.943912], [-72.801823, 42.943909], [-72.801817, 42.943783]]}]
U0,U1,V0,V1=(-6.96, 6.97, -5.67, 5.67)  # footprint bounds in frame (m)
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000050000001e1840f8503352c0a9c29fe1cd7845400dfb3db14e3352c0eab12d03ce7845407e6e68ca4e3352c0a626c11bd27845408f8b6a11513352c035b39602d27845401e1840f8503352c0a9c29fe1cd784540",-72.8017505,42.94384775)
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

    blk(-6.9,-3.5,-4.0,4.0,3.6,5.4)                 # c.1960 rear wing
    blk(-3.5,6.9,-5.6,5.6,4.6,8.0)                  # meetinghouse, 5 deep
    W(fN(-3.5,6.9,5.6),5,1.1,3.9,1.0,'gothic')
    W(fS(-3.5,6.9,-5.6),5,1.1,3.9,1.0,'gothic')
    W(fE(6.9,-5.6,5.6),3,1.1,3.9,1.05,'gothic',skip=(1,))  # 3-bay front
    W(fN(-6.9,-3.5,4.0),2,1.0,2.9,0.9); W(fS(-6.9,-3.5,-4.0),2,1.0,2.9,0.9)
    W(fW(-6.9,-4.0,4.0),2,1.0,2.9,0.9)
    s.walls(5.4,7.6,-1.9,1.9,0,8.2)                 # tower stage 1
    cren(5.4,7.6,-1.9,1.9,8.2); pinn(5.4,7.6,-1.9,1.9,8.2,9.4)
    s.walls(5.75,7.3,-1.55,1.55,8.2,11.0)           # stage 2
    cren(5.75,7.3,-1.55,1.55,11.0); pinn(5.75,7.3,-1.55,1.55,11.0,12.0)
    s.box(5.75,7.3,-1.55,1.55,11.0,11.22,mat='roof')
    s.win(fE(7.6,-1.9,1.9),0.5,1.45,0.15,3.1,'door')
    s.steps(fE(7.6,-1.9,1.9),0.5,w=2.5,top=0.6,n=3)
    s.box(7.6,7.78,-1.45,1.45,6.7,7.35,mat='trim')  # sign band on tower front
    for i in range(6):
        v = -1.25+i*0.45; s.box(7.78,7.86,v,v+0.28,6.85,7.2,mat='accent')
    s.win(fE(7.6,-1.9,1.9),0.5,0.95,4.2,6.3,'gothic')
    s.win(fE(7.3,-1.55,1.55),0.5,0.95,8.9,10.6,'gothic')
    s.win(fN(5.75,7.3,1.55),0.5,0.95,8.9,10.6,'gothic')
    s.win(fS(5.75,7.3,-1.55),0.5,0.95,8.9,10.6,'gothic')
    s.chimney(-2.5,0,7.0,8.6,w=0.75,mat='accent')   # rear ridge chimney
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.6m/total 8.0m from documented stories/roof form in Section 7; Overture height 6.0 corroborates order of magnitude (towers/spires excluded there).',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__": main()
