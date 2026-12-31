#!/usr/bin/env python3
"""McCollum, Robert, House (82000386), 708 E. Shoshone St., Twin Falls, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-11).
Robert McCollum House, 708 E Shoshone: one-story wood-frame Western Stick bungalow, multi-gabled cedar-shingle roof extending beyond walls, double bargeboard, exposed slatted rafters/purlins, low gables on double knee braces, quadrupled porch posts on brick piers, stucco gable ends, redwood siding, sculptured-rafter arbor one side, living-room picture windows flanked by twelve-light double-hung sashes, multi-light front door. Photo from west: cross gables, deep porch.
MATCH: Chosen 5ca6541c v4 score90 point-in-footprint area249.1m2 19.3x13.0m. Rejected merged 72bf1752 1717m2.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u = front width at
134.9deg, v = depth, front at -v. Model 17.5x11.5m.
Individual specification; no procedural generator."""
import math, sys
from pathlib import Path
REF="82000386"; NAME='McCollum, Robert, House'; GERS="5ca6541c-b987-4289-bce3-46c800efbb62"
ANG=134.9; EAVE=3.3; TOTAL=5.5; W=17.5; D=11.5
CU=0.0; CV=0.0
WALL=[0.55, 0.38, 0.28, 1]; ROOF=[0.42, 0.34, 0.28, 1]; ACCENT=[0.1, 0.14, 0.18, 1]; TEXTURE="clapboard"
ANCHOR=(-114.464072575,42.559938125)
FOOTPRINTS=[
 {'gersId': '5ca6541c-b987-4289-bce3-46c800efbb62', 'version': 4, 'outline': [[-114.4640985, 42.5600407], [-114.4642116, 42.5599584], [-114.4640467, 42.5598355], [-114.4639335, 42.5599179], [-114.4640985, 42.5600407]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000005000000dae731cab39d5cc0e876e569af474540201b92a4b59d5cc06c8f83b7ac4745404514eef0b29d5cc0e5d18db0a847454034812216b19d5cc0f678c663ab474540dae731cab39d5cc0e876e569af474540",-114.464072575,42.559938125)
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
    F=(-D2,'u',-1); B=(D2,'u',1); E=(W2,'v',1); Wf=(-W2,'v',-1)
    WALLS(-W2,W2,-D2,D2,0,EAVE)
    GABLE(-W2,W2,-D2,D2,EAVE,TOTAL,axis='u',over=0.42,gmat='trim')
    WALLS(-7.0,-1.4,-D2-0.4,-D2+4.8,0,EAVE)
    GABLE(-7.0,-1.4,-D2-0.4,-D2+4.8,EAVE,4.65,axis='v',over=0.42,gmat='trim')
    BOX(0.2,W2,-D2-2.3,-D2,0,0.5,mat='roof')
    SHEDV(0.2,W2,-D2-2.5,-D2+0.3,2.95,3.55,over=0.3)
    for u in (1.2,4.8,8.3):
        BOX(u-0.52,u+0.52,-D2-2.52,-D2-1.48,0,0.9,mat='roof')
        for du,dv in ((-0.16,-0.16),(-0.16,0.16),(0.16,-0.16),(0.16,0.16)):
            s.cyl(u+du,-D2-2.0+dv,0.11,0.9,3.0,mat='wall',seg=10)
    DOOR(F,1.8,1.15,0.5,2.8,frame='trim',transom=True)
    WIN(F,5.8,2.4,1.0,2.8,frame='trim')
    for du in (-0.6,0.0,0.6): WIN(F,5.8+du,0.07,1.0,2.8,mat='trim',off=0.14)
    WIN(F,5.8,2.4,1.86,1.94,mat='trim',off=0.14)
    Q('trim',[(-7.35,-D2-0.62,3.2),(-4.2,-D2-0.62,4.78),(-4.2,-D2-0.62,4.5),(-7.35,-D2-0.62,2.92)])
    Q('trim',[(-4.2,-D2-0.62,4.78),(-1.05,-D2-0.62,3.2),(-1.05,-D2-0.62,2.92),(-4.2,-D2-0.62,4.5)])
    for u in (-6.9,-1.5):
        Q('wall',[(u,-D2-0.55,2.35),(u+0.55,-D2-0.55,3.28),(u+0.28,-D2-0.55,3.28),(u,-D2-0.55,2.62)])
    for u in (3.85,7.75): WIN(F,u,0.85,1.05,2.8,frame='trim')
    for u in (-5.8,-3.2): WIN((-D2-0.4,'u',-1),u,1.0,1.05,2.8,frame='trim')
    WIN((-D2-0.4,'u',-1),-4.5,0.85,3.7,4.45,frame='trim')
    for face in (E,Wf):
        for v in (-2.8,2.6): WIN(face,v,1.0,1.05,2.8,frame='trim')
    for u in (-6.0,-2.0,2.0,6.0): WIN(B,u,1.0,1.05,2.8,frame='trim')
    for i in range(11):
        u=-W2+0.8+i*(W-1.6)/10; BOX(u-0.09,u+0.09,-D2-0.62,-D2,2.92,EAVE,mat='wall')
    for u in (-7.6,-1.8,8.4): BOX(u-0.11,u+0.11,-D2-0.7,-D2-0.1,2.75,EAVE,mat='wall')
    for v in (-2.0,0.0,2.0): s.cyl(W2+1.25,v,0.09,0,2.6,mat='wall',seg=10)
    for v in (-2.2,0.0,2.2): BOX(W2,W2+1.5,v-0.09,v+0.09,2.6,2.78,mat='wall')
    BOX(-8.15,-7.4,3.0,3.75,4.0,5.37,mat='roof')
    BOX(-8.25,-7.3,2.9,3.85,5.37,5.5,mat='wall')
    BAND(-W2,W2,-D2,D2,0,0.45,mat='roof',off=0.08)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.3m/total 5.5m from nomination form, documented dimensions/stories and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=3,wall_color_from_stage=3))
if __name__=="__main__":
    main()
