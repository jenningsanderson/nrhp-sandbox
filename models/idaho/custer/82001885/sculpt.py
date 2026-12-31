#!/usr/bin/env python3
"""Stanley Ranger Station (82001885), S of Stanley on US 93, Stanley, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-11).
Stanley Ranger Station: 1.5-story log station (1933) plus 1-story log outbuilding (1931 meat house), concrete foundations, round-log saddle-notched walls with logs extending beyond joints. Front porch with log railings under half-story gable on tripled log columns; left side entry under hipped veranda wrapping rear. All windows four-over-four with timber frames. Photos: front from southeast; outbuilding side from south.
MATCH: Chosen c6e4b5d1 v2 score38.0 dist2.0m area179.6m2 15.7x11.4m named 'Stanley Museum' (station now museum), score>=34 with margin. Adjacent 6389f889 76.2m2 also named Stanley Museum is the outbuilding; modelled matched main station only, footprint_problem one-of-several.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u = front width at
99.7deg, v = depth, front at -v. Model 15.2x10.8m.
Individual specification; no procedural generator."""
import math, sys
from pathlib import Path
REF="82001885"; NAME='Stanley Ranger Station'; GERS="c6e4b5d1-f48b-4723-9702-eb73f516de86"
ANG=99.7; EAVE=3.3; TOTAL=6.8; W=15.2; D=10.8
CU=0.0; CV=0.0
WALL=[0.42, 0.32, 0.23, 1]; ROOF=[0.34, 0.3, 0.27, 1]; ACCENT=[0.1, 0.14, 0.18, 1]; TEXTURE="clapboard"
ANCHOR=(-114.9298944,44.2257429)
FOOTPRINTS=[
 {'gersId': 'c6e4b5d1-f48b-4723-9702-eb73f516de86', 'version': 2, 'outline': [[-114.9298403, 44.2258215], [-114.9299818, 44.2258042], [-114.9299485, 44.2256643], [-114.929807, 44.2256816], [-114.9298403, 44.2258215]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000050000002ec0e38082bb5cc0e99d0ab8e71c4640033862d284bb5cc05426eb26e71c4640b69db64684bb5cc0f72f5a91e21c4640e12538f581bb5cc08ca77922e31c46402ec0e38082bb5cc0e99d0ab8e71c4640",-114.9298944,44.2257429)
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
    def SHEDV(u0,u1,v0,v1,h0,h1,over=0.25,mat='roof',gmat='wall'):
        Q(mat,[(u0-over,v0-over,h0),(u1+over,v0-over,h0),(u1+over,v1+over,h1),(u0-over,v1+over,h1)])
        Q(gmat,[(u0,v0,h0),(u0,v1,h1),(u0,v1,h0)]); Q(gmat,[(u1,v1,h0),(u1,v0,h0),(u1,v1,h1)])
    def SHEDU(u0,u1,v0,v1,h0,h1,over=0.25,mat='roof',gmat='wall'):
        Q(mat,[(u0-over,v1+over,h0),(u0-over,v0-over,h0),(u1+over,v0-over,h1),(u1+over,v1+over,h1)])
        Q(gmat,[(u0,v0,h0),(u1,v0,h1),(u1,v0,h0)]); Q(gmat,[(u1,v1,h0),(u0,v1,h0),(u0,v1,h1)])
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
    F=(-D2,'u',-1); B=(D2,'u',1); E=(W2,'v',1); Wf=(-W2,'v',-1)
    WALLS(-W2,W2,-D2,D2,0,EAVE); GABLE(-W2,W2,-D2,D2,EAVE,6.0,axis='u',over=0.38)
    BOX(-6.8,6.8,-D2-2.3,-D2,0,0.35,mat='roof')
    GABLE(-3.6,3.6,-D2-2.3,-D2+1.2,3.05,5.0,axis='v',over=0.22)
    SHEDV(-6.8,-3.6,-D2-2.3,-D2+0.4,3.0,3.55,over=0.2)
    SHEDV(3.6,6.8,-D2-2.3,-D2+0.4,3.0,3.55,over=0.2)
    for u in (-6.35,-3.2,0.0,3.2,6.35):
        for du in (-0.24,0.0,0.24): s.cyl(u+du,-D2-2.05,0.13,0.35,3.05,mat='wall',seg=10)
    BOX(-6.8,6.8,-D2-2.28,-D2-1.82,2.82,3.08,mat='wall')
    PF=(-D2-2.05,'u',-1)
    RAIL(PF,-6.35,-0.7,0.35,1.3); RAIL(PF,0.7,6.35,0.35,1.3)
    BOX(-W2-2.0,-W2,-2.5,D2+1.9,0,0.3,mat='roof')
    SHEDU(-W2-2.1,-W2+0.5,-2.6,D2+0.4,2.75,3.4,over=0.15)
    SHEDV(-W2-2.1,2.0,D2,D2+2.0,3.4,2.75,over=0.15)
    for v in (-2.2,0.6,3.4): s.cyl(-W2-1.85,v,0.1,0.3,2.8,mat='wall',seg=10)
    for u in (-5.6,-3.9,3.9,5.6): WIN(F,u,1.0,1.0,2.6,frame='trim')
    DOOR(F,1.7,1.05,0.35,2.5,frame='trim'); DOOR(F,-1.7,1.05,0.35,2.5,frame='trim')
    WIN((-D2-2.3,'u',-1),0,0.85,3.65,4.65,frame='trim')
    for v in (-2.7,2.7): WIN(E,v,1.0,1.0,2.6,frame='trim')
    WIN(E,0,0.85,3.9,5.0,frame='trim'); WIN(Wf,0,0.85,3.9,5.0,frame='trim')
    DOOR(Wf,0.6,1.0,0.3,2.45,frame='trim'); WIN(Wf,-3.2,1.0,1.0,2.6,frame='trim')
    for u in (-4.8,0.0,4.8): WIN(B,u,1.0,1.0,2.6,frame='trim')
    BAND(-W2,W2,-D2,D2,0,0.4,mat='roof',off=0.08)
    for u in (-4.4,4.7):
        BOX(u-0.27,u+0.27,-0.27,0.27,5.5,TOTAL-0.12,mat='trim')
        BOX(u-0.36,u+0.36,-0.36,0.36,TOTAL-0.12,TOTAL,mat='roof')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.3m/total 6.45m from nomination form, documented dimensions/stories and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=3,wall_color_from_stage=3))
if __name__=="__main__":
    main()
