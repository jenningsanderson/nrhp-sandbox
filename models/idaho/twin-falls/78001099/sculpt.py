#!/usr/bin/env python3
"""Buhl City Hall (78001099), Broadway and Elm St., Buhl, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-11).
Buhl City Hall: two-story Mission stucco, outset centre bay with Baroque false gable dominating facade, entry porch first floor, pair of second-story doors with large round-arch window to porch-roof balcony, circular windows flanking. All first-story openings round-arched incl two fire-house doors left rear with terra-cotta pilasters; carriage-porch entry right side. Hipped roof broken at corners by curved battlements, two asymmetrical chimneys. Photo front from east.
MATCH: Chosen f223edad v2 score90 point-in-footprint but area1765.8m2 58.8x36.4m merged/oversize. Modelled 24x15m city-hall inset toward NRHP point, footprint_problem too-big.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u = front width at
133.8deg, v = depth, front at -v. Model 24.0x15.0m.
Individual specification; no procedural generator."""
import math, sys
from pathlib import Path
REF="78001099"; NAME='Buhl City Hall'; GERS="f223edad-d27e-44e5-bd8b-e2c5aeae4b24"
ANG=133.8; EAVE=7.4; TOTAL=9.6; W=24.0; D=15.0
CU=6.0; CV=0.0
WALL=[0.92, 0.86, 0.76, 1]; ROOF=[0.5, 0.38, 0.33, 1]; ACCENT=[0.1, 0.14, 0.18, 1]; TEXTURE="stucco"
ANCHOR=(-114.76163075,42.59996525)
FOOTPRINTS=[
 {'gersId': 'f223edad-d27e-44e5-bd8b-e2c5aeae4b24', 'version': 2, 'outline': [[-114.761867, 42.599911], [-114.761823, 42.599942], [-114.761482, 42.599678], [-114.761204, 42.599873], [-114.76143, 42.600048], [-114.761475, 42.600016], [-114.761744, 42.600224], [-114.762021, 42.60003], [-114.761867, 42.599911]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000009000000b439ce6dc2b05cc05dc136e2c94c4540cd9541b5c1b05cc098bf42e6ca4c4540889fff1ebcb05cc0ba10ab3fc24c45406765fb90b7b05cc0706072a3c84c45405f0ce544bbb05cc0de03745fce4c45402f6ea301bcb05cc0d2890453cd4c454026fbe769c0b05cc01c23d923d44c45406077baf3c4b05cc0374f75c8cd4c4540b439ce6dc2b05cc05dc136e2c94c4540",-114.76163075,42.59996525)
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
    def SHEDU(u0,u1,v0,v1,h0,h1,over=0.25,mat='roof',gmat='wall'):
        Q(mat,[(u0-over,v1+over,h0),(u0-over,v0-over,h0),(u1+over,v0-over,h1),(u1+over,v1+over,h1)])
        Q(gmat,[(u0,v0,h0),(u1,v0,h1),(u1,v0,h0)]); Q(gmat,[(u1,v1,h0),(u0,v1,h0),(u0,v1,h1)])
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
    def PROF(face,c,pts,mat='wall',off=0.05):
        off=off+0.22  # applied false-gable profile, outset from wall
        base=pts[0][1]; cu,cv,du,dv=_ctr(face,c,off)
        for (xa,ha),(xb,hb) in zip(pts,pts[1:]):
            Q(mat,[(cu+du*xa,cv+dv*xa,base),(cu+du*xb,cv+dv*xb,base),
                   (cu+du*xb,cv+dv*xb,hb),(cu+du*xa,cv+dv*xa,ha)])
    U0,U1,V0,V1=CU-W2,CU+W2,CV-D2,CV+D2
    F=(V0,'u',-1); B=(V1,'u',1); E=(U1,'v',1); Wf=(U0,'v',-1)
    WALLS(U0,U1,V0,V1,0,EAVE); HIP(U0,U1,V0,V1,EAVE,8.2,5.5,over=0.25)
    WALLS(CU-3.6,CU+3.6,V0-1.1,V0,0,8.3)
    PROF((V0-1.1,'u',-1),CU,[(-3.75,8.3),(-3.75,8.98),(-2.3,9.3),(-1.05,9.08),(0,9.5),
         (1.05,9.08),(2.3,9.3),(3.75,8.98),(3.75,8.3)],mat='roof',off=0.02)
    PROF((V0-1.1,'u',-1),CU,[(-3.6,8.3),(-3.6,8.85),(-2.2,9.15),(-1.0,8.95),(0,9.35),
         (1.0,8.95),(2.2,9.15),(3.6,8.85),(3.6,8.3)],mat='wall',off=0.06)
    BOX(CU-2.8,CU+2.8,V0-2.7,V0-1.1,0,0.3,mat='roof')
    BOX(CU-3.1,CU+3.1,V0-3.0,V0-0.9,3.4,3.72,mat='roof')
    for u in (CU-2.55,CU+2.55): s.cyl(u,V0-2.5,0.14,0.3,3.4,mat='wall',seg=10)
    ARCH((V0-1.1,'u',-1),CU,2.2,3.9,7.3,frame='trim')
    for du in (-2.5,2.5): DISC((V0-1.1,'u',-1),CU+du,0.75,6.2,frame='trim')
    ARCH((V0-1.1,'u',-1),CU,1.9,0.3,3.2,frame='trim')
    for du in (-9.5,-6.5,6.5,9.5):
        ARCH(F,CU+du,1.2,0.4,3.3,frame='trim'); WIN(F,CU+du,1.05,4.5,6.9,frame='trim')
    for v in (-3.5,-0.5):
        ARCH(Wf,v,2.2,0.15,3.4,frame='trim')
        for dv in (-1.35,1.35): BOX(U0-0.28,U0+0.05,v+dv-0.18,v+dv+0.18,0,3.6,mat='roof')
    WIN(Wf,3.5,1.05,4.5,6.9,frame='trim'); WIN(E,-3.5,1.05,4.5,6.9,frame='trim')
    BOX(U1,U1+2.2,0.2,4.2,0,0.3,mat='roof')
    SHEDU(U1-0.3,U1+2.4,0.2,4.2,3.55,3.05,over=0.15)
    for v in (0.5,3.9): s.cyl(U1+2.0,v,0.15,0.3,3.1,mat='wall',seg=10)
    BOX(U1+1.82,U1+2.18,0.2,4.2,2.85,3.12,mat='wall')
    ARCH(E,2.2,1.9,0.3,3.2,frame='trim')
    for du in (-8.5,-4.5,4.5,8.5):
        WIN(B,CU+du,1.05,1.2,3.4,frame='trim'); WIN(B,CU+du,1.05,4.5,6.9,frame='trim')
    for u,v in ((U0,V0),(U1,V0),(U0,V1),(U1,V1)):
        BOX(u-0.45,u+0.45,v-0.45,v+0.45,EAVE-0.3,8.5,mat='wall')
        BOX(u-0.58,u+0.58,v-0.58,v+0.58,8.5,8.68,mat='roof')
        BOX(u-0.4,u+0.4,v-0.4,v+0.4,8.68,8.92,mat='wall')
    BOX(CU-8.9,CU-8.1,3.1,3.9,8.0,TOTAL-0.13,mat='wall')
    BOX(CU-9.0,CU-8.0,3.0,4.0,TOTAL-0.13,TOTAL,mat='roof')
    BOX(CU+8.15,CU+8.85,-3.35,-2.65,7.9,9.15,mat='wall')
    BOX(CU+8.05,CU+8.95,-3.45,-2.55,9.15,9.28,mat='roof')
    BAND(U0,U1,V0,V1,3.85,4.1,mat='roof',off=0.09)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.4m/total 9.6m from nomination form, documented dimensions/stories and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=3,wall_color_from_stage=3))
if __name__=="__main__":
    main()
