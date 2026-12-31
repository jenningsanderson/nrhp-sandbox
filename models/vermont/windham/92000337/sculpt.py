#!/usr/bin/env python3
"""District No. 1 Schoolhouse (92000337), Somerset, Windham County, VT.
Evidence: District No.1 Schoolhouse Somerset: 1-story 2x2-bay clapboard vernacular 13.5x24.5ft, standing-seam metal gable roof box cornice, west gable entrance, 2/2 sash north/south, stone skirt/piers, rear ridge chimney.
Match: Chosen c22e021b score 6.5, dist 33.5m, area 56m2; evidence []. Rejected neighbours: 3198c246 (0, 274m), 13b9268c (0, 294m).
Footprint problem: assumptive nearest 34m in forest clearing; footprint larger than 13.5x24.5ft, modelled within outline flagged
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 174 deg
(long axis of footprint), front facade on E side. Explicit dimensions
from evidence; stage-5 fix of the independent judge largest discrepancy
(rounds/stage-5.gltf; awaiting independent re-judge, no score claimed)."""
import math, sys
from pathlib import Path
REF="92000337"; NAME='District No. 1 Schoolhouse'; GERS="c22e021b-3b26-4a76-92a1-a2968789ae0d"
ANG=174; EAVE=3.4; TOTAL=6.2; FRONT="E"
WALL=[0.93, 0.92, 0.88, 1]; ROOF=[0.55, 0.57, 0.58, 1]; ACCENT=[0.55, 0.3, 0.24, 1]; TEXTURE="clapboard"
ANCHOR=(-72.9836811, 42.961549125)
FOOTPRINTS=[{'gersId': 'c22e021b-3b26-4a76-92a1-a2968789ae0d', 'version': 1, 'outline': [[-72.9837342, 42.9615806], [-72.9837424, 42.9615271], [-72.983628, 42.9615177], [-72.9836198, 42.9615711], [-72.9837342, 42.9615806]]}]
U0,U1,V0,V1=(-4.71, 4.71, -3.01, 3.0)  # footprint bounds in frame (m)
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000050000003b3d4a80f53e52c0e9bbb612157b454011ecaea2f53e52c0de5bec51137b454083dbdac2f33e52c038031203137b4540ad2c76a0f33e52c0aea305c3147b45403b3d4a80f53e52c0e9bbb612157b4540",-72.9836811,42.961549125)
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

    blk(-3.7,3.7,-2.05,2.05,3.4,5.8)                # 7.4x4.1m = 24.5x13.5ft
    s.band(-3.7,3.7,-2.05,2.05,0,0.5,mat='trim',off=0.09)    # stone skirt
    for u,v in ((-3.7,-2.05),(-3.7,2.05),(3.7,-2.05),(3.7,2.05)):
        s.box(u-0.32,u+0.32,v-0.32,v+0.32,0,0.62,mat='trim')  # piers
    s.band(-3.7,3.7,-2.05,2.05,3.14,3.44,mat='trim',off=0.14)  # box cornice
    s.win(fE(3.7,-2.05,2.05),0.68,1.2,0.1,2.55,'door')    # offset west entrance
    s.win(fE(3.7,-2.05,2.05),0.34,0.55,2.62,3.12,'rect',mat='roof')  # square panel
    W(fN(-3.7,3.7,2.05),2,1.0,2.7,0.95,mat='roof')  # 2-bay eaves facades
    W(fS(-3.7,3.7,-2.05),2,1.0,2.7,0.95,mat='roof')
    W(fW(-3.7,-2.05,2.05),2,1.0,2.7,0.9,mat='roof') # 2-bay rear
    s.chimney(-3.2,0,5.2,6.2,w=0.55,mat='accent')   # rear ridge chimney
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 3.4m/total 5.8m from documented stories/roof form in Section 7; Overture height None corroborates order of magnitude (towers/spires excluded there).',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__": main()
