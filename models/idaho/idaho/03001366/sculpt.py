#!/usr/bin/env python3
"""Baker, James V. and Sophia, House (03001366), 204 Broadway St., Cottonwood, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-12). 1912 Craftsman/Shingle/Swiss Chalet house, L-shaped, main 49x28.5ft, stone/concrete foundation, weatherboard+shingle walls, wood-shake front gable with two very large dormer projections below ridgeline, recessed full-length north porch (battered posts on paneled pedestals, curved spandrels, frieze+modillions), offset Craftsman door, cottage window flanked by 12/1 sash, shingled second story half-timbering, enclosed centre balcony shed roof flanked by 9-lite squares, east squared bay cottage+12/1 sash, south paired 15/1 gable, west large projecting gable paired 12/1, corbelled brick chimney, recent SW garage/shop 36x28ft partial hip demoted. Photos SW/porch/door/brackets.
MATCH: score 90 point-in-footprint, 321.7m2 outline includes garage addition; main house inset to documented size, garage demoted low at SW.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -39deg.
No procedural generator; explicit dimensions from evidence. Plain dark sash
openings (seated boxes, no X/star muntins), documented counts only.Stage-5 fix: First-story weatherboard differentiated from shingled half-timbered second story and dormer projections, with frieze/modillion band and knee braces; porch battered posts on paneled pedestals with curved spandrels; plain cottage and 12-over-1 sash without grid blocks; south windows and paired gable sash restored; recent garage attached at its outline position and demoted in height/material, recorded footprintProblem too-big.
"""
import math, sys
from pathlib import Path
REF="03001366"; NAME='Baker, James V. and Sophia, House'; GERS="7f48ad97-2256-46be-a847-333b4bf692b9"
ANG=-39; EAVE=6.4; TOTAL=10.4
MU0=-14.2; MU1=10.2; MV0=-10.3; MV1=9.1; W=MU1-MU0; D=MV1-MV0
WALL=[0.76,0.68,0.55,1]; ROOF=[0.40,0.32,0.25,1]; ACCENT=[0.15,0.19,0.23,1]; TEXTURE="clapboard"
ANCHOR=(-116.3511891125,46.047392275)
FOOTPRINTS=[{'gersId': '7f48ad97-2256-46be-a847-333b4bf692b9', 'version': 4, 'outline': [[-116.3510608, 46.0473563], [-116.3511195, 46.0473896], [-116.3510709, 46.0474309], [-116.3512575, 46.0475367], [-116.3513482, 46.0474597], [-116.3512082, 46.0473803], [-116.3512766, 46.0473222], [-116.3511712, 46.0472625], [-116.3510608, 46.0473563]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, uv_transform, ModelSpec, write_model
_ring=FOOTPRINTS[0]['outline'][:-1]
assert abs(sum(q[0] for q in _ring)/len(_ring)-ANCHOR[0])<1e-9
assert abs(sum(q[1] for q in _ring)/len(_ring)-ANCHOR[1])<1e-9
PTS=[[(lon-ANCHOR[0])*111320*math.cos(math.radians(ANCHOR[1])),(lat-ANCHOR[1])*110540] for lon,lat in _ring]
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Plain seated openings: trim surround + dark sash + one sash bar.
    def op(seg,t,w,h0,h1,kind='rect',mat='accent',bars=1,vbars=0):
        (au,av),(bu,bv)=seg; cu,cv=au+(bu-au)*t,av+(bv-av)*t
        du,dv=bu-au,bv-av; L=(du*du+dv*dv)**.5 or 1; du,dv=du/L,dv/L
        nu,nv=dv,-du  # outward: right side of segment direction
        if kind=='disc': rows=[(.55,h0,h0+(h1-h0)*.28),(.92,h0+(h1-h0)*.28,h0+(h1-h0)*.72),(.55,h0+(h1-h0)*.72,h1)]
        elif kind in ('arch','gothic'):
            drop=w*(.30 if kind=='arch' else .55); rows=[(1.0,h0,h1-drop),(.72,h1-drop,h1-drop*.45),(.40,h1-drop*.45,h1)]
        else: rows=[(1.0,h0,h1)]
        if abs(du)>=abs(dv)*2.5 or abs(dv)>=abs(du)*2.5:
            horiz=abs(du)>=abs(dv)
            for fw,r0,r1 in rows:
                ww=w*fw
                for m,off,dep,pad in (('trim',.03,.16,.09),(mat,.06,.18,0)):
                    if horiz: s.box(cu-ww/2-pad,cu+ww/2+pad,cv+nv*off-dep/2,cv+nv*off+dep/2,r0-(pad if fw==1 else 0),r1+(pad if fw==rows[-1][0] and kind=='rect' else 0),mat=m)
                    else: s.box(cu+nu*off-dep/2,cu+nu*off+dep/2,cv-ww/2-pad,cv+ww/2+pad,r0-(pad if fw==1 else 0),r1+(pad if fw==rows[-1][0] and kind=='rect' else 0),mat=m)
            for i in range(1,bars+1):
                hm=h0+(h1-h0)*i/(bars+1)
                if horiz: s.box(cu-w/2,cu+w/2,cv+nv*.08-.10,cv+nv*.08+.10,hm-.035,hm+.035,mat='trim')
                else: s.box(cu+nu*.08-.10,cu+nu*.08+.10,cv-w/2,cv+w/2,hm-.035,hm+.035,mat='trim')
            for i in range(1,vbars+1):
                f=i/(vbars+1)-0.5
                if horiz: s.box(cu+w*f-.035,cu+w*f+.035,cv+nv*.08-.10,cv+nv*.08+.10,h0,h1,mat='trim')
                else: s.box(cu+nu*.08-.10,cu+nu*.08+.10,cv+w*f-.035,cv+w*f+.035,h0,h1,mat='trim')
        else:
            for m,off,pad in (('trim',.04,.10),(mat,.085,0)):
                pts=[]
                for f,hh in ((-0.5,h0-pad),(0.5,h0-pad),(0.5,h1+pad),(-0.5,h1+pad)):
                    x,y=s.T(cu+du*f*(w+2*pad)+nu*off,cv+dv*f*(w+2*pad)+nv*off); pts.append([x,hh,-y])
                s.B.g.quad(m,*pts)
    def segS(u0,u1,v): return ((u0,v),(u1,v))
    def segN(u0,u1,v): return ((u1,v),(u0,v))
    def segE(u,v0,v1): return ((u,v0),(u,v1))
    def segW(u,v0,v1): return ((u,v1),(u,v0))
    def at(seg,pos):  # t for absolute u (horiz seg) or v (vert seg)
        (au,av),(bu,bv)=seg
        return (pos-au)/(bu-au) if abs(bu-au)>=abs(bv-av) else (pos-av)/(bv-av)
    def win(seg,pos,w,h0,h1,kind='rect',mat='accent',bars=1,vbars=0): op(seg,at(seg,pos),w,h0,h1,kind,mat,bars,vbars)
    def wins(seg,poss,w,h0,h1,kind='rect',mat='accent',bars=1,vbars=0):
        for p in poss: win(seg,p,w,h0,h1,kind,mat,bars,vbars)


    s.walls(-13,2,-0.5,8.2,0.7,3.95)
    s.walls(-13,2,-0.5,8.2,3.95,6.4,mat='roof')
    for u in range(-12,2,2):
        s.box(u-0.09,u+0.09,8.18,8.32,3.95,6.4,mat='trim')
        s.box(u-0.09,u+0.09,-0.64,-0.5,3.95,6.4,mat='trim')
    s.band(-13,2,-0.5,8.2,0,0.75,mat='roof',off=0.08)
    s.roof_gable(-13,2,-0.5,8.2,6.4,10.0,axis='v',over=0.5)
    s.walls(-13,2,8.2,9.7,0.7,1.18,sides='NEW')
    s.roof_shed_v(-13,2,7.6,9.9,4.25,3.62,over=0.28)
    for u in (-12.2,-9.2,-6.2,-3.2,-0.2,1.4):
        s.box(u-0.42,u+0.42,9.05,9.75,1.18,2.05,mat='wall')
        s.box(u-0.30,u+0.30,9.12,9.68,2.05,2.22,mat='trim')
        s.box(u-0.20,u+0.20,9.22,9.58,2.22,3.62,mat='trim')
        s.box(u-0.34,u+0.34,9.18,9.62,3.28,3.62,mat='trim')
    for u in (-10.7,-7.7,-4.7,-1.7):
        s.box(u-1.15,u+1.15,9.48,9.66,3.02,3.38,mat='trim')
    F=segN(-13,2,8.2)
    win(F,-10.8,1.18,1.18,3.62,vbars=1,bars=0)
    win(F,-6.2,1.85,1.5,3.62,bars=1)
    wins(F,[-8.35,-4.05],0.95,1.5,3.62,bars=2,vbars=2)
    s.box(-6.95,-4.05,8.2,9.35,4.5,6.35,mat='roof')
    s.roof_shed_v(-6.95,-4.05,8.0,9.55,6.95,6.38,over=0.2)
    win(segN(-6.95,-4.05,9.35),-5.5,1.65,4.85,6.1,bars=1)
    wins(F,[-8.7,-2.3],0.82,4.95,6.1,bars=1)
    E=segE(2,-0.5,8.2)
    win(E,4.6,1.8,1.5,3.62,bars=1); wins(E,[2.6,6.6],0.9,1.5,3.62,bars=2,vbars=2)
    wins(E,[3.4,5.8],0.9,4.8,6.2,bars=1)
    Sb=segS(-13,2,-0.5)
    wins(Sb,[-10.5,-8,-3.5,-1],0.95,1.5,3.62,bars=1)
    wins(Sb,[-6.7,-5.3],0.92,4.8,6.25,bars=2,vbars=2)
    W=segW(-13,-0.5,8.2)
    win(W,1.2,1.1,1.18,3.62,vbars=1,bars=0)
    wins(W,[4.2,6.2],0.95,1.5,3.62,bars=1)
    wins(W,[3.2,5.4],0.92,4.8,6.25,bars=2,vbars=2)
    for x,sgn in ((2,1),(-13,-1)):
        s.walls(min(x,x+sgn*1.85),max(x,x+sgn*1.85),1.6,6.4,4.85,7.6,mat='roof',sides='NESW')
        s.roof_gable(min(x,x+sgn*1.85),max(x,x+sgn*1.85),1.6,6.4,7.6,9.3,axis='u',over=0.3)
        seg=segE(x+sgn*1.85,1.6,6.4) if sgn>0 else segW(x+sgn*1.85,1.6,6.4)
        wins(seg,[2.9,4.0,5.1],0.85,5.35,7.2,bars=1)
        for v in (2.2,4.0,5.8):
            s.box(min(x+sgn*1.8,x+sgn*1.95),max(x+sgn*1.8,x+sgn*1.95),v-0.09,v+0.09,4.85,7.6,mat='trim')
    s.band(-13,2,-0.5,8.2,3.68,4.02,mat='trim',off=0.11)
    for u in [x*1.25-12.4 for x in range(12)]:
        s.box(u-0.13,u+0.13,8.2,8.42,6.02,6.34,mat='trim')
        s.box(u-0.13,u+0.13,-0.72,-0.5,6.02,6.34,mat='trim')
    for u in (-11.5,-5.5,0.5):
        s.box(u-0.12,u+0.12,8.15,8.75,5.55,6.15,mat='trim')
    s.box(-11.65,-10.75,1.75,2.65,7.4,10.2,mat='roof')
    s.box(-11.82,-10.58,1.58,2.82,10.2,10.4,mat='trim')
    s.walls(2,10,-9.5,-0.5,0.4,3.35,mat='roof')
    s.roof_hip(2,10,-9.5,-0.5,3.35,5.0,2.4,over=0.35)
    win(segS(2,10,-9.5),4.2,2.6,0.4,2.85,mat='accent',bars=2)
    win(segS(2,10,-9.5),8.2,2.6,0.4,2.85,mat='accent',bars=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.4m/total 10.4m from nomination stories/dimensions and photo proportion.',photo_credit="NRHP nomination Photos PDF")
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate")
    import json as _j; _p=HERE/"candidate.gltf"; _d=_j.loads(_p.read_text())
    for _m in _d["materials"]:
        if _m["name"]=="wall": _m["pbrMetallicRoughness"]["baseColorFactor"]=WALL
    _p.write_text(_j.dumps(_d,separators=(",",":")))
    print(REF,res)
if __name__=="__main__":
    main()
