#!/usr/bin/env python3
"""Londonderry Town House (83003227), South Londonderry, Windham County, VT.
Evidence: 1860 Londonderry Town House: originally 3x3-bay 1-story meetinghouse clapboard gable roof, square+octagonal steeple flush entry end, 9/6 and 12/12 sash, later 2-story front vestibule/entry porch and rear stage additions, theater interior.
Match: Chosen 21bd6981 score 39.9, dist 0.1m, area 397m2; evidence ['dist 0.1m']. Rejected neighbours: 0743fc59 (15, 272m), a32e9cf5 (12, 28m).
Footprint problem: none; footprint includes front/rear additions
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 168 deg
(long axis of footprint), front facade on E side. Explicit dimensions
from evidence; stage-5 fix of the independent judge largest discrepancy
(rounds/stage-5.gltf; awaiting independent re-judge, no score claimed)."""
import math, sys
from pathlib import Path
REF="83003227"; NAME='Londonderry Town House'; GERS="21bd6981-e98e-43fb-84a3-6854f2e612c9"
ANG=168; EAVE=5.6; TOTAL=15.4; FRONT="E"
WALL=[0.93, 0.92, 0.88, 1]; ROOF=[0.25, 0.25, 0.27, 1]; ACCENT=[0.25, 0.25, 0.27, 1]; TEXTURE="clapboard"
ANCHOR=(-72.814199545, 43.1947616375)
FOOTPRINTS=[{'gersId': '21bd6981-e98e-43fb-84a3-6854f2e612c9', 'version': 1, 'outline': [[-72.8140872, 43.1946798], [-72.8140868, 43.1946812], [-72.8140843, 43.1946895], [-72.8140836, 43.194692], [-72.8140514, 43.1948001], [-72.8140512, 43.1948008], [-72.8140628, 43.1948026], [-72.8140808, 43.1948054], [-72.8140997, 43.1948084], [-72.8141144, 43.1948108], [-72.8141293, 43.1948131], [-72.814148, 43.1948161], [-72.8141662, 43.1948189], [-72.8141816, 43.1948214], [-72.8142031, 43.1948248], [-72.8142151, 43.1948267], [-72.8142401, 43.1948306], [-72.8142487, 43.194832], [-72.814277, 43.1948365], [-72.8142823, 43.1948373], [-72.8143066, 43.1948411], [-72.8143159, 43.1948426], [-72.8143435, 43.194847], [-72.8143992, 43.1948558], [-72.8144352, 43.1947358], [-72.8143738, 43.1947259], [-72.8143429, 43.1947209], [-72.814327, 43.1947184], [-72.8143133, 43.1947162], [-72.8142784, 43.1947105], [-72.8142394, 43.1947043], [-72.814228, 43.1947024], [-72.8142025, 43.1946983], [-72.814195, 43.1946971], [-72.8141655, 43.1946924], [-72.814162, 43.1946918], [-72.814136, 43.1946876], [-72.814129, 43.1946865], [-72.814099, 43.1946817], [-72.814096, 43.1946812], [-72.8140872, 43.1946798]]}]
U0,U1,V0,V1=(-10.88, 18.11, -6.81, 6.95)  # footprint bounds in frame (m)
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000029000000e70533011a3452c08e188744eb984540bd8685ff193452c0b1924550eb984540f92b09f5193452c0f3afe595eb984540708d19f2193452c07c65deaaeb984540d5100b6b193452c0f760ad35ef9845404051346a193452c0099e8c3bef984540f9b8db9a193452c08016a64aef9845404c135be6193452c0c70a2362ef984540bdcba0351a3452c0387e4d7bef984540f8cc48731a3452c02c746f8fef984540c98dc7b11a3452c08baabaa2ef984540a58636001b3452c0fc1de5bbef9845408da08c4c1b3452c0441262d3ef9845405140248d1b3452c0cdc75ae8ef98454051b351e71b3452c09139e004f0984540339aa6191c3452c09d71d014f0984540e02582821c3452c04aa18735f0984540df5394a61c3452c06d1b4641f0984540a438471d1d3452c097c80567f09845408c0d82331d3452c03ec5bb6df0984540affa6d991d3452c055359c8df098454038c76fc01d3452c00e6f319af0984540740d33341e3452c0a35c1abff0984540de78d21d1f3452c0cc37ec08f1984540852dd1b41f3452c0212e4a1aed984540086e49b31e3452c093173ec7ec984540b5ceae311e3452c081ac4c9dec984540fd4ffeee1d3452c0f8f65388ec984540a90c88b51d3452c02e80df75ec984540b67526231d3452c00ad80e46ec9845405787927f1c3452c0fe710c12ec98454033dfc14f1c3452c0f2391c02ec9845409274cde41b3452c01c8bb7dfeb984540456458c51b3452c02290a6d5eb98454004029d491b3452c0cf6339aeeb98454057e9ee3a1b3452c052e630a9eb984540c39fe1cd1a3452c0e777f585eb984540696e85b01a3452c0823cbb7ceb984540342db1321a3452c099507754eb9845407cf31b261a3452c0b1924550eb984540e70533011a3452c08e188744eb984540",-72.814199545,43.1947616375)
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

    blk(-10.8,-4.0,-6.8,6.8,4.6,7.4)                # rear stage addition
    blk(-4.0,11.0,-5.4,5.4,5.6,9.6)                 # original 3x3 meetinghouse
    blk(11.0,15.5,-3.4,3.4,6.4,7.6,roof='hip')      # 2-story front vestibule
    W(fN(-4.0,11.0,5.4),3,1.2,4.8,1.1); W(fS(-4.0,11.0,-5.4),3,1.2,4.8,1.1)
    W(fE(11.0,-5.4,5.4),3,1.2,4.8,1.1)              # 3-bay front
    W(fN(-10.8,-4.0,6.8),3,1.1,3.4,0.95); W(fS(-10.8,-4.0,-6.8),3,1.1,3.4,0.95)
    W(fW(-10.8,-6.8,6.8),3,1.1,3.4,0.95)
    for h0,h1 in ((1.0,2.9),(4.0,5.9)):
        W(fN(11.0,15.5,3.4),2,h0,h1,0.95); W(fS(11.0,15.5,-3.4),2,h0,h1,0.95)
        W(fE(15.5,-3.4,3.4),2,h0,h1,0.95,skip=(0,1) if h0<2 else ())
    s.win(fE(15.5,-3.4,3.4),0.5,1.5,0.15,3.0,'door')
    s.box(15.5,18.0,-2.0,2.0,0,0.35,mat='trim')     # entry portico
    for v in (-1.8,1.8): s.column(17.8,v,0.35,3.2,r=0.13)
    s.roof_gable(15.5,18.1,-2.15,2.15,3.2,4.45,axis='u',gable='trim')
    s.steps(fE(18.0,-2.0,2.0),0.5,w=2.4,top=0.35,n=2)
    s.walls(9.6,12.4,-1.4,1.4,0,10.4)               # square steeple stage, flush
    s.band(9.6,12.4,-1.4,1.4,9.9,10.4,mat='trim',off=0.14)
    s.win(fE(12.4,-1.4,1.4),0.5,0.9,7.6,9.7,'arch')
    s.cyl(11.0,0,1.3,10.4,12.8,mat='trim',seg=8)    # octagonal belfry
    s.win(fE(12.3,-1.0,1.0),0.5,0.8,10.8,12.5,'arch')
    s.win(fN(10.0,12.0,1.3),0.5,0.8,10.8,12.5,'arch')
    s.win(fS(10.0,12.0,-1.3),0.5,0.8,10.8,12.5,'arch')
    s.cone(11.0,0,1.58,12.8,15.0,seg=8)             # octagonal spire
    s.cyl(11.0,0,0.08,15.0,15.4,mat='accent',seg=8)
    s.chimney(-8.0,0,6.4,8.0,w=0.8,mat='accent')    # rear ridge chimney
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 5.6m/total 9.6m from documented stories/roof form in Section 7; Overture height 10.4 corroborates order of magnitude (towers/spires excluded there).',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__": main()
