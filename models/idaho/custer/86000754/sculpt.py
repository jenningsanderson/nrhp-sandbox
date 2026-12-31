#!/usr/bin/env python3
"""Day, Ivan W., House (86000754), Boise Meridian, Stanley, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-11).
Ivan W. Day House / Doc Day Cabin ca.1936: 1.5-story peeled horizontal round timbers, square notching, concrete daub, L-plan, tar-papered gable roof with shed dormers front and rear, shed-roofed kitchen attached offset on north side, single-pane windows in continuous bands of two to four sections with wood-slab frames, large mortared stone chimney on east wall to about roof peak. Photo from south: steep front gable with four-light band, cross wing left with shed dormer, stone chimney right.
MATCH: Chosen ef7bac29 v1 dist71.6m area40.1m2 8.5x6.1m named 'Doc Day Cabin' — exact common-name identity, only candidate. Footprint smaller than L-plan house in photo, modelled within it, footprint_problem too-small.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u = front width at
75.4deg, v = depth, front at -v. Model 6.0x8.4m.
Individual specification; no procedural generator."""
import math, sys
from pathlib import Path
REF="86000754"; NAME='Day, Ivan W., House'; GERS="ef7bac29-83fe-436c-87e7-421a3188c214"
ANG=75.4; EAVE=2.9; TOTAL=5.65; W=7.6; D=8.4
CU=0.0; CV=0.0
WALL=[0.42, 0.32, 0.23, 1]; ROOF=[0.34, 0.32, 0.3, 1]; ACCENT=[0.1, 0.14, 0.18, 1]; TEXTURE="clapboard"
ANCHOR=(-114.9521254,44.26764576666667)
FOOTPRINTS=[
 {'gersId': 'ef7bac29-83fe-436c-87e7-421a3188c214', 'version': 1, 'outline': [[-114.9521334, 44.2676497], [-114.9521683, 44.2676547], [-114.9521793, 44.2676268], [-114.9520765, 44.2676075], [-114.9520695, 44.2676633], [-114.9521254, 44.2676726], [-114.9521334, 44.2676497]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000007000000799bedc0efbc5cc061246a58422246406d324f53f0bc5cc0738f5b8242224640675b7281f0bc5cc03ec450984122464092b245d2eebc5cc008556af6402246403881e9b4eebc5cc073eb7fca4222464038ac5f9fefbc5cc08484831843224640799bedc0efbc5cc061246a5842224640",-114.9521254,44.26764576666667)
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
    F=(-4.2,'u',-1); E=(3.4,'v',1); Wf=(-4.2,'v',-1); B=(3.4,'u',1)
    WALLS(-0.4,3.4,-4.2,2.8,0,EAVE); GABLE(-0.4,3.4,-4.2,2.8,EAVE,5.4,axis='v',over=0.28)
    WALLS(-4.2,-0.2,-2.6,3.4,0,2.7); GABLE(-4.2,-0.2,-2.6,3.4,2.7,4.6,axis='u',over=0.28)
    WALLS(0.6,3.2,2.8,4.6,0,2.4); SHEDV(0.6,3.2,2.8,4.6,2.95,2.5,over=0.25)
    WALLS(-3.6,-1.8,-2.55,-0.9,2.95,3.95,sides='FEW')
    SHEDV(-3.6,-1.8,-2.55,-0.9,3.95,4.28,over=0.12)
    WIN((-2.55,'u',-1),-2.7,1.25,3.12,3.82,frame='trim')
    WALLS(-3.6,-1.8,1.7,3.35,2.95,3.95,sides='BEW')
    SHEDV(-3.6,-1.8,1.7,3.35,4.28,3.95,over=0.12)
    WIN((3.35,'u',1),-2.7,1.25,3.12,3.82,frame='trim')
    for u in (0.35,1.15,1.95,2.75): WIN(F,u,0.72,1.15,2.35,frame='trim')
    for u in (1.1,1.9): WIN(F,u,0.72,3.7,4.6,frame='trim')
    for u in (-3.4,-2.5): WIN((-2.6,'u',-1),u,0.8,1.1,2.3,frame='trim')
    DOOR((-2.6,'u',-1),-1.15,0.95,0.15,2.3,frame='trim')
    for v in (-2.5,1.5): WIN(E,v,0.85,1.1,2.3,frame='trim')
    WIN(Wf,0.4,0.9,1.1,2.3,frame='trim'); WIN(B,-2.2,0.9,1.1,2.3,frame='trim')
    WIN((4.6,'u',1),1.9,1.1,1.05,2.1,frame='trim')
    DOOR((3.2,'v',1),3.7,0.9,0.15,2.15,frame='trim')
    BOX(3.32,4.02,-0.48,0.48,0,5.5,mat='trim')
    BOX(3.26,4.08,-0.54,0.54,5.5,TOTAL,mat='roof')
    BAND(-0.4,3.4,-4.2,2.8,0,0.35,mat='roof',off=0.07)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 2.9m/total 5.65m from nomination form, documented dimensions/stories and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=3,wall_color_from_stage=3))
if __name__=="__main__":
    main()
