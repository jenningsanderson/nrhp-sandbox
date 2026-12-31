#!/usr/bin/env python3
"""Mackay Episcopal Church (82000336), Park Ave. and College, Mackay, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-11).
1902 one-story frame Episcopal church, rectangular plan, small gabled vestry outset at left rear with own entry, steep main gable and small gabled porch facing street, shiplap, rough stone foundation, broad bed molding at eaves. Windows: four north nave, three south nave, one vestry, triple set west end, rectangular double-hung sash, fictive Gothic frames by porch/vestry, two small covered Gothic gable lights. Square belfry over ridge just back of gable, roof lost (probably pyramidal), square-shingle siding. Porch gable shaped shingles over round arch on tripled round posts, enclosed, concrete stoop. Photos: south view and southeast porch detail.
MATCH: Chosen bde30357 v4 score31.6 dist8.4m area128.9m2 14.0x9.3m, nearest footprint at Park Ave/College (assumptive <=25m, road Park Ave). Rejected 69a1a6ef 56m2 too small and cc3f8c21 named Mackay Community Church 334m away (that is 84001118).
Anchor = footprint ring vertex-mean, never NRHP point. Frame u = front width at
42.1deg, v = depth, front at -v. Model 8.6x13.2m.
Individual specification; no procedural generator."""
import math, sys
from pathlib import Path
REF="82000336"; NAME='Mackay Episcopal Church'; GERS="bde30357-fcf0-4530-8bd2-8f09db2a0c2f"
ANG=42.1; EAVE=3.4; TOTAL=8.3; W=8.6; D=13.2
CU=0.0; CV=0.0
WALL=[0.96, 0.95, 0.92, 1]; ROOF=[0.32, 0.3, 0.28, 1]; ACCENT=[0.1, 0.14, 0.18, 1]; TEXTURE="clapboard"
ANCHOR=(-113.61390747499999,43.911116625)
FOOTPRINTS=[
 {'gersId': 'bde30357-fcf0-4530-8bd2-8f09db2a0c2f', 'version': 4, 'outline': [[-113.6138061, 43.9110978], [-113.6139228, 43.9111912], [-113.6140088, 43.9111355], [-113.6138922, 43.911042], [-113.6138061, 43.9110978]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000050000007665619948675cc0913a4bda9ef445403311db824a675cc09533cae9a1f4454032dd90eb4b675cc0c05c8b16a0f445403f9182024a675cc027a435069df445407665619948675cc0913a4bda9ef44540",-113.61390747499999,43.911116625)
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
    def STEPS(face,c,w,top,n,mat='roof'):
        fixed,ax,sgn=face
        for i in range(n):
            hh=top*(n-i)/n; off=0.18+i*0.3
            if ax=='u': BOX(c-w/2,c+w/2,fixed+sgn*off-0.16,fixed+sgn*off+0.16,0,hh,mat=mat)
            else: BOX(fixed+sgn*off-0.16,fixed+sgn*off+0.16,c-w/2,c+w/2,0,hh,mat=mat)
    F=(-D2,'u',-1); B=(D2,'u',1); E=(W2,'v',1); Wf=(-W2,'v',-1)
    WALLS(-W2,W2,-D2,D2,0,EAVE); GABLE(-W2,W2,-D2,D2,EAVE,6.9,axis='v',over=0.35)
    WALLS(-W2-2.2,-W2+0.3,D2-3.6,D2-0.2,0,2.8)
    GABLE(-W2-2.2,-W2+0.3,D2-3.6,D2-0.2,2.8,4.2,axis='u',over=0.25)
    WALLS(-1.5,1.5,-D2-1.9,-D2,0,2.7); GABLE(-1.5,1.5,-D2-1.9,-D2,2.7,4.3,axis='v',over=0.25)
    BOX(-0.85,0.85,-D2+0.7,-D2+2.4,6.15,7.45,mat='wall')
    for du,dv in ((-0.85,0.7),(0.85,0.7),(-0.85,2.4),(0.85,2.4)):
        BOX(du-0.11,du+0.11,-D2+dv-0.11,-D2+dv+0.11,6.15,7.45,mat='trim')
    WIN((-D2+0.7,'u',-1),0,0.85,6.45,7.25,frame='trim')
    WIN((-D2+2.4,'u',1),0,0.85,6.45,7.25,frame='trim')
    WIN((0.85,'v',1),-D2+1.55,0.85,6.45,7.25,frame='trim')
    WIN((-0.85,'v',-1),-D2+1.55,0.85,6.45,7.25,frame='trim')
    s.pyramid(0,-D2+1.55,1.08,1.08,7.45,TOTAL)
    WIN(F,0,0.95,1.0,2.9,frame='trim')
    for u in (-2.9,2.9):
        WIN(F,u,1.25,2.82,3.62,mat='roof',off=0.045)
        WIN(F,u,0.95,1.0,2.9,off=0.09)
    for u in (-1.15,1.15): WIN(F,u,0.5,4.7,5.5,frame='trim')
    for v in (-4.5,-1.5,1.5,4.5): WIN(E,v,0.95,1.0,2.9,frame='trim')
    for v in (-4.2,-1.4,1.4): WIN(Wf,v,0.95,1.0,2.9,frame='trim')
    WIN((-W2-2.2,'v',-1),D2-1.9,0.85,1.0,2.4,frame='trim')
    WIN(B,0,0.85,4.35,5.55,frame='trim')
    WIN(B,-2.9,0.95,1.0,2.9,frame='trim')
    WIN((D2-0.2,'u',1),-W2-1.0,0.85,1.0,2.4,frame='trim')
    DOOR((D2-3.6,'u',-1),-W2-1.0,0.95,0.15,2.3,frame='trim')
    PF=(-D2-1.9,'u',-1); DOOR(PF,0,1.0,0.15,2.35,frame='trim')
    ARCH(PF,0,1.7,2.45,3.55,mat='roof',off=0.05)
    for u in (-1.38,-1.08,1.08,1.38): s.cyl(u,-D2-1.72,0.09,0.3,2.7,mat='wall',seg=10)
    BAND(-W2,W2,-D2,D2,0,0.5,mat='roof',off=0.08)
    BAND(-W2,W2,-D2,D2,EAVE-0.28,EAVE,mat='wall',off=0.12)
    STEPS(PF,0,1.8,0.35,2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.4m/total 8.3m from nomination form, documented dimensions/stories and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=3,wall_color_from_stage=3))
if __name__=="__main__":
    main()
