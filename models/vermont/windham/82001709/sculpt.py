#!/usr/bin/env python3
"""Holbrook, Deacon John, House (82001709), Brattleboro, Windham County, VT.
Evidence: Deacon John Holbrook late Federal house: L-shaped wood frame clapboard slate gable roof 2.5 stories, entrance porch with three open pediments on Ionic columns, flush-board pedimented gable sunburst, 9/9 sash, shell fanlight.
Match: Chosen 7eaaa416 score 33.4, dist 6.6m, area 221m2; evidence ['dist 6.6m']. Rejected neighbours: b88cbfd4 (25, 15m), 5609e93a (22, 18m).
Footprint problem: assumptive nearest 7m; L-plan/porch inside outline
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 5 deg
(long axis of footprint), front facade on N side. Explicit dimensions
from evidence; stage-5 fix of the independent judge largest discrepancy
(rounds/stage-5.gltf; awaiting independent re-judge, no score claimed)."""
import math, sys
from pathlib import Path
REF="82001709"; NAME='Holbrook, Deacon John, House'; GERS="7eaaa416-f7de-456f-b7e4-2770b66995cd"
ANG=5; EAVE=6.8; TOTAL=10.9; FRONT="N"
WALL=[0.93, 0.92, 0.88, 1]; ROOF=[0.32, 0.34, 0.38, 1]; ACCENT=[0.25, 0.25, 0.27, 1]; TEXTURE="clapboard"
ANCHOR=(-72.56347974166667, 42.855228325000006)
FOOTPRINTS=[{'gersId': '7eaaa416-f7de-456f-b7e4-2770b66995cd', 'version': 1, 'outline': [[-72.5633962, 42.8552711], [-72.5633976, 42.8552848], [-72.5635362, 42.8552768], [-72.5635348, 42.8552635], [-72.5636284, 42.8552579], [-72.5636194, 42.8551871], [-72.5635675, 42.8551912], [-72.563565, 42.8551677], [-72.5633883, 42.855178], [-72.56339, 42.8551938], [-72.5633626, 42.8551954], [-72.5633709, 42.8552726], [-72.5633962, 42.8552711]]}]
U0,U1,V0,V1=(-11.8, 9.27, -6.19, 5.74)  # footprint bounds in frame (m)
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000d000000346cefae0e2452c063dbfd85796d454046a9ceb40e2452c00962eaf8796d45402d4723fa102452c08683ceb5796d45401b0a44f4102452c033fb3c46796d45403246da7c122452c0a4124317796d454008991a57122452c0053b59c5766d4540aa656b7d112452c0dbe9bde7766d4540e50aef72112452c03b0c9c22766d4540bddccc8d0e2452c01d210379766d45402e39ee940e2452c0f95e8dfd766d454088b201220e2452c04658f90a776d454028c1d1440e2452c01b159392796d4540346cefae0e2452c063dbfd85796d4540",-72.56347974166667,42.855228325000006)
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

    blk(-11.6,-4.5,-3.4,2.5,5.2,7.8)                # west ell (L leg)
    blk(-4.5,5.5,-5.5,4.2,6.8,10.4,roof='gv')       # gable-front main block
    s.B.g.triangle('trim',P(T(-4.5,4.36),6.8),P(T(5.5,4.36),6.8),P(T(0.5,4.36),10.4))
    s.win(fN(-4.5,5.5,4.42),0.5,1.7,7.55,9.25,'disc')     # sunburst ornament
    for h0,h1 in ((1.0,3.0),(4.2,6.2)):
        for u in (-2.8,0.5,3.8):
            if h0<2 and u>3: continue
            s.win(fN(-4.5,5.5,4.2),(u+4.5)/10.0,1.0,h0,h1,'rect')
    s.win(fN(-4.5,5.5,4.2),0.83,1.35,0.15,2.95,'door')    # right-bay entrance
    s.win(fN(-4.5,5.5,4.2),0.83,1.3,3.05,3.75,'arch',mat='trim')  # shell fanlight
    s.box(-4.3,5.3,4.2,5.85,0,0.35,mat='trim')      # porch deck
    for u in (-4.0,-1.15,1.85,5.0):                 # paired Ionic columns
        for du in (-0.19,0.19):
            s.column(u+du,5.6,0.35,3.4,r=0.13)
            s.box(u+du-0.2,u+du+0.2,5.4,5.8,3.22,3.42,mat='trim')
    s.box(-4.3,5.3,5.35,5.85,3.4,3.65,mat='trim')   # entablature
    for u in (-2.8,0.5,3.8):                        # three open pediments
        s.roof_gable(u-1.55,u+1.55,4.2,5.9,3.65,4.75,axis='v',gable='trim')
    s.steps(fN(-4.3,5.3,5.85),0.83,w=2.2,top=0.35,n=2)
    for h0,h1 in ((1.0,3.0),(4.2,6.2)):
        W(fE(5.5,-5.5,4.2),4,h0,h1,1.0); W(fS(-4.5,5.5,-5.5),4,h0,h1,1.0)
        W(fN(-11.6,-4.5,2.5),3,h0,min(h1,5.0),0.95); W(fS(-11.6,-4.5,-3.4),3,h0,min(h1,5.0),0.95)
    W(fW(-11.6,-3.4,2.5),2,1.0,3.0,0.95)
    s.chimney(0.5,-2.0,9.2,10.9,w=0.85,mat='accent')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.8m/total 10.4m from documented stories/roof form in Section 7; Overture height 11.2 corroborates order of magnitude (towers/spires excluded there).',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__": main()
