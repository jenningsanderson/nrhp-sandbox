#!/usr/bin/env python3
"""Maxwell, Art and Frieda, Barn (83000291), SE of Buhl, Buhl, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-11).
Art and Frieda Maxwell Barn: rectangular two-story balloon-frame, flared gambrel shingled roof, nine-foot concrete foundation, 62ft long x 40ft wide x 36ft high, weathered siding with mustard-yellow paint. West facade three small fixed + three four-over-four sash + three sliding doors, three shed dormers with six-over-six sash in roof; east same with two doors. South gable pointed hay hood over sliding hay door, two fixed windows each side, four first-floor windows. North gable concrete silo centre, two windows each side. Photo from southeast.
MATCH: Chosen bbe4302d v4 score19.3 dist20.7m area224.6m2 18.6x12.1m, nearest defensible <=25m and documented 62x40ft=18.9x12.2m/230m2 fits almost exactly. Rejected smaller 77-97m2 neighbours.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u = front width at
180.0deg, v = depth, front at -v. Model 12.2x18.9m.
Individual specification; no procedural generator."""
import math, sys
from pathlib import Path
REF="83000291"; NAME='Maxwell, Art and Frieda, Barn'; GERS="bbe4302d-6700-47e9-9946-395bf594df6b"
ANG=180.0; EAVE=4.4; TOTAL=11.9; W=12.2; D=18.9
CU=0.0; CV=0.0
WALL=[0.72, 0.55, 0.28, 1]; ROOF=[0.42, 0.38, 0.34, 1]; ACCENT=[0.1, 0.14, 0.18, 1]; TEXTURE="clapboard"
ANCHOR=(-114.710947,42.59058975)
FOOTPRINTS=[
 {'gersId': 'bbe4302d-6700-47e9-9946-395bf594df6b', 'version': 4, 'outline': [[-114.710873, 42.590674], [-114.711021, 42.590673], [-114.711021, 42.590506], [-114.710873, 42.590506], [-114.710873, 42.590674]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000500000001a777f17ead5cc07b4ca4349b4b45403b71395e81ad5cc0abd0402c9b4b45403b71395e81ad5cc0bf0b5bb3954b454001a777f17ead5cc0bf0b5bb3954b454001a777f17ead5cc07b4ca4349b4b4540",-114.710947,42.59058975)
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
    F=(-D2,'u',-1); B=(D2,'u',1); E=(W2,'v',1); Wf=(-W2,'v',-1)
    WALLS(-W2,W2,-D2,D2,0,EAVE); GAMB(-W2,W2,-D2,D2,EAVE,7.6,10.9,1.6,over=0.35)
    BAND(-W2,W2,-D2,D2,0,2.75,mat='trim',off=0.08)
    for sgn in (-1,1):
        for v in (-5.5,0.0,5.5):
            u0,u1=(W2-1.9,W2+0.05) if sgn>0 else (-W2-0.05,-W2+1.9)
            WALLS(u0,u1,v-0.65,v+0.65,5.2,7.0)
            SHEDU(u0,u1,v-0.65,v+0.65,7.9,7.05,over=0.15) if sgn>0 else SHEDU(u0,u1,v-0.65,v+0.65,7.05,7.9,over=0.15)
            WIN((u1 if sgn>0 else u0,'v',sgn),v,0.85,5.5,6.85,frame='trim')
    s.cyl(0,D2+1.8,1.8,0,10.4,mat='trim',seg=16)
    LATHE(0,D2+1.8,[(1.92,10.4),(1.55,11.05),(0.85,11.55),(0.1,TOTAL)],mat='roof',seg=16)
    DOOR(F,0,2.3,5.9,8.7,frame='trim'); HOOD(F,0,2.8,8.75,depth=1.15,pointed=True)
    for u in (-4.4,-3.2,3.2,4.4): WIN(F,u,0.8,6.2,7.8,frame='trim')
    for u in (-4.5,-1.5,1.5,4.5): WIN(F,u,0.95,1.2,2.9,frame='trim',off=0.36)
    for v in (-6.0,0.0,6.0): DOOR(Wf,v,2.2,0.15,3.0,frame='trim',off=0.36)
    for v in (-3.0,3.0): DOOR(E,v,2.2,0.15,3.0,frame='trim',off=0.36)
    for face in (E,Wf):
        for v in (-8.2,-3.2,3.2):
            WIN(face,v,0.8,1.6,2.6,frame='trim',off=0.36)
        for v in (-1.6,1.6,8.2):
            WIN(face,v,0.85,1.2,2.9,frame='trim',off=0.36)
    for u in (-4.4,-2.8,2.8,4.4): WIN(B,u,0.9,1.2,2.9,frame='trim',off=0.36)
    WIN(B,0,0.9,6.2,7.8,frame='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.4m/total 11.9m from nomination form, documented dimensions/stories and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=3,wall_color_from_stage=3))
if __name__=="__main__":
    main()
