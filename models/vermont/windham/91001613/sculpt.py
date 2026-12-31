#!/usr/bin/env python3
"""Oak Hill Cemetery Chapel (91001613), Bellows Falls, Windham County, VT.
Evidence: Oak Hill Cemetery Chapel: 1.5-story 3x3-bay Gothic/Queen Anne vernacular 20.5x26.5ft, board-and-batten, gable roof stick screen gable peak, 3-bay hip-roof front porch turned posts stick balustrade, brick foundation.
Match: Chosen 3b94698e score 12.0, dist 28.0m, area 69m2; evidence []. Rejected neighbours: 8b78da14 (5, 35m), 8a915e91 (2, 38m).
Footprint problem: assumptive nearest 28m, size matches 20.5x26.5ft + porch
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 178 deg
(long axis of footprint), front facade on S side. Explicit dimensions
from evidence; stage-5 fix of the independent judge largest discrepancy
(rounds/stage-5.gltf; awaiting independent re-judge, no score claimed)."""
import math, sys
from pathlib import Path
REF="91001613"; NAME='Oak Hill Cemetery Chapel'; GERS="3b94698e-c6ad-4ff7-9c92-2e66add7535e"
ANG=178; EAVE=4.2; TOTAL=7.7; FRONT="S"
WALL=[0.9, 0.86, 0.76, 1]; ROOF=[0.25, 0.25, 0.27, 1]; ACCENT=[0.45, 0.34, 0.26, 1]; TEXTURE="shingle"
ANCHOR=(-72.4519819875, 43.1255180625)
FOOTPRINTS=[{'gersId': '3b94698e-c6ad-4ff7-9c92-2e66add7535e', 'version': 1, 'outline': [[-72.452068, 43.1254892], [-72.4519632, 43.125487], [-72.4519632, 43.12549], [-72.4519421, 43.1254895], [-72.4519401, 43.1255444], [-72.451957, 43.1255447], [-72.4519566, 43.1255487], [-72.4520657, 43.125551], [-72.452068, 43.1254892]]}]
U0,U1,V0,V1=(-3.35, 6.92, -3.46, 3.43)  # footprint bounds in frame (m)
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000090000005ce49eaeee1c52c02700b50710904540b6bf0ef7ec1c52c05d8940f50f904540b6bf0ef7ec1c52c0cefc6a0e10904540e0cb8e9eec1c52c0e63e390a1090454010502b96ec1c52c01519c2d611904540b08c0dddec1c52c0d35746d911904540870d60dbec1c52c01547d4fa119045402d49f9a4ee1c52c0747d1f0e129045405ce49eaeee1c52c02700b50710904540",-72.4519819875,43.1255180625)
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

    blk(-1.7,6.9,-3.1,3.1,4.2,7.2)                  # chapel 8.6x6.2m
    s.band(-1.7,6.9,-3.1,3.1,0,0.65,mat='accent',off=0.08)   # brick foundation
    for i in range(14):                              # board-and-batten
        u = -1.4+i*0.62
        s.box(u-0.055,u+0.055,3.1,3.23,0.65,4.2,mat='wall')
        s.box(u-0.055,u+0.055,-3.23,-3.1,0.65,4.2,mat='wall')
    s.win(fW(-1.7,-3.1,3.1),0.5,1.3,0.15,2.9,'door')      # central entrance
    W(fW(-1.7,-3.1,3.1),3,1.0,3.2,0.95,skip=(1,))
    s.win(fW(-1.7,-3.1,3.1),0.5,0.9,4.7,6.1,'rect')       # gable window
    s.box(-1.92,-1.78,-0.09,0.09,6.15,7.15,mat='trim')    # stick screen
    s.box(-1.92,-1.78,-0.85,0.85,6.72,6.86,mat='trim')
    s.box(-1.92,-1.78,-0.14,0.14,5.95,6.3,mat='trim')     # pointed drop
    s.box(-3.35,-1.7,-3.1,3.1,0,0.35,mat='trim')    # porch deck
    s.roof_hip(-3.5,-1.55,-3.3,3.3,3.1,4.05,inset=0.85)   # hip porch roof
    for v in (-2.9,-0.97,0.97,2.9):                 # turned posts
        s.cyl(-3.15,v,0.11,0.35,3.1,mat='trim',seg=10)
        s.cyl(-3.15,v,0.175,1.55,1.8,mat='trim',seg=10)
        s.cyl(-3.15,v,0.16,2.8,3.1,mat='trim',seg=10)
    s.rail(((-3.15,-2.9),(-3.15,-0.85)),0.4,1.25,n=7)     # stick balustrade
    s.rail(((-3.15,0.85),(-3.15,2.9)),0.4,1.25,n=7)
    s.rail(((-3.15,-2.9),(-1.8,-2.9)),0.4,1.25,n=5)
    s.rail(((-3.15,2.9),(-1.8,2.9)),0.4,1.25,n=5)
    for i in range(9):                               # lattice skirt
        v = -2.85+i*0.71; s.box(-3.42,-3.3,v,v+0.09,0,0.35,mat='trim')
    s.steps(fW(-3.35,-3.1,3.1),0.5,w=1.7,top=0.35,n=2)
    W(fN(-1.7,6.9,3.1),3,1.0,3.2,0.95,skip=(2,))    # south eaves: door + 2 sash
    s.win(fN(-1.7,6.9,3.1),5/6,1.2,0.15,2.9,'door')
    W(fS(-1.7,6.9,-3.1),2,1.0,3.2,0.95)             # north eaves: 2 bays
    s.win(fE(6.9,-3.1,3.1),0.5,0.95,1.0,3.2,'rect')
    s.chimney(2.6,0,6.2,7.7,w=0.65,mat='accent')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.2m/total 7.2m from documented stories/roof form in Section 7; Overture height None corroborates order of magnitude (towers/spires excluded there).',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__": main()
