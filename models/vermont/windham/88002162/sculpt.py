#!/usr/bin/env python3
"""Adams Gristmill Warehouse (88002162), Rockingham, Windham County, VT.
Evidence: c.1925 Adams Gristmill Warehouse, Bellows Falls Island MRA #6: 1-story shed-roof elongated rectangular warehouse perpendicular Bridge St, concrete piers/banked, clapboard/shiplap + concrete walls, 6-bay east front freight entrances sliding doors, painted advertisement south wall. Individual Text PDF is supplementary record only; MRA Section 7 used.
Match: Chosen 81a8746e score 0.0, dist 0.0m, area 390m2; evidence ['reassigned at published coordinates; NRHP point ~900m west; elongated 36x12m footprint matches warehouse']. Rejected neighbours: 2a19143e (0, 285m), 09f226f5 (0, 288m), 1e8c6990 (0, 275m).
Footprint problem: reassigned at published coordinates; NRHP point ~900m west; elongated 36x12m footprint matches warehouse
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 107 deg
(long axis of footprint), front facade on N side. Explicit dimensions
from evidence; stage-5 fix of the independent judge largest discrepancy
(rounds/stage-5.gltf; awaiting independent re-judge, no score claimed)."""
import math, sys
from pathlib import Path
REF="88002162"; NAME='Adams Gristmill Warehouse'; GERS="81a8746e-51a2-46f9-ad83-c1bd7f65424e"
ANG=107; EAVE=4.2; TOTAL=5.6; FRONT="N"
WALL=[0.9, 0.86, 0.76, 1]; ROOF=[0.25, 0.25, 0.27, 1]; ACCENT=[0.45, 0.34, 0.26, 1]; TEXTURE="clapboard"
ANCHOR=(-72.4416488375, 43.135388225)
FOOTPRINTS=[{'gersId': '81a8746e-51a2-46f9-ad83-c1bd7f65424e', 'version': 1, 'outline': [[-72.4416409, 43.1354447], [-72.4416689, 43.1355109], [-72.441801, 43.135481], [-72.4416677, 43.1351682], [-72.4415455, 43.1352226], [-72.4416267, 43.1354137], [-72.4416133, 43.1354167], [-72.4416267, 43.135448], [-72.4416409, 43.1354447]]}]
U0,U1,V0,V1=(-22.81, 13.44, -3.68, 8.82)  # footprint bounds in frame (m)
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000009000000dd8431d8431c52c051757e4056914540424aa24d441c52c032e0d16b58914540c495b377461c52c05c1d007157914540c5cc9948441c52c0c73a0b314d9145408b8c0e48421c52c00d5762f94e9145409662a29c431c52c01677723c55914540a23e6e64431c52c087ea9c55559145409662a29c431c52c080272d5c56914540dd8431d8431c52c051757e4056914540",-72.4416488375,43.135388225)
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

    s.walls(-20.0,13.2,-2.4,8.6,0,4.2)              # warehouse body
    s.seg((13.2,-2.4),(-20.0,-2.4),4.2,5.6)         # high south wall
    s.roof_shed_v(-20.0,13.2,-2.4,8.6,5.6,4.2)      # shed roof, no floating panels
    s.prism([(-22.7,8.5),(-20.0,8.6),(-20.0,-2.4)],0,4.2,mat='wall',cap='roof')
    s.band(-20.0,13.2,-2.4,8.6,0,0.65,mat='accent',off=0.07)
    W(fN(-19.0,12.0,8.6),6,0.35,3.5,2.7,'door')     # six freight entrances
    s.box(-19.5,12.5,8.6,8.8,3.62,3.88,mat='accent')      # sliding-door rail
    s.box(-19.5,12.5,8.6,9.7,0,0.35,mat='trim')     # loading dock
    for i in range(7):                               # concrete piers
        u = -19.0+i*5.17; s.box(u-0.3,u+0.3,9.35,9.75,0,0.9,mat='trim')
        s.box(u-0.28,u+0.28,8.45,8.85,0,1.1,mat='trim')
    s.box(-19.0,12.0,-3.7,-2.4,0,0.45,mat='accent') # banked south section
    s.box(-19.0,12.0,-3.15,-2.4,0.45,0.9,mat='accent')
    s.box(-14.0,6.0,-2.64,-2.42,1.25,4.65,mat='trim')     # painted advertisement
    for r,h in enumerate((3.85,3.05,2.25)):
        for i in range(11):
            u = -13.4+i*1.72+(0.3 if r==1 else 0)
            s.box(u,u+1.05,-2.76,-2.64,h,h+0.48,mat='accent')
    W(fE(13.2,-2.4,8.6),2,1.2,3.2,1.0)
    s.win(fW(-20.0,-2.4,8.6),0.5,1.4,0.15,3.0,'door')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.2m/total 5.6m from documented stories/roof form in Section 7; Overture height 4.8 corroborates order of magnitude (towers/spires excluded there).',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__": main()
