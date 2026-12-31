#!/usr/bin/env python3
"""Ramona Theater (76000682), 113 Broadway, Buhl, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-11).
1928 Ramona Theater, Buhl: Spanish Mission/Islamic movie palace, pink stucco (originally light beige with red/green/pink), four-story corner tower 41ft tall topped by mosque-like dome, finials at tower corners and dome top, crenellated battlements, Moorish-arch and quatrefoil windows, Baroque false gable balancing tower, red tile caps on facade walls. Photo street facade facing west: false-gable left, arched loggia over marquee centre, domed tower right.
MATCH: Chosen 846117e2 v2 score90 point-in-footprint but area3145.6m2 85.8x36.8m is whole merged block, far oversize for theater. Modelled 17x30m theater inset offset toward NRHP point within footprint, footprint_problem too-big. Rejected other merged blocks 8501c8b1/acd32caf.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u = front width at
44.7deg, v = depth, front at -v. Model 17.0x30.0m.
Individual specification; no procedural generator."""
import math, sys
from pathlib import Path
REF="76000682"; NAME='Ramona Theater'; GERS="846117e2-9d29-4a01-b2ce-ca7e9834ad8f"
ANG=44.7; EAVE=7.6; TOTAL=12.5; W=17.0; D=30.0
CU=-14.0; CV=0.0
WALL=[0.9, 0.72, 0.62, 1]; ROOF=[0.62, 0.32, 0.24, 1]; ACCENT=[0.1, 0.14, 0.18, 1]; TEXTURE="stucco"
ANCHOR=(-114.759943375,42.598450275)
FOOTPRINTS=[
 {'gersId': '846117e2-9d29-4a01-b2ce-ca7e9834ad8f', 'version': 2, 'outline': [[-114.7604734, 42.5982959], [-114.7601557, 42.5980609], [-114.7594133, 42.5986046], [-114.7597311, 42.5988397], [-114.7604734, 42.5982959]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000005000000969e9f98abb05cc05aeac5f5944c45408dd71764a6b05cc0174273428d4c454070e93d3a9ab05cc01a1e56139f4c45404310316f9fb05cc0f2857fc7a64c4540969e9f98abb05cc05aeac5f5944c4540",-114.759943375,42.598450275)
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
    def CAP(u0,u1,v0,v1,h,mat='roof'):
        Q(mat,[(u0,v0,h),(u1,v0,h),(u1,v1,h),(u0,v1,h)])
    def PROF(face,c,pts,mat='wall',off=0.05):
        off=off+0.22  # applied false-gable profile, outset from wall
        base=pts[0][1]; cu,cv,du,dv=_ctr(face,c,off)
        for (xa,ha),(xb,hb) in zip(pts,pts[1:]):
            Q(mat,[(cu+du*xa,cv+dv*xa,base),(cu+du*xb,cv+dv*xb,base),
                   (cu+du*xb,cv+dv*xb,hb),(cu+du*xa,cv+dv*xa,ha)])
    def LATHE(cu,cv,prof,mat='roof',seg=14):
        for (r0,h0),(r1,h1) in zip(prof,prof[1:]):
            for i in range(seg):
                a0=2*math.pi*i/seg; a1=2*math.pi*(i+1)/seg
                Q(mat,[(cu+r0*math.cos(a0),cv+r0*math.sin(a0),h0),(cu+r0*math.cos(a1),cv+r0*math.sin(a1),h0),
                       (cu+r1*math.cos(a1),cv+r1*math.sin(a1),h1),(cu+r1*math.cos(a0),cv+r1*math.sin(a0),h1)])
    U0,U1,V0,V1=CU-W2,CU+W2,CV-D2,CV+D2
    F=(V0,'u',-1); B=(V1,'u',1); E=(U1,'v',1); Wf=(U0,'v',-1)
    WALLS(U0,U1,V0,V1,0,EAVE); CAP(U0+0.4,U1-0.4,V0+0.4,V1-0.4,EAVE+0.05,mat='accent')
    BAND(U0,U1,V0,V1,EAVE,8.35,mat='wall',off=0.07)
    BAND(U0,U1,V0,V1,8.35,8.6,mat='roof',off=0.13)
    WALLS(U0,U0+5.0,V0-0.35,V0+0.6,0,9.2)
    PROF((V0-0.35,'u',-1),U0+2.5,[(-2.5,9.2),(-2.5,10.0),(-1.6,10.7),(-0.7,11.3),(0,11.55),
         (0.7,11.3),(1.6,10.7),(2.5,10.0),(2.5,9.2)],mat='wall',off=0.06)
    WALLS(U1-4.6,U1,V0-0.4,V0+4.2,0,10.2)
    for i in range(6):
        u=U1-4.6+i*4.6/5; BOX(u-0.26,u+0.26,V0-0.6,V0-0.05,10.2,10.85,mat='wall')
        v=V0-0.4+i*4.6/5; BOX(U1-0.05,U1+0.4,v-0.26,v+0.26,10.2,10.85,mat='wall')
    for du,dv in ((-4.45,-0.25),(-0.15,-0.25),(-4.45,4.05),(-0.15,4.05)):
        s.cyl(U1+du,V0+dv,0.08,10.2,11.45,mat='roof',seg=8)
        s.cone(U1+du,V0+dv,0.17,11.45,11.9,mat='roof',seg=8)
    s.cyl(U1-2.3,V0+1.9,1.7,10.2,10.75,mat='wall',seg=16)
    LATHE(U1-2.3,V0+1.9,[(1.85,10.75),(1.82,11.3),(1.5,11.9),(0.9,12.22),(0.35,12.38),(0.08,12.42)],mat='roof',seg=16)
    s.cyl(U1-2.3,V0+1.9,0.05,12.5,TOTAL,mat='roof',seg=6)
    BOX(CU-3.4,CU+3.4,V0-1.6,V0,3.55,3.95,mat='roof')
    for u in (CU-3.2,CU+3.2): s.cyl(u,V0-1.45,0.08,0,3.55,mat='accent',seg=8)
    for u in (CU-2.2,CU,CU+2.2): DOOR(F,u,1.5,0.15,3.3,frame='trim')
    for du in (-2.6,-1.3,0.0,1.3,2.6):
        ARCH(F,CU+du,0.85,4.6,6.7,frame='trim'); DISC(F,CU+du,0.65,7.35,frame='trim')
    ARCH((V0-0.35,'u',-1),U0+2.5,0.9,5.0,7.2,frame='trim')
    DISC((V0-0.35,'u',-1),U0+2.5,0.6,8.05,frame='trim')
    ARCH((V0-0.35,'u',-1),U0+2.5,0.65,9.45,10.6,frame='trim')
    for du in (-3.4,-1.2): ARCH((V0-0.4,'u',-1),U1+du,0.8,8.3,10.0,frame='trim')
    ARCH(E,V0+1.9,0.8,8.3,10.0,frame='trim')
    for v in (V0+8,V0+15,V0+22):
        WIN(E,v,0.9,2.2,4.2,frame='trim'); WIN(Wf,v,0.9,2.2,4.2,frame='trim')
    DOOR(B,CU,1.8,0.15,3.2,frame='trim')
    for du in (-5.5,-2.8,2.8,5.5): WIN(B,CU+du,0.9,2.2,4.2,frame='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.6m/total 12.9m from nomination form, documented dimensions/stories and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=3,wall_color_from_stage=3))
if __name__=="__main__":
    main()
