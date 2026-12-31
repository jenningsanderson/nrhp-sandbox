#!/usr/bin/env python3
"""Grout, Lewis, House (96001328), Brattleboro, Windham County, VT.
Evidence: c.1880 Lewis Grout House: 1.75-story clapboard, steep cross-gable asphalt roof four gable peaks stickwork/valance, symmetrical 5-bay east facade pyramidal window arrangement, 3-bay porch cruciform posts, brick foundation/chimney.
Match: Chosen e9e2477b score 32.3, dist 7.7m, area 330m2; evidence ['dist 7.7m']. Rejected neighbours: 41b3efce (13, 27m), 5f7cd71f (0, 40m).
Footprint problem: assumptive nearest 8m; barn/garage separate
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 31 deg
(long axis of footprint), front facade on S side. Explicit dimensions
from evidence; stage-5 fix of the independent judge largest discrepancy
(rounds/stage-5.gltf; awaiting independent re-judge, no score claimed)."""
import math, sys
from pathlib import Path
REF="96001328"; NAME='Grout, Lewis, House'; GERS="e9e2477b-c8c9-4f1c-8b60-e2021f6da1b0"
ANG=31; EAVE=6.0; TOTAL=11.4; FRONT="S"
WALL=[0.93, 0.92, 0.88, 1]; ROOF=[0.25, 0.25, 0.27, 1]; ACCENT=[0.25, 0.27, 0.25, 1]; TEXTURE="clapboard"
ANCHOR=(-72.60104471363637, 42.853879331818185)
FOOTPRINTS=[{'gersId': 'e9e2477b-c8c9-4f1c-8b60-e2021f6da1b0', 'version': 1, 'outline': [[-72.6009034, 42.8539555], [-72.6009185, 42.8539786], [-72.6009873, 42.8539543], [-72.600994, 42.8539646], [-72.6010338, 42.8539505], [-72.6010244, 42.8539361], [-72.6012186, 42.8538674], [-72.6012105, 42.8538529], [-72.6012438, 42.8538411], [-72.6012279, 42.8538167], [-72.6012321, 42.8538152], [-72.6011725, 42.853724], [-72.6010971, 42.8537507], [-72.6011549, 42.8538392], [-72.601093, 42.8538611], [-72.6010872, 42.8538522], [-72.6009894, 42.8538867], [-72.600956, 42.8538356], [-72.600844, 42.8538752], [-72.600866, 42.853909], [-72.6008488, 42.8539151], [-72.6008805, 42.8539636], [-72.6009034, 42.8539555]]}]
U0,U1,V0,V1=(-17.78, 16.28, -9.99, 6.28)  # footprint bounds in frame (m)
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000001700000089c38833752652c0a25ef0694e6d4540ee43de72752652c0ef3db72b4f6d4540edb36f93762652c0a863df5f4e6d4540e7c589af762652c08a7846b64e6d454099b27856772652c091f3fe3f4e6d454046860b2f772652c0d82f33c74d6d4540cd2f945d7a2652c06e0fe7864b6d4540c1e09a3b7a2652c0218c440d4b6d45400f7b46c77a2652c0863d48aa4a6d454056fc95847a2652c0aba399dd496d45408cb333967a2652c0f26904d1496d45404bb0389c792652c0b8e7f9d3466d45401c8ef85f782652c0f3b7f3b3476d454021d56652792652c07b05589a4a6d4540b136c64e782652c0cee90d524b6d4540d4827236782652c00f4f65074b6d4540888f3e9c762652c0a37ecd284c6d454070952710762652c08c14257c4a6d4540dc7f643a742652c0c76e55c84b6d4540d0d1aa96742652c04a61dee34c6d4540d075864e742652c0c1070a174d6d454077137cd3742652c0bafce2ad4e6d454089c38833752652c0a25ef0694e6d4540",-72.60104471363637,42.853879331818185)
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

    blk(-17.5,-11.0,-9.5,1.0,3.4,5.0,roof='gv')     # west kitchen/shed leg
    blk(-16.5,0.0,1.0,5.8,3.6,5.6)                  # rear ell
    blk(0.0,14.0,-8.6,1.5,6.0,9.2)                  # main block
    blk(4.5,9.5,-8.6,5.5,6.0,10.8,roof='gv')        # cross-gable wing, 4 peaks
    for u in (1.4,4.2,9.8,12.6):                    # pyramidal front: 5 bays
        s.win(fS(0.0,14.0,-8.6),u/14.0,1.0,1.0,2.9,'rect')
    s.win(fS(0.0,14.0,-8.6),0.5,1.35,0.15,2.9,'door')
    for u in (4.2,7.0,9.8):                         # 3 bays, second story
        s.win(fS(0.0,14.0,-8.6),u/14.0,1.0,3.7,5.6,'rect')
        s.pyramid(u,-8.75,0.72,0.22,5.6,6.05,mat='trim')   # triangular hood
    s.win(fS(4.5,9.5,-8.6),0.5,0.95,7.0,8.7,'rect')       # 1 bay, gable peak
    s.pyramid(7.0,-8.75,0.68,0.22,8.7,9.15,mat='trim')
    s.brackets(fS(0.0,14.0,-8.6),5.95,18)           # stickwork valance
    for u in (4.5,9.5):
        s.box(u-0.12,u+0.12,-8.85,-8.55,6.0,9.6,mat='trim')
    s.box(4.5,9.5,-10.5,-8.6,0,0.35,mat='trim')     # 3-bay porch
    s.box(4.35,9.65,-10.65,-8.55,3.3,3.58,mat='roof')
    for u in (4.75,7.0,9.25):                       # cruciform posts
        s.box(u-0.3,u+0.3,-10.42,-10.18,0.35,3.3,mat='trim')
        s.box(u-0.12,u+0.12,-10.6,-10.0,0.35,3.3,mat='trim')
        s.box(u-0.34,u+0.34,-10.64,-9.96,0.35,0.95,mat='trim')
    s.rail(((4.75,-10.3),(6.65,-10.3)),0.4,1.3,n=6)       # stick balustrade
    s.rail(((7.35,-10.3),(9.25,-10.3)),0.4,1.3,n=6)
    s.rail(((4.6,-10.5),(9.4,-10.5)),3.58,4.35,n=13)      # porch-roof balustrade
    s.steps(fS(4.5,9.5,-10.5),0.5,w=1.9,top=0.35,n=2)
    bay = [(14.0,-5.5),(15.2,-4.8),(15.6,-3.5),(15.2,-2.2),(14.0,-1.5)]
    s.prism(bay,0,5.6,mat='wall',cap='roof')        # five-sided bay window
    for i in range(1,4):
        for h0,h1 in ((1.0,2.9),(3.7,5.3)):
            s.win((bay[i],bay[i+1]),0.5,0.8,h0,h1,'rect')
    for h0,h1 in ((1.0,2.9),(3.7,5.6)):
        W(fN(0.0,14.0,1.5),5,h0,h1,1.0); W(fW(0.0,-8.6,1.5),3,h0,h1,0.95)
    W(fS(-16.5,0.0,1.0),5,1.0,2.9,0.9); W(fN(-16.5,0.0,5.8),5,1.0,2.9,0.9)
    W(fW(-17.5,-9.5,1.0),3,1.0,2.8,0.9); W(fE(-11.0,-9.5,1.0),3,1.0,2.8,0.9)
    s.chimney(7.0,-3.5,9.8,11.4,w=0.8,mat='roof')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 5.2m/total 10.8m from documented stories/roof form in Section 7; Overture height 10.9 corroborates order of magnitude (towers/spires excluded there).',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__": main()
