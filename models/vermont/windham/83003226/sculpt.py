#!/usr/bin/env python3
"""Miss Bellows Falls Diner (83003226), Bellows Falls, Windham County, VT.
Evidence: Miss Bellows Falls Diner 1941 Worcester Lunch Car #771: 16x30ft barrel-roof porcelain-enamel metal panels gray with red striping/lettering, band of 8 sash red transoms, end entrances, vestibules + hip-roof kitchen wing additions.
Match: Chosen 7827a67e score 0.0, dist 0.0m, area 105m2; evidence ['reassigned at published 90 Rockingham St coordinates; merged footprint includes vestibules/kitchen wing, barrel diner modelled within it; lettering plain band']. Rejected neighbours: 585a64fe (18, 236m), 7cc20882 (3, 37m), 1b2b4091 (0, 297m).
Footprint problem: reassigned at published 90 Rockingham St coordinates; merged footprint includes vestibules/kitchen wing, barrel diner modelled within it; lettering plain band
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 137 deg
(long axis of footprint), front facade on N side. Explicit dimensions
from evidence; stage-5 fix of the independent judge largest discrepancy
(rounds/stage-5.gltf; awaiting independent re-judge, no score claimed)."""
import math, sys
from pathlib import Path
REF="83003226"; NAME='Miss Bellows Falls Diner'; GERS="7827a67e-0e8a-483c-8601-c38b8b5822b9"
ANG=137; EAVE=3.0; TOTAL=4.6; FRONT="N"
WALL=[0.78, 0.78, 0.76, 1]; ROOF=[0.4, 0.4, 0.42, 1]; ACCENT=[0.55, 0.22, 0.18, 1]; TEXTURE="stucco"
ANCHOR=(-72.4466457, 43.13537567142857)
FOOTPRINTS=[{'gersId': '7827a67e-0e8a-483c-8601-c38b8b5822b9', 'version': 2, 'outline': [[-72.4465911, 43.1353364], [-72.4465484, 43.1353697], [-72.4466604, 43.1354462], [-72.4467011, 43.1354146], [-72.4467423, 43.135383], [-72.4466581, 43.1353247], [-72.4466185, 43.1353551], [-72.4465911, 43.1353364]]}]
U0,U1,V0,V1=(-6.23, 6.29, -4.91, 4.81)  # footprint bounds in frame (m)
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000008000000d24bd6f2941c52c0acfa01b4529145403185bd3f941c52c0462f59cb53914540c59a8015961c52c009af134d5691454095e535c0961c52c05133ff4355914540590f046d971c52c099b7ea3a5491454095ffda0b961c52c0a66bdc515291454078d2c265951c52c064ecdf5053914540d24bd6f2941c52c0acfa01b452914540",-72.4466457,43.13537567142857)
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

    s.walls(-6.1,3.0,-4.8,0.1,0,3.0)                # diner car 9.1x4.9m
    s.band(-6.1,3.0,-4.8,0.1,0,0.5,mat='roof',off=0.07)
    vc = -2.35
    for i in range(8):                               # barrel roof segments
        a,b = -1+2*i/8,-1+2*(i+1)/8
        ha = 3.0+1.4*math.sqrt(max(0.0,1-a*a)); hb = 3.0+1.4*math.sqrt(max(0.0,1-b*b))
        s.B.roof_quad('roof',(T(-6.35,vc+a*2.45),ha),(T(3.25,vc+a*2.45),ha),
                      (T(3.25,vc+b*2.45),hb),(T(-6.35,vc+b*2.45),hb))
    for u in (-6.1,3.0):                             # barrel end caps
        pts = [(vc+(-1+2*i/8)*2.45,3.0+1.4*math.sqrt(max(0.0,1-(-1+2*i/8)**2))) for i in range(9)]
        for i in range(8):
            s.B.g.triangle('wall',P(T(u,vc),3.0),P(T(u,pts[i][0]),pts[i][1]),P(T(u,pts[i+1][0]),pts[i+1][1]))
    W(fS(-6.1,3.0,-4.8),8,1.35,2.65,0.85,mat='roof')      # band of 8 sash
    W(fN(-6.1,3.0,0.1),6,1.35,2.65,0.85,mat='roof')
    for i in range(8):                               # red transoms + striping
        u = -6.1+(i+0.5)/8*9.1
        s.box(u-0.42,u+0.42,-4.94,-4.8,2.7,2.95,mat='accent')
    s.box(-6.1,3.0,-4.93,-4.8,1.12,1.32,mat='accent')
    s.box(-6.1,3.0,-0.03,0.1,1.12,1.32,mat='accent')
    s.box(-5.6,2.6,-5.05,-4.72,3.02,3.48,mat='accent')    # lettering fascia
    for i in range(9):
        u = -5.2+i*0.88
        s.box(u,u+0.5,-5.14,-5.05,3.14,3.36,mat='trim')
    s.win(fW(-6.1,-4.8,0.1),0.5,1.25,0.15,2.7,'door')     # west end entrance
    s.win(fE(3.0,-4.8,0.1),0.5,1.25,0.15,2.7,'door')      # east end entrance
    s.walls(3.0,6.2,-4.8,-0.6,0,3.1,mat='trim')     # glass-block vestibule
    s.box(2.9,6.3,-4.9,-0.5,3.1,3.32,mat='roof')
    for i in range(7):
        u = 3.25+i*0.48; s.box(u,u+0.07,-4.92,-4.8,0.6,2.9,mat='accent')
    for h in (1.15,1.75,2.35):
        s.box(3.05,6.15,-4.92,-4.8,h,h+0.07,mat='accent')
    s.win(fS(3.0,6.2,-4.8),0.5,1.3,0.15,2.7,'door')
    blk(-3.1,6.2,0.2,4.7,3.2,4.6,roof='hip')        # hip-roof kitchen wing
    W(fN(-3.1,6.2,4.7),5,1.1,2.7,0.9,mat='roof')
    W(fE(6.2,0.2,4.7),3,1.1,2.7,0.9,mat='roof'); W(fW(-3.1,0.2,4.7),2,1.1,2.7,0.9,mat='roof')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 3.0m/total 4.4m from documented stories/roof form in Section 7; Overture height 3.4 corroborates order of magnitude (towers/spires excluded there).',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__": main()
