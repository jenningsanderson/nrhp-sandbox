#!/usr/bin/env python3
"""Schick, Henry, Barn (83000290), SE of Buhl, Buhl, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-11).
Henry Schick Barn: T-shaped two-story balloon-frame, flared gambrel roof, nine-foot concrete walls, 68.5ft long x 36ft wide x 38ft tall, weathered wood siding with gray-green paint. South gable milk-room extension, cowsheds both sides, concrete silo with onion dome rising from milkroom west, square hay hood over bottom-hinged hay door, two sash each side of hay door, three 12-light fixed windows + door first floor south, eight fixed windows east facade, five west, two onion-domed cupolas on tin roof. Photo from southeast with silo left.
MATCH: Chosen e0e044f3 v4 score90 point-in-footprint area386.1m2 35.7x21.7m includes cowsheds/silo yard; documented barn 20.9x11.0m modelled inset with extensions, footprint_problem too-big.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u = front width at
90.4deg, v = depth, front at -v. Model 11.0x20.9m.
Individual specification; no procedural generator."""
import math, sys
from pathlib import Path
REF="83000290"; NAME='Schick, Henry, Barn'; GERS="e0e044f3-302c-4021-95b8-6e49ce085456"
ANG=90.4; EAVE=4.6; TOTAL=13.35; W=11.0; D=20.9
CU=0.0; CV=0.0
WALL=[0.58, 0.6, 0.52, 1]; ROOF=[0.62, 0.62, 0.6, 1]; ACCENT=[0.1, 0.14, 0.18, 1]; TEXTURE="clapboard"
ANCHOR=(-114.712431625,42.579317)
FOOTPRINTS=[
 {'gersId': 'e0e044f3-302c-4021-95b8-6e49ce085456', 'version': 4, 'outline': [[-114.712611, 42.579284], [-114.71261, 42.579246], [-114.712176, 42.579248], [-114.712176, 42.579295], [-114.712393, 42.579294], [-114.712394, 42.579443], [-114.712547, 42.579442], [-114.712546, 42.579284], [-114.712611, 42.579284]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000900000045f12a6b9bad5cc04c8c65fa254a45405d33f9669bad5cc05e2ba1bb244a4540c03fa54a94ad5cc0ff2268cc244a4540c03fa54a94ad5cc040deab56264a45408f39cfd897ad5cc06f62484e264a454077f700dd97ad5cc0b4722f302b4a45403a77bb5e9aad5cc0e4f6cb272b4a454052b9895a9aad5cc04c8c65fa254a454045f12a6b9bad5cc04c8c65fa254a4540",-114.712431625,42.579317)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
def build():
    s=UVSculptor(PTS,T,_th)
    def Q(mat,pts):
        # Panelize each planar quad/triangle into <=1.25m coplanar panels:
        # single building-size quads depth-sort as colliding slabs and
        # triangular/floating openings in painter-sorted renders (the
        # stage-5 failure). Geometry unchanged; panels are not features.
        p=[P(s.T(u,v),h) for u,v,h in pts]
        def mix3(a,b,c,fa,fb,fc):
            return [a[k]*fa+b[k]*fb+c[k]*fc for k in range(3)]
        if len(p)==3:
            n=max(1,int(max(math.dist(p[0],p[1]),math.dist(p[1],p[2]),
                            math.dist(p[2],p[0]))/1.25+0.999))
            def gp(i,j): return mix3(p[0],p[1],p[2],1-(i+j)/n,i/n,j/n)
            for i in range(n):
                for j in range(n-i):
                    s.B.g.triangle(mat,gp(i,j),gp(i+1,j),gp(i,j+1))
                    if i+j<n-1:
                        s.B.g.triangle(mat,gp(i+1,j),gp(i+1,j+1),gp(i,j+1))
        else:
            nu=max(1,int(max(math.dist(p[0],p[1]),math.dist(p[3],p[2]))/1.25+0.999))
            nv=max(1,int(max(math.dist(p[1],p[2]),math.dist(p[0],p[3]))/1.25+0.999))
            def gq(i,j):
                a,b=i/nu,j/nv
                return [p[0][k]*(1-a)*(1-b)+p[1][k]*a*(1-b)+p[2][k]*a*b
                        +p[3][k]*(1-a)*b for k in range(3)]
            for i in range(nu):
                for j in range(nv):
                    s.B.g.quad(mat,gq(i,j),gq(i+1,j),gq(i+1,j+1),gq(i,j+1),u=1,v=1)
    def BOX(u0,u1,v0,v1,h0,h1,mat='trim'):
        WALLS(u0,u1,v0,v1,h0,h1,mat=mat)
        Q(mat,[(u0,v0,h1),(u1,v0,h1),(u1,v1,h1),(u0,v1,h1)])
    def _ctr(face,c,off):
        fixed,ax,sgn=face
        return (c,fixed+sgn*off,1,0) if ax=='u' else (fixed+sgn*off,c,0,1)
    def WIN(face,c,w,h0,h1,mat='accent',off=0.07,frame=None):
        off=off+0.10  # proud of wall panels in painter-sorted renders
        if frame: WIN(face,c,w+0.18,h0-0.07,h1+0.07,frame,off-0.27)
        cu,cv,du,dv=_ctr(face,c,off); a=(cu-du*w/2,cv-dv*w/2); b=(cu+du*w/2,cv+dv*w/2)
        Q(mat,[(a[0],a[1],h0),(b[0],b[1],h0),(b[0],b[1],h1),(a[0],a[1],h1)])
    def DOOR(face,c,w,h0,h1,mat='accent',frame=None,transom=False,off=0.07):
        WIN(face,c,w,h0,h1,mat,off=off,frame=frame)
        if w>1.3: WIN(face,c,0.07,h0,h1,'roof',off=off+0.025)
        if transom: WIN(face,c,w,h1+0.08,h1+0.48,'accent',off=off,frame=frame)
    def WALLS(u0,u1,v0,v1,h0,h1,mat='wall',sides='FBEW'):
        if 'F' in sides: Q(mat,[(u0,v0,h0),(u1,v0,h0),(u1,v0,h1),(u0,v0,h1)])
        if 'B' in sides: Q(mat,[(u1,v1,h0),(u0,v1,h0),(u0,v1,h1),(u1,v1,h1)])
        if 'E' in sides: Q(mat,[(u1,v0,h0),(u1,v1,h0),(u1,v1,h1),(u1,v0,h1)])
        if 'W' in sides: Q(mat,[(u0,v1,h0),(u0,v0,h0),(u0,v0,h1),(u0,v1,h1)])
    def BAND(u0,u1,v0,v1,h0,h1,mat='wall',off=0.06):
        off=off+0.16  # outset band (foundation/cornice) proud of wall
        WIN((v0,'u',-1),(u0+u1)/2,u1-u0,h0,h1,mat,off)
        WIN((v1,'u',1),(u0+u1)/2,u1-u0,h0,h1,mat,off)
        WIN((u1,'v',1),(v0+v1)/2,v1-v0,h0,h1,mat,off)
        WIN((u0,'v',-1),(v0+v1)/2,v1-v0,h0,h1,mat,off)
    def GABLE(u0,u1,v0,v1,eave,ridge,axis='v',over=0.3,gmat='wall',mat='roof'):
        if axis=='v':
            um=(u0+u1)/2
            Q(mat,[(u1+over,v0-over,eave),(u1+over,v1+over,eave),(um,v1+over,ridge),(um,v0-over,ridge)])
            Q(mat,[(u0-over,v1+over,eave),(u0-over,v0-over,eave),(um,v0-over,ridge),(um,v1+over,ridge)])
            Q(gmat,[(u0,v0,eave),(u1,v0,eave),(um,v0,ridge)])
            Q(gmat,[(u1,v1,eave),(u0,v1,eave),(um,v1,ridge)])
        else:
            vm=(v0+v1)/2
            Q(mat,[(u0-over,v0-over,eave),(u1+over,v0-over,eave),(u1+over,vm,ridge),(u0-over,vm,ridge)])
            Q(mat,[(u1+over,v1+over,eave),(u0-over,v1+over,eave),(u0-over,vm,ridge),(u1+over,vm,ridge)])
            Q(gmat,[(u0,v1,eave),(u0,v0,eave),(u0,vm,ridge)])
            Q(gmat,[(u1,v0,eave),(u1,v1,eave),(u1,vm,ridge)])
    def SHEDU(u0,u1,v0,v1,h0,h1,over=0.25,mat='roof',gmat='wall'):
        Q(mat,[(u0-over,v1+over,h0),(u0-over,v0-over,h0),(u1+over,v0-over,h1),(u1+over,v1+over,h1)])
        Q(gmat,[(u0,v0,h0),(u1,v0,h1),(u1,v0,h0)]); Q(gmat,[(u1,v1,h0),(u0,v1,h0),(u0,v1,h1)])
    def GAMB(u0,u1,v0,v1,eave,mid,ridge,inset,over=0.35,mat='roof',gmat='wall'):
        um=(u0+u1)/2
        for sgn in (-1,1):
            xe=um+sgn*((u1-u0)/2+over); xi=um+sgn*((u1-u0)/2-inset)
            Q(mat,[(xe,v0-over,eave),(xe,v1+over,eave),(xi,v1+over,mid),(xi,v0-over,mid)])
            Q(mat,[(xi,v0-over,mid),(xi,v1+over,mid),(um,v1+over,ridge),(um,v0-over,ridge)])
        prof=[(u0,eave),(u0+inset,mid),(um,ridge),(u1-inset,mid),(u1,eave)]
        for vv in (v0,v1):
            for (xa,ha),(xb,hb) in zip(prof,prof[1:]):
                Q(gmat,[(xa,vv,eave),(xb,vv,eave),(xb,vv,hb),(xa,vv,ha)])
    def LATHE(cu,cv,prof,mat='roof',seg=14):
        for (r0,h0),(r1,h1) in zip(prof,prof[1:]):
            for i in range(seg):
                a0=2*math.pi*i/seg; a1=2*math.pi*(i+1)/seg
                Q(mat,[(cu+r0*math.cos(a0),cv+r0*math.sin(a0),h0),(cu+r0*math.cos(a1),cv+r0*math.sin(a1),h0),
                       (cu+r1*math.cos(a1),cv+r1*math.sin(a1),h1),(cu+r1*math.cos(a0),cv+r1*math.sin(a0),h1)])
    def PROF(face,c,pts,mat='wall',off=0.05):
        off=off+0.22  # applied false-gable profile, outset from wall
        base=pts[0][1]; cu,cv,du,dv=_ctr(face,c,off)
        for (xa,ha),(xb,hb) in zip(pts,pts[1:]):
            Q(mat,[(cu+du*xa,cv+dv*xa,base),(cu+du*xb,cv+dv*xb,base),
                   (cu+du*xb,cv+dv*xb,hb),(cu+du*xa,cv+dv*xa,ha)])
    def HOOD(face,c,w,h,depth=1.1,mat='roof',pointed=False):
        fixed,ax,sgn=face
        if ax=='u':
            BOX(c-w/2,c+w/2,min(fixed,fixed+sgn*depth),max(fixed,fixed+sgn*depth),h,h+0.22,mat=mat)
            if pointed: PROF((fixed+sgn*depth,'u',sgn),c,[(-w/2,h+0.22),(0,h+0.95),(w/2,h+0.22)],mat,off=0.02)
        else:
            BOX(min(fixed,fixed+sgn*depth),max(fixed,fixed+sgn*depth),c-w/2,c+w/2,h,h+0.22,mat=mat)
            if pointed: PROF((fixed+sgn*depth,'v',sgn),c,[(-w/2,h+0.22),(0,h+0.95),(w/2,h+0.22)],mat,off=0.02)
    F=(-D2,'u',-1); B=(D2,'u',1); E=(W2+2.3,'v',1); Wf=(-W2-2.3,'v',-1)
    WALLS(-W2,W2,-D2,D2,0,EAVE); GAMB(-W2,W2,-D2,D2,EAVE,7.8,11.5,1.4,over=0.4)
    BAND(-W2,W2,-D2,D2,0,2.75,mat='roof',off=0.08)
    WALLS(-3.0,3.0,-D2-3.2,-D2,0,3.2); GABLE(-3.0,3.0,-D2-3.2,-D2,3.2,4.6,axis='v',over=0.3)
    WALLS(W2,W2+2.3,-D2+1.0,D2-2.0,0,2.6); SHEDU(W2,W2+2.3,-D2+1.0,D2-2.0,3.15,2.6,over=0.2)
    WALLS(-W2-2.3,-W2,-D2+1.0,D2-2.0,0,2.6); SHEDU(-W2-2.3,-W2,-D2+1.0,D2-2.0,2.6,3.15,over=0.2)
    s.cyl(-W2-2.2,-D2+0.6,1.8,0,11.4,mat='roof',seg=16)
    LATHE(-W2-2.2,-D2+0.6,[(1.95,11.4),(1.9,11.9),(1.45,12.45),(0.8,12.85),(0.25,13.15),(0.05,TOTAL)],mat='roof',seg=16)
    DOOR(F,0,2.0,6.0,8.4,frame='trim'); HOOD(F,0,2.6,8.45,depth=1.15)
    for u in (-2.9,2.9): WIN(F,u,0.85,6.2,7.8,frame='trim')
    for u in (-4.3,4.3): WIN(F,u,0.95,1.2,2.9,frame='trim',off=0.36)
    MF=(-D2-3.2,'u',-1); DOOR(MF,0,1.1,0.15,2.6,frame='trim')
    for u in (-2.0,2.0): WIN(MF,u,0.95,1.2,2.6,frame='trim')
    for i in range(8): WIN(E,-D2+2.6+i*2.05,0.85,1.2,2.5,frame='trim')
    for i in range(5): WIN(Wf,-D2+3.4+i*3.1,0.85,1.2,2.5,frame='trim')
    DOOR(B,0,2.2,0.15,3.2,frame='trim',off=0.36)
    for u in (-3.4,3.4): WIN(B,u,0.9,6.2,7.8,frame='trim')
    for v in (-D2+3.5,D2-3.5):
        s.cyl(0,v,0.62,11.35,12.2,mat='wall',seg=12)
        LATHE(0,v,[(0.78,12.2),(0.72,12.55),(0.42,12.9),(0.08,13.1)],mat='roof',seg=12)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.6m/total 13.35m from nomination form, documented dimensions/stories and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=3,wall_color_from_stage=3))
if __name__=="__main__":
    main()
