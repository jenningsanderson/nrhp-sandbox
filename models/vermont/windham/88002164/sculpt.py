#!/usr/bin/env python3
"""Bellows Falls Co-operative Creamery Complex (88002164), Rockingham, Windham County, VT.
Evidence: Bellows Falls Co-operative Creamery Complex MRA #8: connected blocks c.1918-1964, 3-story central concrete/block + multi-light metal windows, 1932 stucco-tile southeast block curved 8-bay east side, brick-veneered south facade stepped parapet, shed wings/loading docks, heating plant adjacent. MRA Section 7 used.
Match: Chosen 9ca4c70c score 0.0, dist 0.0m, area 2195m2; evidence ['reassigned merged complex footprint at published coordinates; NRHP point ~450m south; component blocks/heating plant merged in outline']. Rejected neighbours: ef082fef (0, 234m), 111e88c0 (0, 270m), b0daaffa (0, 300m).
Footprint problem: reassigned merged complex footprint at published coordinates; NRHP point ~450m south; component blocks/heating plant merged in outline
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 166 deg
(long axis of footprint), front facade on N side. Explicit dimensions
from evidence; stage-5 fix of the independent judge largest discrepancy
(rounds/stage-5.gltf; awaiting independent re-judge, no score claimed)."""
import math, sys
from pathlib import Path
REF="88002164"; NAME='Bellows Falls Co-operative Creamery Complex'; GERS="9ca4c70c-2499-48a6-983c-970dfbda8790"
ANG=166; EAVE=9.0; TOTAL=12.5; FRONT="N"
WALL=[0.76, 0.72, 0.66, 1]; ROOF=[0.25, 0.25, 0.27, 1]; ACCENT=[0.62, 0.32, 0.24, 1]; TEXTURE="ashlar"
ANCHOR=(-72.44210630625, 43.136036925)
FOOTPRINTS=[{'gersId': '9ca4c70c-2499-48a6-983c-970dfbda8790', 'version': 2, 'outline': [[-72.4419014, 43.1361158], [-72.4419371, 43.1361623], [-72.4419659, 43.1361977], [-72.4419889, 43.136222], [-72.442025, 43.1362564], [-72.4421424, 43.1363513], [-72.4421659, 43.1363544], [-72.4421666, 43.1363578], [-72.4423944, 43.1363925], [-72.4423181, 43.136182], [-72.4424745, 43.1361517], [-72.4424711, 43.1361417], [-72.4424807, 43.1361398], [-72.4424186, 43.1359675], [-72.4424609, 43.1359594], [-72.4423158, 43.1357831], [-72.4421468, 43.1358157], [-72.4421476, 43.1358181], [-72.4421449, 43.1358186], [-72.4422119, 43.1360055], [-72.4422453, 43.1359991], [-72.4422825, 43.1361024], [-72.4421027, 43.1361372], [-72.4420084, 43.1359149], [-72.441925, 43.1359346], [-72.4418802, 43.135822], [-72.4418891, 43.1358203], [-72.4418381, 43.135692], [-72.441709, 43.1357194], [-72.4417119, 43.1358555], [-72.4417096, 43.135856], [-72.4418215, 43.1361349], [-72.4419014, 43.1361158]]}]
U0,U1,V0,V1=(-39.81, 32.26, -33.23, 31.72)  # footprint bounds in frame (m)
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000021000000a043cf1c481c52c004bc163e6c914540e7d88bb2481c52c05db928c46d9145409f9c572b491c52c02ca51ded6e9145407baccf8b491c52c0737ff5b86f914540ecc039234a1c52c073ef86d970914540320ba30f4c1c52c030229bf57391454003fa33724c1c52c036559c0f749145408b9823754c1c52c0fac6212c74914540bffb9930501c52c0b875374f75914540727b93f04e1c52c0e5266a696e91454018b49080511c52c0bc653d6b6d91454036fb4d72511c52c0998f5a176d9145401ee7919a511c52c08d576a076d91454018891a96501c52c0d1e80e62679145408fd08547511c52c0b94a1c1e6791454043e0ede64e1c52c0bcec325761914540fd8117224c1c52c045e4aa6862914540508072254c1c52c039dacc7c62914540f7651f1a4c1c52c02198fe8062914540bb1924334d1c52c0bf49d3a068914540d2133bbf4d1c52c08964236b68914540f645425b4e1c52c01c74aecd6b9145404b7e1f694b1c52c06fe29af16c914540aba399dd491c52c00245d1a8659145403a92cb7f481c52c08ab2124e66914540ffefe3c3471c52c0e509849d629145405e3d38e9471c52c00351418f629145401d684f13471c52c0172aff5a5e9145405456d3f5441c52c06437d8405f9145404230fd01451c52c0a9bd88b663914540129557f8441c52c0917bbaba63914540dc4aafcd461c52c010ac4fde6c914540a043cf1c481c52c004bc163e6c914540",-72.44210630625,43.136036925)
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

    blk(-35.0,-18.0,14.0,29.0,6.0,6.6,roof='flat',mat='trim')   # heating plant
    W(fS(-35.0,-18.0,14.0),5,1.4,4.6,1.2,mat='roof')
    W(fE(-18.0,14.0,29.0),4,1.4,4.6,1.2,mat='roof')
    s.box(-30.0,-28.0,20.0,22.0,6.6,12.5,mat='accent')          # plant stack
    s.box(-30.25,-27.75,19.75,22.25,12.15,12.5,mat='trim')
    blk(-15.0,13.0,-11.0,7.0,9.0,9.6,roof='flat')   # 3-story central block
    for h0,h1 in ((1.2,3.4),(4.4,6.6),(7.2,8.7)):
        W(fN(-15.0,13.0,7.0),10,h0,h1,1.35,mat='roof')
        W(fS(-15.0,13.0,-11.0),10,h0,h1,1.35,mat='roof')
        W(fW(-15.0,-11.0,7.0),6,h0,h1,1.2,mat='roof')
    blk(-14.0,12.0,7.0,11.0,4.0,5.2,roof='shedv')   # shed wing
    W(fN(-14.0,12.0,11.0),4,0.35,3.4,2.3,'door')
    s.box(-14.0,12.0,11.0,12.1,0,0.4,mat='trim')    # loading dock
    blk(13.0,17.0,-6.0,4.0,6.0,6.5,roof='flat')     # connector
    arc = [(16,-30),(26,-30),(30,-20),(32,-9),(30,2),(26,12),(16,12)]
    s.prism(arc,0,7.8,mat='trim',cap='roof')         # curved SE stucco-tile block
    for i in range(len(arc)):
        p,q = arc[i],arc[(i+1)%len(arc)]
        s.seg(p,q,7.8,8.25,mat='trim',off=0.05)
    for i in range(2,6):                             # 8 bays on curved east side
        seg = (arc[i],arc[i+1])
        for h0,h1 in ((1.3,3.5),(4.6,6.8)):
            W(seg,2,h0,h1,1.3,mat='roof')
    s.box(16.0,26.0,-30.28,-29.9,0,7.8,mat='accent')      # brick south facade
    for i,hh in enumerate((8.2,8.75,9.3,8.75,8.2)):        # stepped parapet
        s.box(16.0+i*2.0,18.0+i*2.0,-30.3,-29.85,7.8,hh,mat='accent')
    for h0,h1 in ((1.3,3.5),(4.6,6.8)):
        W(fS(16.0,26.0,-30.28),4,h0,h1,1.25,mat='roof')
    W(fW(16.0,-30.0,12.0),6,1.3,3.5,1.2,mat='roof')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 9.0m/total 10.2m from documented stories/roof form in Section 7; Overture height 5.01947546005249 corroborates order of magnitude (towers/spires excluded there).',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__": main()
