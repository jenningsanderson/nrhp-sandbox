#!/usr/bin/env python3
"""Guilford Center Meetinghouse (82001708), Guilford, Windham County, VT.
Evidence: 1837 Guilford Center Meetinghouse: 1-story Greek/Gothic Revival clapboard temple, slate gable roof, 4-bay east front 3-bay sides, 2-bay pedimented entrance pavilion twin doorways, 20/20 sash pointed-arch louver screens, crenelated engaged 2-stage bell tower.
Match: Chosen 509c8c8b score 13.2, dist 26.8m, area 196m2; evidence []. Rejected neighbours: 1f505f32 (2, 38m), 7ee3a321 (0, 209m).
Footprint problem: assumptive nearest 27m; Grange Hall footprint to north rejected as separate listed building
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 31 deg
(long axis of footprint), front facade on E side. Explicit dimensions
from evidence; stage-5 fix of the independent judge largest discrepancy
(rounds/stage-5.gltf; awaiting independent re-judge, no score claimed)."""
import math, sys
from pathlib import Path
REF="82001708"; NAME='Guilford Center Meetinghouse'; GERS="509c8c8b-0d38-4656-9cb5-e1c6f0f840c2"
ANG=31; EAVE=5.4; TOTAL=14.4; FRONT="E"
WALL=[0.93, 0.92, 0.88, 1]; ROOF=[0.32, 0.34, 0.38, 1]; ACCENT=[0.25, 0.25, 0.27, 1]; TEXTURE="clapboard"
ANCHOR=(-72.62462256111111, 42.791928444444444)
FOOTPRINTS=[{'gersId': '509c8c8b-0d38-4656-9cb5-e1c6f0f840c2', 'version': 1, 'outline': [[-72.6244842, 42.7919143], [-72.6244835, 42.7919795], [-72.6245459, 42.7919799], [-72.6245457, 42.7919983], [-72.6246122, 42.7919987], [-72.6246124, 42.7919841], [-72.6246618, 42.7919844], [-72.6246623, 42.7919361], [-72.6247532, 42.7919367], [-72.6247537, 42.7918892], [-72.6247254, 42.791889], [-72.624726, 42.7918338], [-72.6246624, 42.7918334], [-72.6246615, 42.7919164], [-72.6246126, 42.7919161], [-72.6246127, 42.7919039], [-72.6245454, 42.7919035], [-72.6245452, 42.7919147], [-72.6244842, 42.7919143]]}]
U0,U1,V0,V1=(-12.63, 12.64, -7.33, 6.95)  # footprint bounds in frame (m)
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000001300000099f7938cf72752c00cdea1725d6545401059a489f72752c01ccd91955f65454075d65d8ff82752c070cbec985f654540e016878ef82752c06a7e463360654540b0eb72a5f92752c0bd7ca1366065454045ab49a6f92752c0db3928bc5f654540df837c75fa2752c09978acbe5f654540d3629577fa2752c0ca0281295e6545409184d8f4fb2752c04780892e5e6545408563f1f6fb2752c01e0714a05c654540c17e3e80fb2752c0f487669e5c6545407fbdc282fb2752c0076f59cf5a6545409ec20078fa2752c0b470fecb5a65454080643a74fa2752c041953f845d654540da6a20a7f92752c08356bb815d654540a4ca8ba7f92752c09509641b5d65454081f7448df82752c0410b09185d654540ec376e8cf82752c05fdcfc755d65454099f7938cf72752c00cdea1725d654540",-72.62462256111111,42.791928444444444)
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

    blk(-6.0,8.0,-4.6,4.6,5.4,9.0)                  # temple, inset from bbox
    W(fN(-6.0,8.0,4.6),3,1.2,4.4,1.05,'gothic')
    W(fS(-6.0,8.0,-4.6),3,1.2,4.4,1.05,'gothic')
    for u in (-3.7,1.0,5.7):                        # pointed-arch louver trim
        s.box(u-0.65,u+0.65,4.52,4.74,4.4,4.74,mat='trim')
        s.box(u-0.65,u+0.65,-4.74,-4.52,4.4,4.74,mat='trim')
    W(fE(8.0,-4.6,4.6),4,1.2,4.4,1.05,'gothic')     # 4-bay east front
    W(fW(-6.0,-4.6,4.6),2,1.2,4.4,1.05,'gothic')
    blk(8.0,10.6,-1.7,1.7,3.4,5.2)                  # pedimented entrance pavilion
    for t in (0.28,0.72):
        s.win(fE(10.6,-1.7,1.7),t,1.25,0.15,3.0,'door')   # twin doorways
    for v in (-1.5,1.5): s.column(10.75,v,0,3.4,r=0.14)
    s.steps(fE(10.6,-1.7,1.7),0.5,w=3.2,top=0.6,n=3)
    s.walls(6.2,8.8,-1.9,1.9,0,8.6)                 # engaged tower stage 1
    cren(6.2,8.8,-1.9,1.9,8.6); pinn(6.2,8.8,-1.9,1.9,8.6,9.8)
    s.walls(6.6,8.4,-1.5,1.5,8.6,13.2)              # stage 2
    cren(6.6,8.4,-1.5,1.5,13.2); pinn(6.6,8.4,-1.5,1.5,13.2,14.4)
    s.box(6.6,8.4,-1.5,1.5,13.2,13.45,mat='roof')
    s.win(fE(8.4,-1.5,1.5),0.5,0.95,9.6,12.4,'gothic')
    s.win(fN(6.6,8.4,1.5),0.5,0.95,9.6,12.4,'gothic')
    s.win(fS(6.6,8.4,-1.5),0.5,0.95,9.6,12.4,'gothic')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 5.4m/total 9.0m from documented stories/roof form in Section 7; Overture height 8.6 corroborates order of magnitude (towers/spires excluded there).',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__": main()
