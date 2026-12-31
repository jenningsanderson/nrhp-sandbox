#!/usr/bin/env python3
"""Mackay Methodist Episcopal Church (84001118), Custer St. and Park Ave., Mackay, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-11).
1901 Mackay Methodist Episcopal (Community) Church: 1.5-story wood-frame clapboard, rectangular, compatible 1-story rear ell post-1945, outset entry bell tower on northeast lateral wall. Front wall four vertical bays: tower plus three two-over-two sash; southeast end three bays two-over-two; other end 1-story offset windowed bay. Medium-pitched composition gable roof; tower truncated pyramidal roof with thin spire, open belfry on turned posts, pent roof below, round window above paneled double doors, pedimented window heads, single brick chimney at peak. Photos northeast and east.
MATCH: Chosen cc3f8c21 v2 score22.3 dist32.0m area362.2m2 25.2x14.4m named 'Mackay Community Church' — exact common-name identity; NRHP point is offset from footprint. Rejected nearer unnamed 5efb50e1/56dbf865 blocks across Custer St/Park Ave. Footprint larger than nave+ell, modelled inset, footprint_problem too-big.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u = front width at
-45.0deg, v = depth, front at -v. Model 10.4x19.0m.
Individual specification; no procedural generator."""
import math, sys
from pathlib import Path
REF="84001118"; NAME='Mackay Methodist Episcopal Church'; GERS="cc3f8c21-14bb-4119-93c5-322c1d04c865"
ANG=-45.0; EAVE=4.0; TOTAL=9.3; W=10.4; D=17.0
CU=0.0; CV=0.0
WALL=[0.96, 0.95, 0.92, 1]; ROOF=[0.4, 0.38, 0.36, 1]; ACCENT=[0.1, 0.14, 0.18, 1]; TEXTURE="clapboard"
ANCHOR=(-113.6111788,43.913392825)
FOOTPRINTS=[
 {'gersId': 'cc3f8c21-14bb-4119-93c5-322c1d04c865', 'version': 2, 'outline': [[-113.611004, 43.9134276], [-113.6111319, 43.913519], [-113.6113536, 43.9133581], [-113.6112257, 43.9132666], [-113.611004, 43.9134276]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000005000000696e85b01a675cc0c3a11232ebf44540b602f9c81c675cc027a3ca30eef44540ae92d96a20675cc0b38410ebe8f4454062fe65521e675cc0bac381ebe5f44540696e85b01a675cc0c3a11232ebf44540",-113.6111788,43.913392825)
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
    def DISC(face,c,d,hc,mat='accent',off=0.07,frame=None):
        off=off+0.10  # proud of wall panels in painter-sorted renders
        if frame: DISC(face,c,d+0.22,hc,frame,off-0.27)
        r=d/2; cu,cv,du,dv=_ctr(face,c,off)
        for i in range(7):
            y0=-r+2*r*i/7; y1=-r+2*r*(i+1)/7
            a0=math.sqrt(max(0.0,r*r-y0*y0)); a1=math.sqrt(max(0.0,r*r-y1*y1))
            Q(mat,[(cu-du*a0,cv-dv*a0,hc+y0),(cu+du*a0,cv+dv*a0,hc+y0),
                   (cu+du*a1,cv+dv*a1,hc+y1),(cu-du*a1,cv-dv*a1,hc+y1)])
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
    def HIP(u0,u1,v0,v1,eave,top,inset,over=0.3,mat='roof'):
        u0-=over; u1+=over; v0-=over; v1+=over
        if (u1-u0)>=(v1-v0):
            vm=(v0+v1)/2; a,b=u0+inset,u1-inset
            Q(mat,[(u0,v0,eave),(u1,v0,eave),(b,vm,top),(a,vm,top)])
            Q(mat,[(u1,v1,eave),(u0,v1,eave),(a,vm,top),(b,vm,top)])
            Q(mat,[(u1,v0,eave),(u1,v1,eave),(b,vm,top)]); Q(mat,[(u0,v1,eave),(u0,v0,eave),(a,vm,top)])
        else:
            um=(u0+u1)/2; a,b=v0+inset,v1-inset
            Q(mat,[(u1,v0,eave),(u1,v1,eave),(um,b,top),(um,a,top)])
            Q(mat,[(u0,v1,eave),(u0,v0,eave),(um,a,top),(um,b,top)])
            Q(mat,[(u0,v1,eave),(u1,v1,eave),(um,b,top)]); Q(mat,[(u1,v0,eave),(u0,v0,eave),(um,a,top)])
    def STEPS(face,c,w,top,n,mat='roof'):
        fixed,ax,sgn=face
        for i in range(n):
            hh=top*(n-i)/n; off=0.18+i*0.3
            if ax=='u': BOX(c-w/2,c+w/2,fixed+sgn*off-0.16,fixed+sgn*off+0.16,0,hh,mat=mat)
            else: BOX(fixed+sgn*off-0.16,fixed+sgn*off+0.16,c-w/2,c+w/2,0,hh,mat=mat)
    def PROF(face,c,pts,mat='wall',off=0.05):
        off=off+0.22  # applied false-gable profile, outset from wall
        base=pts[0][1]; cu,cv,du,dv=_ctr(face,c,off)
        for (xa,ha),(xb,hb) in zip(pts,pts[1:]):
            Q(mat,[(cu+du*xa,cv+dv*xa,base),(cu+du*xb,cv+dv*xb,base),
                   (cu+du*xb,cv+dv*xb,hb),(cu+du*xa,cv+dv*xa,ha)])
    def PED(face,c,w,h,mat='wall'):
        PROF(face,c,[(-w/2,h),(0,h+0.32),(w/2,h)],mat,off=0.09)
    F=(-D2,'u',-1); B=(D2,'u',1); E=(W2,'v',1); Wf=(-W2,'v',-1)
    WALLS(-W2,W2,-D2,D2,0,EAVE); GABLE(-W2,W2,-D2,D2,EAVE,6.8,axis='v',over=0.3)
    WALLS(-2.8,2.8,D2,D2+3.2,0,2.8); GABLE(-2.8,2.8,D2,D2+3.2,2.8,4.0,axis='v',over=0.25)
    WALLS(-W2-1.4,-W2+0.2,2.0,6.0,0,3.2); HIP(-W2-1.4,-W2+0.2,2.0,6.0,3.2,4.1,0.8,over=0.25)
    WALLS(W2-0.2,W2+2.2,-D2+0.6,-D2+3.6,0,5.4)
    BOX(W2-0.5,W2+2.5,-D2+0.3,-D2+3.9,5.4,5.68,mat='roof')
    BOX(W2-0.05,W2+2.05,-D2+0.75,-D2+3.45,5.68,5.85,mat='wall')
    for du,dv in ((0.15,0.95),(0.15,3.25),(1.85,0.95),(1.85,3.25)):
        s.cyl(W2+du,-D2+dv,0.09,5.85,7.0,mat='wall',seg=10)
    s.pyramid(W2+1.0,-D2+2.1,1.35,1.65,7.0,8.45)
    s.cyl(W2+1.0,-D2+2.1,0.035,8.45,TOTAL,mat='accent',seg=6)
    BOX(W2+0.15,W2+1.85,-D2+0.88,-D2+1.02,5.95,6.35,mat='wall')
    BOX(W2+0.15,W2+1.85,-D2+3.18,-D2+3.32,5.95,6.35,mat='wall')
    BOX(W2+1.78,W2+1.92,-D2+0.95,-D2+3.25,5.95,6.35,mat='wall')
    TF=(W2+2.2,'v',1); DOOR(TF,-D2+2.1,1.6,0.15,2.7,frame='trim',transom=True)
    DISC(TF,-D2+2.1,0.85,4.15,frame='trim')
    for u in (-3.2,0.0,3.2):
        WIN(F,u,1.0,1.35,3.55,frame='trim'); PED(F,u,1.3,3.68)
    WIN(F,0,0.85,4.6,5.8,frame='trim')
    for v in (-3.2,0.6,4.4):
        WIN(E,v,1.0,1.35,3.55,frame='trim'); PED(E,v,1.3,3.68)
    for v in (-5.5,-2.0): WIN(Wf,v,1.0,1.35,3.55,frame='trim'); PED(Wf,v,1.3,3.68)
    for v in (3.1,4.9): WIN((-W2-1.4,'v',-1),v,0.9,1.2,2.8,frame='trim')
    WIN((D2+3.2,'u',1),0,1.0,1.1,2.5,frame='trim')
    WIN((2.8,'v',1),D2+1.6,0.9,1.1,2.5,frame='trim')
    BAND(-W2,W2,-D2,D2,EAVE-0.3,EAVE,mat='wall',off=0.11)
    BOX(-0.33,0.33,1.7,2.35,6.1,7.55,mat='roof'); BOX(-0.43,0.43,1.6,2.45,7.55,7.68,mat='wall')
    STEPS(TF,-D2+2.1,2.0,0.4,2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.0m/total 9.3m from nomination form, documented dimensions/stories and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=3,wall_color_from_stage=3))
if __name__=="__main__":
    main()
