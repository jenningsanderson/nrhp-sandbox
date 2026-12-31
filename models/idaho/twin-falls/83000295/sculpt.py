#!/usr/bin/env python3
"""Dau-Webbenhorst Barn (83000295), SE of Buhl, Buhl, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-11).
Dau-Wuebbenhorst Barn (nomination spelling Dau-Wuebbenhorst/Dau-Webbenhorst): rectangular two-story balloon-frame, flared gambrel tin roof, 8.5ft concrete foundation, 52ft long x 31.5ft wide x 34ft high, red wood siding. North and south facades six six-over-six sash each (south door southwest corner). West gable centre sliding door flanked by six-over-six sash, bottom-hinged hay door top with pointed hay hood; east gable same without hood/door. Two molded filigreed tin ventilators at roof ends. Photo from northwest.
MATCH: Chosen 45e488f1 v4 score20.3 dist19.7m area179.7m2 18.7x9.6m: width matches documented 31.5ft exactly, length oversize; assumptive <=25m. Rejected nearer 94.4/34.8m2 fragments too small for 52x31.5ft barn. footprint_problem unsure-match.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u = front width at
90.0deg, v = depth, front at -v. Model 9.6x15.8m.
Individual specification; no procedural generator."""
import math, sys
from pathlib import Path
REF="83000295"; NAME='Dau-Webbenhorst Barn'; GERS="45e488f1-d8e0-4510-86d9-eaa3c00d505f"
ANG=90.0; EAVE=4.3; TOTAL=11.45; W=9.6; D=15.8
CU=0.0; CV=0.0
WALL=[0.62, 0.28, 0.22, 1]; ROOF=[0.58, 0.57, 0.55, 1]; ACCENT=[0.1, 0.14, 0.18, 1]; TEXTURE="clapboard"
ANCHOR=(-114.740193,42.5780225)
FOOTPRINTS=[
 {'gersId': '45e488f1-d8e0-4510-86d9-eaa3c00d505f', 'version': 4, 'outline': [[-114.740307, 42.577979], [-114.740079, 42.577979], [-114.740079, 42.578066], [-114.740307, 42.578066], [-114.740307, 42.577979]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000005000000fe7f9c3061af5cc02c634337fb494540355d4f745daf5cc02c634337fb494540355d4f745daf5cc0fb761211fe494540fe7f9c3061af5cc0fb761211fe494540fe7f9c3061af5cc02c634337fb494540",-114.740193,42.5780225)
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
    WALLS(-W2,W2,-D2,D2,0,EAVE); GAMB(-W2,W2,-D2,D2,EAVE,7.2,10.35,1.35,over=0.35)
    BAND(-W2,W2,-D2,D2,0,2.6,mat='trim',off=0.08)
    DOOR(F,0,2.3,0.15,3.1,frame='trim',off=0.36)
    for u in (-3.3,3.3): WIN(F,u,0.95,1.3,3.0,frame='trim',off=0.36)
    DOOR(F,0,1.8,5.9,8.2,frame='trim'); HOOD(F,0,2.3,8.25,depth=1.1,pointed=True)
    for face in (E,Wf):
        for i in range(6):
            v=-D2+1.9+i*2.45
            if face is E and i==0: continue
            WIN(face,v,0.9,1.3,3.0,frame='trim',off=0.36)
    DOOR(E,-D2+1.4,1.6,0.15,2.9,frame='trim',off=0.36)
    for u in (-3.3,3.3): WIN(B,u,0.95,1.3,3.0,frame='trim',off=0.36)
    WIN(B,0,0.95,1.3,3.0,frame='trim',off=0.36)
    WIN(B,0,0.95,5.9,7.9,frame='trim')
    for v in (-D2+2.2,D2-2.2):
        s.cyl(0,v,0.62,10.2,10.95,mat='trim',seg=12)
        LATHE(0,v,[(0.78,10.95),(0.68,11.2),(0.36,11.38),(0.07,TOTAL)],mat='roof',seg=12)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.3m/total 11.9m from nomination form, documented dimensions/stories and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=3,wall_color_from_stage=3))
if __name__=="__main__":
    main()
