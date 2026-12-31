#!/usr/bin/env python3
"""Christ Church (82001707), Guilford, Windham County, VT.
Evidence: 1818 Christ Church Guilford: 1-story temple-form clapboard 38ft 3-bay north gable front x 50ft 4-bay deep, Guilford slate gable roof, dentil cornice, 20/20 sash semicircular blind arches, central 2-stage bell tower 12x16.5x60ft Gothic crenellation/pinnacles, rear sacristy wing.
Match: Chosen 968a3b8e score 25.0, dist 42.9m, area 259m2, named 'Christ Church'; evidence ["name-sim 1.00 'Christ Church'"]. Rejected neighbours: d6853fdd (13, 171m), 38dbc3e7 (4, 36m).
Footprint problem: named footprint 43m south of NRHP point; sacristy merged in outline
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 88 deg
(long axis of footprint), front facade on E side. Explicit dimensions
from evidence; stage-5 fix of the independent judge largest discrepancy
(rounds/stage-5.gltf; awaiting independent re-judge, no score claimed)."""
import math, sys
from pathlib import Path
REF="82001707"; NAME='Christ Church'; GERS="968a3b8e-f00f-4bb1-9799-e9efe729da31"
ANG=88; EAVE=5.2; TOTAL=18.3; FRONT="E"
WALL=[0.93, 0.92, 0.88, 1]; ROOF=[0.32, 0.34, 0.38, 1]; ACCENT=[0.25, 0.25, 0.27, 1]; TEXTURE="clapboard"
ANCHOR=(-72.57451128333334, 42.81571653333333)
FOOTPRINTS=[{'gersId': '968a3b8e-f00f-4bb1-9799-e9efe729da31', 'version': 1, 'outline': [[-72.5746151, 42.8156117], [-72.5744461, 42.8156087], [-72.5744401, 42.8157517], [-72.5744801, 42.8157527], [-72.5744792, 42.8157857], [-72.5746071, 42.8157887], [-72.5746151, 42.8156117]]}]
U0,U1,V0,V1=(-11.88, 7.73, -5.74, 8.1)  # footprint bounds in frame (m)
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000070000006b92697ec62452c013ded4f665684540253493b9c32452c0a26aaadd65684540b4c068a0c32452c005943c8d6a684540fb6c2e48c42452c0d50fa0956a684540dd0e6844c42452c0b10573aa6b68454029a3db5cc62452c022799dc36b6845406b92697ec62452c013ded4f665684540",-72.57451128333334,42.81571653333333)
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

    blk(-11.8,-7.5,-5.6,0.8,3.2,4.6)                # rear sacristy wing
    blk(-7.5,7.7,-2.4,8.1,5.2,8.8)                  # nave 15.2x10.5m
    W(fN(-7.5,7.7,8.1),4,1.2,4.4,1.05,'gothic')
    W(fS(-7.5,7.7,-2.4),4,1.2,4.4,1.05,'gothic')
    for u in (-5.6,-1.8,2.0,5.8):                   # blind-arch trim over sash
        s.box(u-0.65,u+0.65,8.02,8.24,4.4,4.72,mat='trim')
        s.box(u-0.65,u+0.65,-2.54,-2.32,4.4,4.72,mat='trim')
    for v in (-0.9,6.6):                             # 3-bay front, tower centre
        s.win(fE(7.7,-2.4,8.1),(v+2.4)/10.5,1.05,1.2,4.4,'gothic')
    W(fW(-7.5,-2.4,8.1),2,1.2,4.4,1.05,'gothic')
    s.brackets(fN(-7.5,7.7,8.1),5.15,16); s.brackets(fS(-7.5,7.7,-2.4),5.15,16)
    s.brackets(fE(7.7,-2.4,8.1),5.15,12)            # dentil cornice
    W(fS(-11.8,-7.5,-5.6),2,1.0,2.8,0.9); W(fW(-11.8,-5.6,0.8),2,1.0,2.8,0.9)
    s.win(fS(-11.8,-7.5,-5.6),0.5,1.2,0.15,2.7,'door')
    s.walls(4.9,7.7,1.0,4.7,0,9.5)                  # tower stage 1 (engaged)
    s.band(4.9,7.7,1.0,4.7,0,0.55,mat='accent',off=0.06)
    cren(4.9,7.7,1.0,4.7,9.5); pinn(4.9,7.7,1.0,4.7,9.5,10.7)
    s.walls(5.25,7.4,1.35,4.35,9.5,16.8)            # tower stage 2
    cren(5.25,7.4,1.35,4.35,16.8); pinn(5.25,7.4,1.35,4.35,16.8,18.3)
    s.box(5.25,7.4,1.35,4.35,16.8,17.05,mat='roof')
    s.win(fE(7.7,1.0,4.7),0.5,1.5,0.15,3.2,'door')
    s.steps(fE(7.7,1.0,4.7),0.5,w=2.6,top=0.6,n=3)
    s.win(fE(7.7,1.0,4.7),0.5,0.95,5.4,8.6,'gothic')      # blind-arch sash
    s.win(fE(7.4,1.35,4.35),0.5,0.95,11.2,15.6,'gothic')
    s.win(fN(5.25,7.4,4.35),0.5,0.95,11.2,15.6,'gothic')
    s.win(fS(5.25,7.4,1.35),0.5,0.95,11.2,15.6,'gothic')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 5.2m/total 8.8m from documented stories/roof form in Section 7; Overture height 9.6 corroborates order of magnitude (towers/spires excluded there).',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__": main()
