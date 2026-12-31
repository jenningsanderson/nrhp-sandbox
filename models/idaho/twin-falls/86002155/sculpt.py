#!/usr/bin/env python3
"""Twin Falls Bank and Trust Company Building (86002155), 102 Main Ave. S, Twin Falls, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-11).
Twin Falls Bank and Trust, 102 Main Ave S: two-story, original 1909-10 steel/Bedford-stone ashlar section three bays Main, five bays Shoshone, two-bay 1956 SE addition repeating fenestration, 1978 concrete/glass addition perceived separate; all flat roofs. Classical detailing: Doric columns/denticulated entablatures over entrances, denticulated cornice with carved medallion frieze, outset belt course, deep reveals, lower rusticated/upper flush stone, 1917 corner clock below belt course, large fixed first-floor panes with transoms, Chicago windows second Main, single one-over-one second Shoshone. Photos from north/corner.
MATCH: Chosen 8ff07ad5 v1 score30.6 dist9.4m area877.0m2 38.0x23.2m, nearest defensible <=25m at Main/Shoshone; near-duplicate 2b0ebe70 849.8m2 rejected as same building variant. Footprint includes 1978 glass addition; modelled original+1956 stone inset, footprint_problem too-big. Beige stone baseColor.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u = front width at
45.1deg, v = depth, front at -v. Model 27.0x19.0m.
Individual specification; no procedural generator."""
import math, sys
from pathlib import Path
REF="86002155"; NAME='Twin Falls Bank and Trust Company Building'; GERS="8ff07ad5-6902-4108-8c79-2a0bfa0a2d95"
ANG=45.1; EAVE=8.4; TOTAL=8.9; W=15.0; D=22.0
CU=0.0; CV=0.0
WALL=[0.84, 0.8, 0.72, 1]; ROOF=[0.58, 0.55, 0.5, 1]; ACCENT=[0.1, 0.14, 0.18, 1]; TEXTURE="ashlar"
ANCHOR=(-114.470114875,42.55544835)
FOOTPRINTS=[
 {'gersId': '8ff07ad5-6902-4108-8c79-2a0bfa0a2d95', 'version': 1, 'outline': [[-114.4703785, 42.5554008], [-114.4701768, 42.5552537], [-114.4698512, 42.5554959], [-114.470053, 42.555643], [-114.4703785, 42.5554008]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000005000000758f6cae1a9e5cc00c16985f17474540a1d56e60179e5cc0d33da18d12474540207fc40a129e5cc0f2c7597d1a474540bf982d59159e5cc02ca0504f1f474540758f6cae1a9e5cc00c16985f17474540",-114.470114875,42.55544835)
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
    def CAP(u0,u1,v0,v1,h,mat='roof'):
        Q(mat,[(u0,v0,h),(u1,v0,h),(u1,v1,h),(u0,v1,h)])
    F=(-D2,'u',-1); B=(D2,'u',1); E=(W2,'v',1); Wf=(-W2,'v',-1)
    WALLS(-W2,W2,-D2,D2,0,EAVE); CAP(-W2+0.35,W2-0.35,-D2+0.35,D2-0.35,EAVE+0.05,mat='accent')
    WIN(F,0,W-0.4,0,4.15,mat='roof',off=0.035)
    WIN(E,0,D-0.4,0,4.15,mat='roof',off=0.035)
    BAND(-W2,W2,-D2,D2,4.15,4.6,mat='wall',off=0.16)
    BAND(-W2,W2,-D2,D2,7.9,8.55,mat='wall',off=0.2)
    BAND(-W2,W2,-D2,D2,8.55,TOTAL,mat='roof',off=0.12)
    for i in range(25):
        u=-W2+0.35+i*(W-0.7)/24; BOX(u-0.09,u+0.09,-D2-0.22,-D2,7.62,7.9,mat='wall')
    for i in range(37):
        v=-D2+0.35+i*(D-0.7)/36; BOX(W2,W2+0.22,v-0.09,v+0.09,7.62,7.9,mat='wall')
    for u in (-4.5,0.0,4.5):
        WIN(F,u,3.0,0.7,3.7,frame='wall',off=0.1); WIN(F,u,2.6,4.9,7.5,frame='trim')
        DISC(F,u,0.45,8.22,mat='roof',off=0.23)
    for i in range(7):
        v=-8.25+i*2.75
        WIN(E,v,2.0,0.7,3.7,frame='wall',off=0.1); WIN(E,v,1.25,4.9,7.5,frame='trim')
        DISC(E,v,0.45,8.22,mat='roof',off=0.23)
    BOX(W2-0.18,W2+0.18,5.32,5.68,0,EAVE,mat='wall')
    DOOR(F,4.5,1.9,0.15,3.5,frame='wall',off=0.12)
    DOOR(E,-8.25,1.9,0.15,3.5,frame='wall',off=0.12)
    BOX(3.2,5.8,-D2-0.55,-D2,3.6,3.95,mat='wall')
    BOX(W2,W2+0.55,-9.55,-6.95,3.6,3.95,mat='wall')
    for u in (3.45,5.55):
        s.cyl(u,-D2-0.42,0.22,0,3.35,mat='wall',seg=12)
        BOX(u-0.3,u+0.3,-D2-0.72,-D2-0.12,3.35,3.6,mat='wall')
    for v in (-9.3,-7.2):
        s.cyl(W2+0.42,v,0.22,0,3.35,mat='wall',seg=12)
        BOX(W2+0.12,W2+0.72,v-0.3,v+0.3,3.35,3.6,mat='wall')
    BOX(W2-0.25,W2+0.55,-D2-0.55,-D2+0.25,3.35,4.55,mat='wall')
    DISC((-D2-0.55,'u',-1),W2+0.15,1.15,3.95,mat='trim',frame='trim')
    WIN((-D2-0.55,'u',-1),W2+0.15,0.07,3.95,4.42,mat='accent',off=0.16)
    WIN((-D2-0.55,'u',-1),W2+0.32,0.4,3.92,3.99,mat='accent',off=0.16)
    DISC((W2+0.55,'v',1),-D2-0.15,1.15,3.95,mat='trim',frame='trim')
    for u in (-5.5,-1.8,1.8,5.5):
        WIN(B,u,1.6,0.9,3.5,frame='trim'); WIN(B,u,1.2,4.9,7.5,frame='trim')
    for v in (-8.0,-4.0,0.0,4.0,8.0):
        WIN(Wf,v,1.6,0.9,3.5,frame='trim'); WIN(Wf,v,1.2,4.9,7.5,frame='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.4m/total 8.9m from nomination form, documented dimensions/stories and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=3,wall_color_from_stage=3))
if __name__=="__main__":
    main()
