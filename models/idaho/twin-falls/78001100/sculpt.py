#!/usr/bin/env python3
"""Idaho Power Substation (78001100), Van Buren St. and Filer Ave., Twin Falls, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-11).
Idaho Power Substation, Twin Falls: one-story painted-concrete Mission building, red tile roof, five bays wide, half-story stucco wall extending left capped with tile, two-story tower immediate right of centre with Baroque false gables, round-arch casements, wrought-iron balcony over inset entry entablature, ogee concrete balcony-window frame; all other windows round-arched; bay right of tower same height as extended left wall. Photo front from southeast: three tall arches left, tower centre-right.
MATCH: Chosen ba42ac85 v4 score38.7 dist1.3m area259.0m2 24.9x16.9m at Van Buren/Filer, score>=34 margin. Depth includes yard wall; modelled building inset in depth.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u = front width at
179.2deg, v = depth, front at -v. Model 23.5x11.0m.
Individual specification; no procedural generator."""
import math, sys
from pathlib import Path
REF="78001100"; NAME='Idaho Power Substation'; GERS="ba42ac85-a9ef-4dbf-beda-26a6124b9312"
ANG=179.2; EAVE=4.6; TOTAL=8.6; W=23.5; D=11.0
CU=0.0; CV=0.0
WALL=[0.94, 0.92, 0.88, 1]; ROOF=[0.62, 0.32, 0.25, 1]; ACCENT=[0.1, 0.14, 0.18, 1]; TEXTURE="stucco"
ANCHOR=(-114.47091,42.570684166666666)
FOOTPRINTS=[
 {'gersId': 'ba42ac85-a9ef-4dbf-beda-26a6124b9312', 'version': 4, 'outline': [[-114.470858, 42.57076], [-114.470859, 42.570683], [-114.471087, 42.570685], [-114.471088, 42.57061], [-114.470785, 42.570607], [-114.470783, 42.57076], [-114.470858, 42.57076]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000007000000d7c39789229e5cc0b7eee6a90e494540bf81c98d229e5cc00cb1fa230c49454087a4164a269e5cc0aca8c1340c4945406f62484e269e5cc0a2629cbf09494540a29c6857219e5cc031ef71a609494540d120054f219e5cc0b7eee6a90e494540d7c39789229e5cc0b7eee6a90e494540",-114.47091,42.570684166666666)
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
    def ARCH(face,c,w,h0,h1,mat='accent',off=0.07,frame=None):
        off=off+0.10  # proud of wall panels in painter-sorted renders
        if frame: ARCH(face,c,w+0.24,h0-0.06,h1+0.1,frame,off-0.27)
        r=w/2; spring=h1-r; cu,cv,du,dv=_ctr(face,c,off)
        for i in range(7):
            x0=-r+2*r*i/7; x1=-r+2*r*(i+1)/7
            t0=spring+math.sqrt(max(0.0,r*r-x0*x0)); t1=spring+math.sqrt(max(0.0,r*r-x1*x1))
            p0=(cu+du*x0,cv+dv*x0); p1=(cu+du*x1,cv+dv*x1)
            Q(mat,[(p0[0],p0[1],h0),(p1[0],p1[1],h0),(p1[0],p1[1],t1),(p0[0],p0[1],t0)])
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
    def CAP(u0,u1,v0,v1,h,mat='roof'):
        Q(mat,[(u0,v0,h),(u1,v0,h),(u1,v1,h),(u0,v1,h)])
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
    def PROF(face,c,pts,mat='wall',off=0.05):
        off=off+0.22  # applied false-gable profile, outset from wall
        base=pts[0][1]; cu,cv,du,dv=_ctr(face,c,off)
        for (xa,ha),(xb,hb) in zip(pts,pts[1:]):
            Q(mat,[(cu+du*xa,cv+dv*xa,base),(cu+du*xb,cv+dv*xb,base),
                   (cu+du*xb,cv+dv*xb,hb),(cu+du*xa,cv+dv*xa,ha)])
    def RAIL(face,c0,c1,h0,h1,mat='wall'):
        fixed,ax,sgn=face; off=sgn*0.05
        if ax=='u':
            BOX(c0,c1,fixed+off-0.05,fixed+off+0.05,h1-0.09,h1,mat=mat)
            BOX(c0,c1,fixed+off-0.04,fixed+off+0.04,(h0+h1)/2-0.04,(h0+h1)/2+0.04,mat=mat)
            n=max(2,int((c1-c0)/0.85))
            for i in range(n+1):
                u=c0+(c1-c0)*i/n; BOX(u-0.045,u+0.045,fixed+off-0.045,fixed+off+0.045,h0,h1,mat=mat)
        else:
            BOX(fixed+off-0.05,fixed+off+0.05,c0,c1,h1-0.09,h1,mat=mat)
            BOX(fixed+off-0.04,fixed+off+0.04,c0,c1,(h0+h1)/2-0.04,(h0+h1)/2+0.04,mat=mat)
            n=max(2,int((c1-c0)/0.85))
            for i in range(n+1):
                v=c0+(c1-c0)*i/n; BOX(fixed+off-0.045,fixed+off+0.045,v-0.045,v+0.045,h0,h1,mat=mat)
    F=(-D2+1.2,'u',-1); B=(D2-1.2,'u',1)
    WALLS(-6.0,6.8,-D2+1.2,D2-1.2,0,EAVE)
    GABLE(-6.0,6.8,-D2+1.2,D2-1.2,EAVE,5.9,axis='u',over=0.28)
    WALLS(-W2,-6.0,-D2+1.8,D2-1.8,0,2.7); CAP(-W2,-6.0,-D2+1.8,D2-1.8,2.95,mat='wall')
    BAND(-W2,-6.0,-D2+1.8,D2-1.8,2.7,2.95,mat='roof',off=0.1)
    WALLS(6.8,W2,-D2+1.8,D2-1.8,0,2.7); CAP(6.8,W2,-D2+1.8,D2-1.8,2.95,mat='wall')
    BAND(6.8,W2,-D2+1.8,D2-1.8,2.7,2.95,mat='roof',off=0.1)
    WALLS(2.0,6.4,-D2+0.6,D2-1.2,0,7.6); CAP(2.0,6.4,-D2+0.6,D2-1.2,7.65,mat='wall')
    BAND(2.0,6.4,-D2+0.6,D2-1.2,7.6,7.88,mat='roof',off=0.12)
    PROF((-D2+0.6,'u',-1),4.2,[(-2.35,7.6),(-2.35,8.22),(-1.3,8.58),(0,8.72),(1.3,8.58),
         (2.35,8.22),(2.35,7.6)],mat='roof',off=0.02)
    PROF((-D2+0.6,'u',-1),4.2,[(-2.2,7.6),(-2.2,8.1),(-1.2,8.45),(0,TOTAL),(1.2,8.45),
         (2.2,8.1),(2.2,7.6)],mat='wall',off=0.06)
    for u in (2.15,6.25): BOX(u-0.16,u+0.16,-D2+0.42,-D2+0.78,0,7.6,mat='wall')
    PROF((6.4,'v',1),-0.3,[(-3.4,7.6),(-3.4,8.05),(-1.8,8.4),(0,8.55),(1.8,8.4),
         (3.4,8.05),(3.4,7.6)],mat='wall',off=0.06)
    for u in (-4.6,-2.0,0.6): ARCH(F,u,1.1,0.9,4.0,frame='trim')
    TF=(-D2+0.6,'u',-1)
    DOOR(TF,4.2,1.5,0.15,2.9,frame='trim')
    BOX(3.15,5.25,-D2-0.15,-D2+0.6,3.05,3.35,mat='wall')
    BOX(3.2,5.2,-D2-0.3,-D2+0.6,3.5,3.72,mat='roof')
    RAIL((-D2-0.25,'u',-1),3.25,5.15,3.72,4.55,mat='accent')
    for u in (3.3,3.85,4.2,4.55,5.1): s.cyl(u,-D2-0.28,0.035,3.72,4.55,mat='accent',seg=6)
    ARCH(TF,4.2,1.25,3.85,6.1,frame='trim')
    for u in (3.5,4.2,4.9): ARCH(TF,u,0.55,6.45,7.45,frame='trim')
    ARCH((-D2+1.8,'u',-1),9.2,0.95,0.8,2.4,frame='trim')
    for u in (-4.6,-2.0,0.6,4.2): ARCH(B,u,1.1,0.9,4.0,frame='trim')
    ARCH((-6.0,'v',-1),0,1.0,0.9,3.8,frame='trim')
    ARCH((6.8,'v',1),2.8,1.0,0.9,3.8,frame='trim')
    BAND(-6.0,6.8,-D2+1.2,D2-1.2,EAVE-0.28,EAVE,mat='wall',off=0.11)
    BAND(-6.0,6.8,-D2+1.2,D2-1.2,0,0.5,mat='roof',off=0.08)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.6m/total 8.6m from nomination form, documented dimensions/stories and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=3,wall_color_from_stage=3))
if __name__=="__main__":
    main()
