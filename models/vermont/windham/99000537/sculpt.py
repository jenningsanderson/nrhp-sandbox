#!/usr/bin/env python3
"""Hall, William A., House (99000537), Rockingham, Windham County, VT.
Evidence: William A. Hall House Colonial Revival: 2.5-story hip-roof clapboard main block shallow ell + 2-story rear wing, granite foundation brick chimneys asphalt roofs, multi-bay Tuscan veranda east/south, gabled portico broken pediment, twin bow windows, dormers; garage separate.
Match: Chosen d97a4714 score 17.8, dist 22.2m, area 206m2; evidence ['dist 22.2m']. Rejected neighbours: 4a74f97d (35, 5m), 306ed64d (13, 27m).
Footprint problem: reassigned by size: nearest 63m2 is fragment/garage; chosen 206m2 house footprint 22m west
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 89 deg
(long axis of footprint), front facade on S side. Explicit dimensions
from evidence; stage-5 fix of the independent judge largest discrepancy
(rounds/stage-5.gltf; awaiting independent re-judge, no score claimed)."""
import math, sys
from pathlib import Path
REF="99000537"; NAME='Hall, William A., House'; GERS="d97a4714-8204-4c20-bff0-6182063baf87"
ANG=89; EAVE=7.2; TOTAL=11.3; FRONT="S"
WALL=[0.93, 0.92, 0.88, 1]; ROOF=[0.25, 0.25, 0.27, 1]; ACCENT=[0.25, 0.25, 0.27, 1]; TEXTURE="clapboard"
ANCHOR=(-72.4455604263158, 43.130031047368426)
FOOTPRINTS=[{'gersId': 'd97a4714-8204-4c20-bff0-6182063baf87', 'version': 1, 'outline': [[-72.4455063, 43.13006], [-72.4455051, 43.1301256], [-72.4455281, 43.1301259], [-72.4455277, 43.1301526], [-72.4456218, 43.1301535], [-72.4456234, 43.130068], [-72.4456261, 43.130068], [-72.4456281, 43.1299713], [-72.4456135, 43.1299712], [-72.4456135, 43.1299699], [-72.4456047, 43.1299628], [-72.4455797, 43.1299626], [-72.4455709, 43.1299689], [-72.4455601, 43.1299688], [-72.4455601, 43.1299713], [-72.4454802, 43.1299706], [-72.445479, 43.1300293], [-72.4455105, 43.1300296], [-72.4455093, 43.13006], [-72.4455063, 43.13006]]}]
U0,U1,V0,V1=(-7.61, 13.48, -6.63, 5.41)  # footprint bounds in frame (m)
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000140000005e2adb2c831c52c046425bcea5904540e1acd227831c52c0aa2fa6f4a7904540bdbc4a88831c52c0696e2af7a7904540933d9d86831c52c0a43e24d7a89045409e584c11851c52c0dffab0dea890454045550218851c52c0c9207711a69045409e6f5523851c52c0c9207711a69045406eebb82b851c52c0957549e6a2904540fd497cee841c52c000b672e5a2904540fd497cee841c52c071fb8adaa2904540695c93c9841c52c02ad9fb9ea2904540bcd0b760841c52c0005a4e9da290454028e3ce3b841c52c0a17f27d2a2904540c279820e841c52c00cc050d1a2904540c279820e841c52c0957549e6a2904540ff8062bf821c52c083386ae0a290454082035aba821c52c0c982d3cca490454093e1783e831c52c088c157cfa490454016647039831c52c046425bcea59045405e2adb2c831c52c046425bcea5904540",-72.4455604263158,43.130031047368426)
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

    blk(-6.6,-1.0,-1.0,5.3,6.0,8.8,roof='hip')      # south ell / rear wing
    blk(-1.0,13.4,-4.2,5.3,7.2,10.8,roof='hip')     # main block
    s.band(-1.0,13.4,-4.2,5.3,6.85,7.2,mat='trim',off=0.14)   # entablature
    s.brackets(fS(-1.0,13.4,-4.2),6.85,22)          # modillions
    for h0,h1 in ((1.0,3.2),(4.4,6.6)):
        W(fN(-1.0,13.4,5.3),5,h0,h1,1.05)
        W(fS(-1.0,13.4,-4.2),5,h0,h1,1.05,skip=(1,3))     # bows at bays 2,4
    for u in (3.32,9.08):                            # twin bow windows, east
        s.cyl(u,-4.2,1.55,0.35,6.9,mat='wall',seg=18)
        s.cyl(u,-4.2,1.72,6.9,7.22,mat='trim',seg=18)
        s.cyl(u,-4.2,1.62,3.55,3.85,mat='trim',seg=18)
        for h0,h1 in ((1.0,3.2),(4.4,6.6)):
            for a in (-2.25,-1.57,-0.89):
                p = (u+1.53*math.cos(a-0.17),-4.2+1.53*math.sin(a-0.17))
                q = (u+1.53*math.cos(a+0.17),-4.2+1.53*math.sin(a+0.17))
                s.win((p,q),0.5,0.72,h0,h1,'rect')
    s.box(-1.0,13.4,-6.2,-4.2,0,0.35,mat='trim')    # east veranda, 5 bays
    s.box(-1.0,13.4,-6.38,-4.12,3.5,3.82,mat='roof')
    s.box(-1.0,13.4,-6.42,-6.2,3.18,3.5,mat='trim') # denticulated entablature
    for i in range(24):
        u = -0.7+i*0.6; s.box(u,u+0.26,-6.52,-6.42,3.22,3.46,mat='trim')
    for u in (-0.6,2.4,5.4,8.4,11.4,13.2):          # Tuscan columns
        s.cyl(u,-6.0,0.16,0.35,3.5,mat='trim',seg=12)
        s.box(u-0.24,u+0.24,-6.24,-5.76,0.35,0.72,mat='trim')
        s.box(u-0.24,u+0.24,-6.24,-5.76,3.14,3.5,mat='trim')
    s.rail(((-0.6,-6.0),(2.4,-6.0)),0.4,1.28,n=8)
    s.rail(((11.4,-6.0),(13.2,-6.0)),0.4,1.28,n=5)
    s.box(-6.6,-1.0,-6.2,-4.2,0,0.35,mat='trim')    # south veranda wrap, 3 bays
    s.box(-6.6,-1.0,-6.38,-4.12,3.5,3.82,mat='roof')
    for u in (-6.4,-3.8,-1.2):
        s.cyl(u,-6.0,0.16,0.35,3.5,mat='trim',seg=12)
        s.box(u-0.24,u+0.24,-6.24,-5.76,3.14,3.5,mat='trim')
    for h0,h1 in ((1.0,2.9),(3.9,5.7)):
        W(fW(-6.6,-1.0,5.3),3,h0,h1,0.95,skip=(0,) if h0<2 else ())
        W(fN(-6.6,-1.0,5.3),2,h0,h1,0.95)
    s.win(fW(-6.6,-1.0,5.3),1/6,1.45,0.15,2.9,'door')     # south entrance
    s.box(-8.3,-6.6,-1.3,1.7,0,0.35,mat='trim')     # gabled portico
    for v in (-1.05,1.45):
        for du in (-0.16,0.16):
            s.cyl(-8.05+du,v,0.13,0.35,3.3,mat='trim',seg=10)
        s.box(-8.42,-7.68,v-0.3,v+0.3,0.35,0.95,mat='trim')
    s.roof_gable(-8.45,-6.55,-1.5,1.9,3.3,4.5,axis='u',gable='trim')
    s.box(-8.62,-8.45,-1.5,-0.25,3.3,3.95,mat='trim')     # broken pediment
    s.box(-8.62,-8.45,0.65,1.9,3.3,3.95,mat='trim')
    s.win(fW(-8.62,-1.5,1.9),0.5,0.6,3.55,4.15,'disc')
    s.steps(fW(-8.3,-1.3,1.7),0.5,w=2.2,top=0.35,n=2)
    s.cyl(13.4,0.55,1.7,0.35,6.9,mat='wall',seg=18)       # north tripartite bow
    s.cyl(13.4,0.55,1.86,6.9,7.22,mat='trim',seg=18)
    for h0,h1 in ((1.0,3.2),(4.4,6.6)):
        for a in (-0.68,0.0,0.68):
            p = (13.4+1.68*math.cos(a-0.17),0.55+1.68*math.sin(a-0.17))
            q = (13.4+1.68*math.cos(a+0.17),0.55+1.68*math.sin(a+0.17))
            s.win((p,q),0.5,0.78,h0,h1,'rect')
    s.dormer(5.6,-3.55,'S',7.35,w=1.25,h=1.5)       # twin dormers, east slope
    s.dormer(8.4,-3.55,'S',7.35,w=1.25,h=1.5)
    s.chimney(3.0,0.55,9.8,11.3,w=0.85,mat='roof')
    s.chimney(9.5,0.55,9.8,11.3,w=0.85,mat='roof')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.2m/total 10.8m from documented stories/roof form in Section 7; Overture height 10.3 corroborates order of magnitude (towers/spires excluded there).',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__": main()
