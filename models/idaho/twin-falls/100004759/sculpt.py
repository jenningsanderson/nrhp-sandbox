#!/usr/bin/env python3
"""Rogerson School (100004759), 2291 East 1510 North, Rogerson, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-11).
1914 Rogerson School: one-story Craftsman, 48ft E-W x 46ft N-S, cross-gable: primary gable E-W at back 2/3 (classrooms), smaller gable projecting north with primary entrance, concrete foundation, narrow clapboard, corner boards, stained shingles in gable ends above belt courses, deep eaves, knee-brace brackets, notched bargeboards. Cupola straddling ridge toward north: clapboard base, louvred top, pyramid roof; brick chimney west of ridge behind cupola. Front: offset double door, 20-light window above, three six-over-one + pair nine-over-one east, single nine-over-one west shed extension, 8ft shed-roofed front extensions stepped back 2ft. East/west banks of six fixed windows with nine-light hoppers; rear blank. Photos embedded in Text PDF (Photos PDF is placeholder PNG); front photo viewed.
MATCH: Chosen 4818adbc v4 score90 point-in-footprint area265.7m2 16.8x15.8m at 2291 E 1510 N; documented 48x46ft=14.6x14.0m modelled inside footprint incl eaves.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u = front width at
1.1deg, v = depth, front at -v. Model 14.6x14.0m.
Individual specification; no procedural generator."""
import math, sys
from pathlib import Path
REF="100004759"; NAME='Rogerson School'; GERS="4818adbc-6ae0-4b98-8ffa-9a0e74228449"
ANG=1.1; EAVE=4.0; TOTAL=8.7; W=14.6; D=14.0
CU=0.0; CV=0.0
WALL=[0.94, 0.92, 0.88, 1]; ROOF=[0.38, 0.36, 0.34, 1]; ACCENT=[0.1, 0.14, 0.18, 1]; TEXTURE="clapboard"
ANCHOR=(-114.595765,42.2164958)
FOOTPRINTS=[
 {'gersId': '4818adbc-6ae0-4b98-8ffa-9a0e74228449', 'version': 4, 'outline': [[-114.595865, 42.2164228], [-114.5956612, 42.2164258], [-114.595665, 42.2165688], [-114.5958688, 42.2165658], [-114.595865, 42.2164228]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000500000030f5f3a622a65cc0eb0d08beb31b4540c05f27501fa65cc05d8132d7b31b4540cc9717601fa65cc0bfaac486b81b45403c2de4b622a65cc04e379a6db81b454030f5f3a622a65cc0eb0d08beb31b4540",-114.595765,42.2164958)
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
    def STEPS(face,c,w,top,n,mat='roof'):
        fixed,ax,sgn=face
        for i in range(n):
            hh=top*(n-i)/n; off=0.18+i*0.3
            if ax=='u': BOX(c-w/2,c+w/2,fixed+sgn*off-0.16,fixed+sgn*off+0.16,0,hh,mat=mat)
            else: BOX(fixed+sgn*off-0.16,fixed+sgn*off+0.16,c-w/2,c+w/2,0,hh,mat=mat)
    F=(-D2,'u',-1); B=(D2,'u',1); E=(W2,'v',1); Wf=(-W2,'v',-1)
    WALLS(-W2,W2,-D2+4.8,D2,0,EAVE)
    GABLE(-W2,W2,-D2+4.8,D2,EAVE,6.6,axis='u',over=0.5,gmat='roof')
    WALLS(-4.6,4.6,-D2,-D2+5.6,0,EAVE)
    GABLE(-4.6,4.6,-D2,-D2+5.6,EAVE,6.4,axis='v',over=0.5,gmat='roof')
    WALLS(-W2,-4.6,-D2+0.6,-D2+5.6,0,3.3); WALLS(4.6,W2,-D2+0.6,-D2+5.6,0,3.3)
    SHEDV(-W2,-4.6,-D2+0.6,-D2+5.6,3.2,4.05,over=0.35)
    SHEDV(4.6,W2,-D2+0.6,-D2+5.6,3.2,4.05,over=0.35)
    BAND(-4.6,4.6,-D2,-D2+5.6,3.72,EAVE,mat='roof',off=0.11)
    BAND(-W2,W2,-D2+4.8,D2,3.72,EAVE,mat='roof',off=0.11)
    for du in (-0.5,0.0,0.5): WIN(F,-3.4+du,0.07,2.95,3.95,mat='trim',off=0.14)
    WIN(F,-3.4,1.5,3.42,3.5,mat='trim',off=0.14)
    BOX(-1.15,1.15,-D2+2.25,-D2+4.55,6.1,7.05,mat='wall')
    BOX(-0.98,0.98,-D2+2.42,-D2+4.38,7.05,7.85,mat='accent')
    for du,dv in ((-1.0,2.4),(-1.0,4.4),(1.0,2.4),(1.0,4.4)):
        BOX(du-0.09,du+0.09,-D2+dv-0.09,-D2+dv+0.09,7.05,7.85,mat='wall')
    s.pyramid(0,-D2+3.4,1.5,1.5,7.85,TOTAL)
    BOX(-2.25,-1.55,-D2+5.0,-D2+5.7,6.0,7.75,mat='roof')
    BOX(-2.35,-1.45,-D2+4.9,-D2+5.8,7.75,7.88,mat='wall')
    DOOR(F,-3.4,1.7,0.15,2.7,frame='trim'); WIN(F,-3.4,1.5,2.95,3.95,frame='trim')
    for u in (-1.6,-0.6,0.4): WIN(F,u,0.82,1.15,2.85,frame='trim')
    WIN(F,-0.6,2.7,2.95,3.3,frame='trim')
    for u in (1.8,2.9): WIN(F,u,0.82,1.15,2.85,frame='trim')
    WIN(F,2.35,1.9,2.95,3.3,frame='trim')
    WIN((-D2+0.6,'u',-1),-5.95,0.9,1.15,2.85,frame='trim')
    for face in (E,Wf):
        for v in (-0.5,0.7,1.9,3.1,4.3,5.5):
            WIN(face,v,0.85,1.25,3.0,frame='trim'); WIN(face,v,0.85,3.08,3.62,frame='trim')
    for v in (-5.8,-4.6,-3.4): WIN(E,v,0.82,1.15,2.85,frame='trim')
    for u in (-4.35,0.0,4.35): BOX(u-0.1,u+0.1,-D2-0.55,-D2,3.55,EAVE,mat='wall')
    for v in (-1.95,5.85):
        BOX(W2,W2+0.55,v-0.1,v+0.1,3.55,EAVE,mat='wall')
        BOX(-W2-0.55,-W2,v-0.1,v+0.1,3.55,EAVE,mat='wall')
    BAND(-W2,W2,-D2+4.8,D2,0,0.45,mat='roof',off=0.08)
    STEPS(F,-3.4,2.0,0.4,3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.0m/total 8.7m from nomination form, documented dimensions/stories and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=3,wall_color_from_stage=3))
if __name__=="__main__":
    main()
