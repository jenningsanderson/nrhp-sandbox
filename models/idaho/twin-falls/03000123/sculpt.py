#!/usr/bin/env python3
"""Union School (03000123), 21337 US 30, Filer, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-11).
1914 Union School, Filer: one-story yellow-brick pavilion plan, central projecting portal, symmetrical massing/fenestration, concrete foundation, ~2400sqft main floor. Pair of two-over-two windows each side of recessed entry above eight concrete steps, transom over paired wood doors, fluted brick pilasters, name panel above. Roof overhang with false beams encircles, brick parapet capped concrete, triangular parapet over portal. East/west and south: two sets of three two-over-two windows below segmental transoms; concrete ledgement/bandcourses, engaged corner columns. Brick chimney west. Photos front (north), entry, west, east/south.
MATCH: Chosen b79f5dc1 v2 score38.3 dist1.7m area284.9m2 25.7x12.3m at 21337 US30, score>=34 margin over 41912027. Yellow brick = beige baseColor per instruction.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u = front width at
0.6deg, v = depth, front at -v. Model 24.5x11.4m.
Individual specification; no procedural generator."""
import math, sys
from pathlib import Path
REF="03000123"; NAME='Union School'; GERS="b79f5dc1-9f33-460a-af51-ed59c22474c1"
ANG=0.6; EAVE=4.6; TOTAL=6.2; W=24.5; D=11.4
CU=0.0; CV=0.0
WALL=[0.85, 0.68, 0.38, 1]; ROOF=[0.45, 0.44, 0.42, 1]; ACCENT=[0.1, 0.14, 0.18, 1]; TEXTURE="brick"
ANCHOR=(-114.5497600375,42.5635743625)
FOOTPRINTS=[
 {'gersId': 'b79f5dc1-9f33-460a-af51-ed59c22474c1', 'version': 2, 'outline': [[-114.5498368, 42.563588], [-114.5499191, 42.5635874], [-114.5499179, 42.5635005], [-114.5496048, 42.5635028], [-114.5496061, 42.5635959], [-114.5496791, 42.5635953], [-114.5496794, 42.5636131], [-114.5498371, 42.5636119], [-114.5498368, 42.563588]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000009000000c988b08630a35cc08335cea623484540877ce1df31a35cc006b8c5a1234845400affd8da31a35cc0cc63cdc820484540606e9cb92ca35cc02b9a18dc20484540a84b10bf2ca35cc0715413e923484540dd723ff12da35cc0f4d60ae4234845403c9281f22da35cc0700c5c792448454029a8f28730a35cc076114b6f24484540c988b08630a35cc08335cea623484540",-114.5497600375,42.5635743625)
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
    def CAP(u0,u1,v0,v1,h,mat='roof'):
        Q(mat,[(u0,v0,h),(u1,v0,h),(u1,v1,h),(u0,v1,h)])
    def PROF(face,c,pts,mat='wall',off=0.05):
        off=off+0.22  # applied false-gable profile, outset from wall
        base=pts[0][1]; cu,cv,du,dv=_ctr(face,c,off)
        for (xa,ha),(xb,hb) in zip(pts,pts[1:]):
            Q(mat,[(cu+du*xa,cv+dv*xa,base),(cu+du*xb,cv+dv*xb,base),
                   (cu+du*xb,cv+dv*xb,hb),(cu+du*xa,cv+dv*xa,ha)])
    def STEPS(face,c,w,top,n,mat='roof'):
        fixed,ax,sgn=face
        for i in range(n):
            hh=top*(n-i)/n; off=0.18+i*0.3
            if ax=='u': BOX(c-w/2,c+w/2,fixed+sgn*off-0.16,fixed+sgn*off+0.16,0,hh,mat=mat)
            else: BOX(fixed+sgn*off-0.16,fixed+sgn*off+0.16,c-w/2,c+w/2,0,hh,mat=mat)
    F=(-D2,'u',-1); B=(D2,'u',1); E=(W2,'v',1); Wf=(-W2,'v',-1)
    WALLS(-W2,W2,-D2,D2,0,EAVE); CAP(-W2+0.3,W2-0.3,-D2+0.3,D2-0.3,EAVE+0.05,mat='accent')
    BAND(-W2,W2,-D2,D2,EAVE,5.25,mat='wall',off=0.08)
    BAND(-W2,W2,-D2,D2,5.25,5.42,mat='roof',off=0.15)
    WALLS(-3.2,3.2,-D2-1.6,-D2,0,5.0)
    BAND(-3.2,3.2,-D2-1.6,-D2,5.0,5.3,mat='roof',off=0.12)
    PROF((-D2-1.6,'u',-1),0,[(-3.2,5.3),(0,6.12),(3.2,5.3)],mat='wall',off=0.06)
    for u in (-2.55,2.55): BOX(u-0.34,u+0.34,-D2-1.92,-D2-1.28,0,5.0,mat='wall')
    PF=(-D2-1.6,'u',-1)
    WIN(PF,0,2.6,3.85,4.45,mat='trim',frame='trim')
    DOOR(PF,0,1.9,0.9,3.3,frame='trim',transom=True)
    STEPS(PF,0,2.6,0.9,8)
    for u in (-6.9,-5.2,5.2,6.9): WIN(F,u,1.15,1.7,3.9,frame='trim')
    for face in (E,Wf):
        for v in (-4.2,-3.0,-1.8,1.8,3.0,4.2):
            WIN(face,v,0.95,1.7,3.9,frame='trim'); ARCH(face,v,0.95,3.95,4.38,frame='trim')
    for u in (-8.6,-7.0,-5.4,5.4,7.0,8.6):
        WIN(B,u,0.95,1.7,3.9,frame='trim'); ARCH(B,u,0.95,3.95,4.38,frame='trim')
    for i in range(13):
        u=-W2+1.0+i*(W-2.0)/12
        BOX(u-0.11,u+0.11,-D2-0.42,-D2,4.12,EAVE,mat='roof')
        BOX(u-0.11,u+0.11,D2,D2+0.42,4.12,EAVE,mat='roof')
    for i in range(6):
        v=-D2+1.0+i*(D-2.0)/5
        BOX(W2,W2+0.42,v-0.11,v+0.11,4.12,EAVE,mat='roof')
        BOX(-W2-0.42,-W2,v-0.11,v+0.11,4.12,EAVE,mat='roof')
    for u,v in ((-W2,-D2),(W2,-D2),(-W2,D2),(W2,D2)):
        BOX(u-0.32,u+0.32,v-0.32,v+0.32,0,5.3,mat='wall')
    BAND(-W2,W2,-D2,D2,1.15,1.38,mat='roof',off=0.09)
    BAND(-W2,W2,-D2,D2,0,0.55,mat='roof',off=0.08)
    BOX(-9.9,-9.1,2.1,2.9,EAVE,TOTAL-0.13,mat='wall')
    BOX(-10.0,-9.0,2.0,3.0,TOTAL-0.13,TOTAL,mat='roof')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.6m/total 6.2m from nomination form, documented dimensions/stories and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=3,wall_color_from_stage=3))
if __name__=="__main__":
    main()
