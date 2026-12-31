#!/usr/bin/env python3
"""Smith, C. Harvey, House (78001101), 255 4th Ave., E., Twin Falls, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-11).
C. Harvey Smith House, 255 4th Ave E: two-story brick-and-clapboard Georgian Revival, white-painted brick first story, gabled clapboard second story separated by modillioned cornice, stone quoins, stone sills/lintels, four clapboard gables with modillions, front gable modified Palladian window, front porch with Ionic columns (enclosed). Photo: steep front gable, Palladian window, full porch, side gable dormer, chimney.
MATCH: Chosen bcf1b57a v4 score34.0 dist6.0m area134.8m2 14.8x9.1m, nearest of three identical-area houses in a row (0da26680 dist9.2, 8ae5cf59 dist20.1) on 4th Ave E, assumptive nearest <=25m; margin only 3.2 so footprint_problem unsure-match.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u = front width at
41.9deg, v = depth, front at -v. Model 13.8x8.6m.
Individual specification; no procedural generator."""
import math, sys
from pathlib import Path
REF="78001101"; NAME='Smith, C. Harvey, House'; GERS="bcf1b57a-9ba2-4039-9ec2-75b1cc884014"
ANG=41.9; EAVE=5.0; TOTAL=7.3; W=12.8; D=8.4
CU=0.0; CV=0.0
WALL=[0.96, 0.95, 0.92, 1]; ROOF=[0.38, 0.36, 0.34, 1]; ACCENT=[0.1, 0.14, 0.18, 1]; TEXTURE="brick"
ANCHOR=(-114.464918475,42.55646485)
FOOTPRINTS=[
 {'gersId': 'bcf1b57a-9ba2-4039-9ec2-75b1cc884014', 'version': 4, 'outline': [[-114.464889, 42.55654], [-114.4650229, 42.5564509], [-114.464948, 42.5563897], [-114.464814, 42.5564788], [-114.464889, 42.55654]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000050000004ad1cabdc09d5cc03a75e5b33c47454007d968efc29d5cc036aa78c839474540cd9541b5c19d5cc066aa16c737474540452e3883bf9d5cc06b7583b23a4745404ad1cabdc09d5cc03a75e5b33c474540",-114.464918475,42.55646485)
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
    def ARCH(face,c,w,h0,h1,mat='accent',off=0.07,frame=None):
        off=off+0.10  # proud of wall panels in painter-sorted renders
        if frame: ARCH(face,c,w+0.24,h0-0.06,h1+0.1,frame,off-0.27)
        r=w/2; spring=h1-r; cu,cv,du,dv=_ctr(face,c,off)
        for i in range(7):
            x0=-r+2*r*i/7; x1=-r+2*r*(i+1)/7
            t0=spring+math.sqrt(max(0.0,r*r-x0*x0)); t1=spring+math.sqrt(max(0.0,r*r-x1*x1))
            p0=(cu+du*x0,cv+dv*x0); p1=(cu+du*x1,cv+dv*x1)
            Q(mat,[(p0[0],p0[1],h0),(p1[0],p1[1],h0),(p1[0],p1[1],t1),(p0[0],p0[1],t0)])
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
    def SHEDV(u0,u1,v0,v1,h0,h1,over=0.25,mat='roof',gmat='wall'):
        Q(mat,[(u0-over,v0-over,h0),(u1+over,v0-over,h0),(u1+over,v1+over,h1),(u0-over,v1+over,h1)])
        Q(gmat,[(u0,v0,h0),(u0,v1,h1),(u0,v1,h0)]); Q(gmat,[(u1,v1,h0),(u1,v0,h0),(u1,v1,h1)])
    def STEPS(face,c,w,top,n,mat='roof'):
        fixed,ax,sgn=face
        for i in range(n):
            hh=top*(n-i)/n; off=0.18+i*0.3
            if ax=='u': BOX(c-w/2,c+w/2,fixed+sgn*off-0.16,fixed+sgn*off+0.16,0,hh,mat=mat)
            else: BOX(fixed+sgn*off-0.16,fixed+sgn*off+0.16,c-w/2,c+w/2,0,hh,mat=mat)
    F=(-D2,'u',-1); B=(D2,'u',1); E=(W2,'v',1); Wf=(-W2,'v',-1)
    WALLS(-W2,W2,-D2,D2,0,3.6)
    BAND(-W2,W2,-D2,D2,3.6,3.95,mat='trim',off=0.17)
    for i in range(17):
        u=-W2+0.4+i*(W-0.8)/16; BOX(u-0.07,u+0.07,-D2-0.2,-D2,3.32,3.6,mat='wall')
    WALLS(-W2+0.15,W2-0.15,-D2+0.15,D2-0.15,3.95,EAVE)
    GABLE(-W2+0.15,W2-0.15,-D2+0.15,D2-0.15,EAVE,TOTAL,axis='u',over=0.32)
    WALLS(-3.4,3.4,-D2,0.2,3.95,EAVE)
    GABLE(-3.4,3.4,-D2,0.2,EAVE,7.0,axis='v',over=0.32)
    for u,v in ((-W2,-D2),(W2,-D2),(-W2,D2),(W2,D2)):
        BOX(u-0.27,u+0.27,v-0.27,v+0.27,0,3.6,mat='trim')
    WIN(F,0,1.1,5.15,6.35,frame='trim')
    for u in (-0.95,0.95): WIN(F,u,0.55,5.15,6.0,frame='trim')
    ARCH(F,0,1.1,6.35,6.78,frame='trim')
    WIN(E,0,0.9,5.3,6.3,frame='trim'); WIN(Wf,0,0.9,5.3,6.3,frame='trim')
    BOX(-W2,W2,-D2-2.1,-D2,0,0.45,mat='roof')
    SHEDV(-W2,W2,-D2-2.1,-D2+0.3,3.15,3.62,over=0.3)
    for u in (-6.1,-3.05,3.05,6.1):
        s.cyl(u,-D2-1.9,0.14,0.45,3.0,mat='wall',seg=12)
        BOX(u-0.24,u+0.24,-D2-2.14,-D2-1.66,3.0,3.18,mat='trim')
    BOX(-W2,W2,-D2-2.02,-D2-1.78,0.45,0.95,mat='wall')
    for u in (-5.15,-4.05,-2.15,-1.05,1.05,2.15,4.05,5.15):
        WIN((-D2-1.9,'u',-1),u,0.82,1.05,2.75,frame='trim')
    DOOR(F,0,1.15,0.45,2.85,frame='trim',transom=True)
    for u in (-4.6,4.6): WIN(F,u,1.05,1.05,2.95,frame='trim')
    for face in (E,Wf):
        for v in (-2.4,2.2):
            WIN(face,v,1.0,1.05,2.95,frame='trim'); WIN(face,v,0.9,4.05,4.9,frame='trim')
    for u in (-4.2,0.0,4.2):
        WIN(B,u,1.0,1.05,2.95,frame='trim'); WIN(B,u,0.9,4.05,4.9,frame='trim')
    BOX(2.25,2.95,1.25,1.95,6.0,7.17,mat='roof')
    BOX(2.15,3.05,1.15,2.05,7.17,7.3,mat='wall')
    STEPS((-D2-2.1,'u',-1),0,2.0,0.45,3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.0m/total 7.3m from nomination form, documented dimensions/stories and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=3,wall_color_from_stage=3))
if __name__=="__main__":
    main()
