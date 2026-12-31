#!/usr/bin/env python3
"""Peck, D. H., House (93000993), 207 E. 8th Ave., Twin Falls, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-12). 2.5-story weatherboard Dutch Colonial Revival, front-facing gambrel extending first-to-attic stories in one plane, cornice returns at breaks, paired shuttered attic windows, broad 1/1 second-story sash, large arched first-story entry with cut-aways forming integrated porch, north two gable dormers (larger paired sash, smaller single) over three-sided bay, south similar minus smaller dormer, rear enclosed porch/balcony with canopy, wood-shingle roof. Photos west/east/north.
MATCH: score 35.6 (>=34), dist 4.4m, 168.5m2; frame 9.4 wide x 17.8 deep, house inset in depth.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -42.1deg.
No procedural generator; explicit dimensions from evidence. Plain dark sash
openings (seated boxes, no X/star muntins), documented counts only.Stage-5 fix: True front gambrel rebuilt in one plane with lower/upper pitches, breaks, cornice returns/soffits, shuttered paired attic sash and plain broad 1/1 sash; arched integrated porch carved as a recessed arch with door, side light and cut-away side openings, no grid muntins; N/S gable dormers project from the gambrel slopes (larger paired, smaller single north); three-sided bays carry sash on three faces; rear enclosed porch/balcony closed with windows, rail and supported canopy. Depth outline remains footprintProblem too-big; house inset.
"""
import math, sys
from pathlib import Path
REF="93000993"; NAME='Peck, D. H., House'; GERS="014a9b0b-03f1-4ece-aa45-7bd0c1763aba"
ANG=-42.1; EAVE=4.2; TOTAL=9.0
MU0=-4.7; MU1=4.7; MV0=-8.9; MV1=8.9; W=MU1-MU0; D=MV1-MV0
WALL=[0.85,0.82,0.76,1]; ROOF=[0.38,0.32,0.27,1]; ACCENT=[0.15,0.19,0.23,1]; TEXTURE="clapboard"
ANCHOR=(-114.46190605,42.5597652)
FOOTPRINTS=[{'gersId': '014a9b0b-03f1-4ece-aa45-7bd0c1763aba', 'version': 4, 'outline': [[-114.4618764, 42.5598534], [-114.4620219, 42.5597341], [-114.4619357, 42.559677], [-114.4617902, 42.5597963], [-114.4618764, 42.5598534]]}]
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


    s.walls(-4.4,4.4,-7.6,7.0,0.45,4.2)
    s.band(-4.4,4.4,-7.6,7.0,0,0.5,mat='roof',off=0.08)
    def quad(mat,pts):
        s.B.g.quad(mat,*[[s.T(u,v)[0],h,-s.T(u,v)[1]] for u,v,h in pts])
    def tri(mat,pts):
        s.B.g.triangle(mat,*[[s.T(u,v)[0],h,-s.T(u,v)[1]] for u,v,h in pts])
    for sgn in (-1,1):
        quad('roof',[(sgn*4.65,-7.95,4.15),(sgn*4.65,7.35,4.15),(sgn*2.45,7.35,6.85),(sgn*2.45,-7.95,6.85)])
        quad('roof',[(sgn*2.45,-7.95,6.85),(sgn*2.45,7.35,6.85),(0,7.35,8.85),(0,-7.95,8.85)])
    for v in (-7.6,7.0):
        tri('wall',[(-4.4,v,4.2),(4.4,v,4.2),(2.45,v,6.85)])
        tri('wall',[(-4.4,v,4.2),(2.45,v,6.85),(-2.45,v,6.85)])
        tri('wall',[(-2.45,v,6.85),(2.45,v,6.85),(0,v,8.85)])
    for sgn in (-1,1):
        s.box(min(sgn*4.75,sgn*2.3),max(sgn*4.75,sgn*2.3),-8.0,-7.55,4.02,4.28,mat='trim')
        s.box(min(sgn*2.75,sgn*2.15),max(sgn*2.75,sgn*2.15),-8.0,-7.55,6.72,6.98,mat='trim')
    F=segS(-4.4,4.4,-7.6)
    win(F,0,3.3,0.45,4.05,kind='arch',mat='accent',bars=0)
    win(F,-0.78,1.08,0.5,3.05,vbars=1,bars=0)
    win(F,0.95,0.95,1.15,3.05,bars=1)
    for sgn in (-1,1):
        s.column(sgn*1.72,-7.85,0.45,3.1,0.13)
        seg=segE(4.4,-7.6,7.0) if sgn>0 else segW(-4.4,-7.6,7.0)
        win(seg,-6.55,1.15,0.9,3.35,kind='arch',bars=0)
    s.box(-1.7,1.7,-8.65,-7.6,0,0.45,mat='trim')
    wins(F,[-0.68,0.68],1.18,4.75,6.5,bars=1)
    for u in (-0.78,0.78):
        win(F,u,0.78,7.15,8.25,bars=1)
        s.box(u-0.78,u-0.45,-7.74,-7.62,7.15,8.25,mat='roof')
        s.box(u+0.45,u+0.78,-7.74,-7.62,7.15,8.25,mat='roof')
    for seg in (segE(4.4,-7.6,7.0),segW(-4.4,-7.6,7.0)):
        wins(seg,[3.9],0.95,1.25,3.2,bars=1)
    for sgn in (-1,1):
        pts=[(sgn*4.4,-3.6),(sgn*5.45,-2.75),(sgn*5.45,-0.75),(sgn*4.4,0.1)]
        s.prism(pts,0.45,3.55,mat='wall',cap='roof')
        seg=segE(5.45,-2.75,-0.75) if sgn>0 else segW(-5.45,-2.75,-0.75)
        win(seg,-1.75,1.05,1.25,3.2,bars=1)
        op((pts[0],pts[1]) if sgn>0 else (pts[1],pts[0]),0.5,0.8,1.25,3.2,bars=1)
        op((pts[2],pts[3]) if sgn>0 else (pts[3],pts[2]),0.5,0.8,1.25,3.2,bars=1)
    for x,v,w,paired in ((4.0,-1.75,2.3,True),(-4.0,-1.75,2.3,True),(4.0,3.9,1.35,False)):
        sgn=1 if x>0 else -1
        s.walls(min(x-0.7,x+sgn*1.25),max(x-0.7,x+sgn*1.25),v-w/2,v+w/2,4.85,7.25,sides='NESW')
        s.roof_gable(min(x-0.7,x+sgn*1.25),max(x-0.7,x+sgn*1.25),v-w/2,v+w/2,7.25,8.25,axis='u',over=0.22)
        seg=segE(x+sgn*1.25,v-w/2,v+w/2) if sgn>0 else segW(x+sgn*1.25,v-w/2,v+w/2)
        if paired: wins(seg,[v-0.58,v+0.58],0.82,5.35,7.0,bars=1)
        else: win(seg,v,0.82,5.35,7.0,bars=1)
    R=segN(-4.4,4.4,7.0)
    wins(R,[-2.6,2.6],0.95,4.75,6.45,bars=1)
    s.walls(-3.6,3.6,7.0,8.5,0.45,3.35,sides='NEW')
    wins(segN(-3.6,3.6,8.5),[-2.2,0,2.2],1.05,1.15,3.0,bars=1)
    s.box(-3.8,3.8,6.9,8.7,3.35,3.58,mat='roof')
    for u in (-3.45,3.45): s.column(u,8.45,3.58,5.15,0.11)
    s.roof_shed_v(-3.8,3.8,6.9,8.7,5.55,5.15,over=0.15)
    s.rail(((-3.55,8.55),(3.55,8.55)),3.58,4.5,n=13)
    win(R,0,1.1,3.6,5.35,vbars=1,bars=0)
    s.box(-0.34,0.34,4.45,5.13,8.0,8.88,mat='roof')
    s.box(-0.46,0.46,4.33,5.25,8.88,9.0,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.2m/total 9.0m from nomination stories/dimensions and photo proportion.',photo_credit="NRHP nomination Photos PDF")
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate")
    import json as _j; _p=HERE/"candidate.gltf"; _d=_j.loads(_p.read_text())
    for _m in _d["materials"]:
        if _m["name"]=="wall": _m["pbrMetallicRoughness"]["baseColorFactor"]=WALL
    _p.write_text(_j.dumps(_d,separators=(",",":")))
    print(REF,res)
if __name__=="__main__":
    main()
