#!/usr/bin/env python3
"""Wheelock House (86001033), Townshend, Windham County, VT.
Evidence: c.1858 Wheelock House Greek Revival: 2.5-story clapboard slate gable roof, 5-bay eaves front with 3-bay columned portico octagonal columns, paneled corner pilasters, pedimented gables, 6/6 sash, 1.5-story east ell + shed, barn separate.
Match: Chosen 6ad8cf80 score 26.0, dist 39.0m, area 184m2, named 'Wheelock House'; evidence ["name-sim 1.00 'Wheelock House'"]. Rejected neighbours: 843411cb (7, 33m), 36c06245 (0, 57m).
Footprint problem: named footprint 39m from NRHP point; ell merged, barn separate
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 105 deg
(long axis of footprint), front facade on S side. Explicit dimensions
from evidence; stage-5 fix of the independent judge largest discrepancy
(rounds/stage-5.gltf; awaiting independent re-judge, no score claimed)."""
import math, sys
from pathlib import Path
REF="86001033"; NAME='Wheelock House'; GERS="6ad8cf80-2aa5-48ec-afcd-77c40e99c9b0"
ANG=105; EAVE=6.8; TOTAL=10.9; FRONT="S"
WALL=[0.93, 0.92, 0.88, 1]; ROOF=[0.32, 0.34, 0.38, 1]; ACCENT=[0.25, 0.25, 0.27, 1]; TEXTURE="clapboard"
ANCHOR=(-72.66345185, 43.033327299999996)
FOOTPRINTS=[{'gersId': '6ad8cf80-2aa5-48ec-afcd-77c40e99c9b0', 'version': 1, 'outline': [[-72.663401, 43.0334058], [-72.6635484, 43.0333779], [-72.6635027, 43.0332488], [-72.6633553, 43.0332767], [-72.663401, 43.0334058]]}]
U0,U1,V0,V1=(-7.44, 7.44, -6.24, 6.24)  # footprint bounds in frame (m)
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000050000008ec87729752a52c0943f29a4468445400a54b593772a52c05f741eba45844540b15307d4762a52c0cd50267f4184454036c8c969742a52c0021c3169428445408ec87729752a52c0943f29a446844540",-72.66345185,43.033327299999996)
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

    blk(-7.4,1.5,-6.2,3.5,6.8,10.4)                 # main block
    blk(1.5,7.4,-2.5,3.5,4.2,6.4)                   # 1.5-story east ell
    blk(3.0,7.4,3.5,6.1,2.8,3.6,roof='shedv')       # shed
    for h0,h1 in ((1.0,2.9),(4.1,6.0)):
        W(fS(-7.4,1.5,-6.2),5,h0,h1,1.0,skip=(2,))  # 5-bay eaves front
        W(fN(-7.4,1.5,3.5),5,h0,h1,1.0)
        W(fW(-7.4,-6.2,3.5),4,h0,h1,0.95,skip=(1,) if h0<2 else ())  # 4-bay gable
    s.win(fS(-7.4,1.5,-6.2),0.5,1.4,0.15,2.9,'door')
    s.win(fS(-7.4,1.5,-6.2),0.5,1.25,4.1,6.0,'door')      # door onto portico roof
    s.win(fW(-7.4,-6.2,3.5),0.375,1.25,0.15,2.9,'door')   # off-center 2nd entrance
    s.box(-5.9,0.0,-8.0,-6.2,0,0.35,mat='trim')     # portico deck
    for u in (-5.65,-3.85,-2.05,-0.25):             # tetrastyle octagonal columns
        s.cyl(u,-7.7,0.24,0.35,6.2,mat='trim',seg=8)
        s.box(u-0.32,u+0.32,-8.02,-7.38,0.35,0.8,mat='trim')
        s.box(u-0.32,u+0.32,-8.02,-7.38,5.75,6.2,mat='trim')
    s.box(-5.9,0.0,-8.05,-6.15,6.2,6.8,mat='trim')  # Doric entablature
    for i in range(7):                               # triglyphs
        u = -5.55+i*0.85; s.box(u,u+0.34,-8.18,-8.05,6.28,6.72,mat='accent')
    s.box(-5.95,0.05,-8.1,-6.1,6.8,7.02,mat='roof')
    s.steps(fS(-5.9,0.0,-8.0),0.5,w=2.6,top=0.35,n=2)
    for u,v in ((-7.4,-6.2),(1.5,-6.2),(-7.4,3.5),(1.5,3.5)):
        s.box(u-0.24,u+0.24,v-0.24,v+0.24,0,6.8,mat='trim')   # paneled pilasters
        s.box(u-0.13,u+0.13,v-0.3,v+0.3,1.2,5.6,mat='wall')
    s.B.g.triangle('trim',P(T(-7.54,-6.2),6.8),P(T(-7.54,3.5),6.8),P(T(-7.54,-1.35),10.4))
    s.B.g.triangle('trim',P(T(1.64,-6.2),6.8),P(T(1.64,3.5),6.8),P(T(1.64,-1.35),10.4))
    W(fS(1.5,7.4,-2.5),3,1.0,2.8,0.9); W(fE(7.4,-2.5,3.5),2,1.0,2.8,0.9)
    W(fN(3.0,7.4,6.1),2,0.9,2.3,0.85)
    s.chimney(-6.0,-1.35,9.0,10.9,w=0.8,mat='accent')
    s.chimney(0.5,-1.35,9.0,10.9,w=0.8,mat='accent')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.8m/total 10.4m from documented stories/roof form in Section 7; Overture height 10.2 corroborates order of magnitude (towers/spires excluded there).',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__": main()
