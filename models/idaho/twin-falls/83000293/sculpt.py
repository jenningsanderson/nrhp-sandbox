#!/usr/bin/env python3
"""Bowlby, T. P., Barn (83000293), NE of Buhl, Buhl, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-11).
T. P. Bowlby Barn: rectangular two-story balloon-frame gambrel, 13.5ft concrete walls, 70ft wide x 110ft long x ~45ft tall, shingled gambrel to edge of concrete walls extending 1ft above first floor, white-painted gable siding/bargeboards/eaves. South facade 12 six-light casements + sliding-door entrance; north same plus extra sliding door. West gable two windows near apex, four first-floor, centre sliding door plus two at corners; east gable five first-floor windows, sliding door southeast corner. Molded filigreed ventilator tops roof. Photo from southwest.
MATCH: Chosen c6371020 v4 score90 point-in-footprint area806.6m2 35.6x22.7m vs documented 33.5x21.3m/715m2, close incl eaves.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u = front width at
-90.5deg, v = depth, front at -v. Model 21.3x33.5m.
Individual specification; no procedural generator."""
import math, sys
from pathlib import Path
REF="83000293"; NAME='Bowlby, T. P., Barn'; GERS="c6371020-e2de-4845-b3ab-89dcf9db8e6f"
ANG=-90.5; EAVE=4.1; TOTAL=13.72; W=21.3; D=33.5
CU=0.0; CV=0.0
WALL=[0.94, 0.92, 0.88, 1]; ROOF=[0.4, 0.37, 0.34, 1]; ACCENT=[0.1, 0.14, 0.18, 1]; TEXTURE="clapboard"
ANCHOR=(-114.70549875,42.622983)
FOOTPRINTS=[
 {'gersId': 'c6371020-e2de-4845-b3ab-89dcf9db8e6f', 'version': 4, 'outline': [[-114.705715, 42.623087], [-114.705717, 42.622882], [-114.705283, 42.622879], [-114.70528, 42.623084], [-114.705715, 42.623087]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000005000000fc523f6f2aad5cc008c89750c14f4540cdcea2772aad5cc02fa2ed98ba4f45402fdb4e5b23ad5cc0be2ec37fba4f454077a1b94e23ad5cc097546d37c14f4540fc523f6f2aad5cc008c89750c14f4540",-114.70549875,42.622983)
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
    F=(-D2,'u',-1); B=(D2,'u',1); E=(W2,'v',1); Wf=(-W2,'v',-1)
    WALLS(-W2,W2,-D2,D2,0,EAVE); GAMB(-W2,W2,-D2,D2,EAVE,8.6,12.55,2.6,over=0.45)
    BAND(-W2,W2,-D2,D2,0,EAVE,mat='trim',off=0.08)
    for face,doors,v0 in ((E,(14.8,),-15.2),(Wf,(15.6,-15.6),-13.2)):
        for i in range(12):
            WIN(face,v0+i*2.4,0.95,1.3,3.0,frame='trim',off=0.36)
        for dv in doors: DOOR(face,dv,2.6,0.15,3.5,mat='wall',frame='trim',off=0.36)
    for u in (-2.6,2.6): WIN(F,u,0.85,8.8,10.4,frame='trim')
    for u in (-8.0,-4.0,4.0,8.0): WIN(F,u,0.95,1.3,3.0,frame='trim',off=0.36)
    DOOR(F,0,2.7,0.15,3.4,mat='wall',frame='trim',off=0.36)
    for u in (-9.6,9.6): DOOR(F,u,2.0,0.15,3.2,mat='wall',frame='trim',off=0.36)
    for u in (-9.0,-5.5,-2.0,1.5,5.0): WIN(B,u,0.95,1.3,3.0,frame='trim',off=0.36)
    DOOR(B,9.0,2.4,0.15,3.4,mat='wall',frame='trim',off=0.36)
    WIN(B,0,0.9,8.8,10.4,frame='trim')
    s.cyl(0,0,0.95,12.4,13.05,mat='trim',seg=12)
    LATHE(0,0,[(1.1,13.05),(0.95,13.35),(0.5,13.58),(0.08,TOTAL)],mat='roof',seg=12)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.1m/total 14.75m from nomination form, documented dimensions/stories and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=3,wall_color_from_stage=3))
if __name__=="__main__":
    main()
