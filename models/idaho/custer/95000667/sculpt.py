#!/usr/bin/env python3
"""Niece Brothers' Store (95000667), Ace of Diamonds St., Stanley, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-11).
1919 Niece Brothers' Store, Stanley: 1.5-story log building, boxed corners, rectangular, concrete foundation, front-gabled corrugated-metal roof, shiplap gable faces, wooden porch with 1940s shed roof across main (south) facade, 1940 1-story rear log addition inset 3ft, enclosed utility porch west. Front about 27ft wide: six one-over-one sash in triple banks flanking central double doors with transoms, porch 6.5ft deep on four log posts, sliding window in front gable. East side two windows; rear addition picture/sliding windows, red brick chimney. Photos northeast and east/rear.
MATCH: REJECTED top candidate 3c3f5e4c score39.9 named 'The Rod and Gun' — nomination says Rod and Gun Club is next door west, wrong building despite NRHP point inside it. Chosen e3a5a13d v1 score26.0 dist14.0m area205.6m2 23.2x9.7m east of it, assumptive nearest defensible <=25m on Ace of Diamonds St; 27ft front width and long store+rear-addition depth fit. footprint_problem unsure-match.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u = front width at
0.2deg, v = depth, front at -v. Model 8.4x21.5m.
Individual specification; no procedural generator."""
import math, sys
from pathlib import Path
REF="95000667"; NAME="Niece Brothers' Store"; GERS="e3a5a13d-f558-4340-a1ef-274467a1975e"
ANG=0.2; EAVE=3.6; TOTAL=7.4; W=8.4; D=21.5
CU=0.0; CV=0.0
WALL=[0.47, 0.35, 0.25, 1]; ROOF=[0.56, 0.57, 0.58, 1]; ACCENT=[0.1, 0.14, 0.18, 1]; TEXTURE="clapboard"
ANCHOR=(-114.938852075,44.2164377625)
FOOTPRINTS=[
 {'gersId': 'e3a5a13d-f558-4340-a1ef-274467a1975e', 'version': 1, 'outline': [[-114.9388028, 44.2165248], [-114.9389133, 44.2165246], [-114.938913, 44.2164539], [-114.9389023, 44.2164539], [-114.9389016, 44.2163151], [-114.9387902, 44.2163154], [-114.9387909, 44.2164572], [-114.9388025, 44.2164572], [-114.9388028, 44.2165248]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000090000002bd9565815bc5cc0f062ab15b71b4640e251cf2717bc5cc0c6e3fd13b71b464083328d2617bc5cc0bbcbeac2b41b4640e828acf916bc5cc0bbcbeac2b41b46405f8abcf616bc5cc0c4109436b01b46408ab37d2315bc5cc0824f1839b01b464013526d2615bc5cc0eb7d99deb41b4640cbb9145715bc5cc0eb7d99deb41b46402bd9565815bc5cc0f062ab15b71b4640",-114.938852075,44.2164377625)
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
    def SHEDU(u0,u1,v0,v1,h0,h1,over=0.25,mat='roof',gmat='wall'):
        Q(mat,[(u0-over,v1+over,h0),(u0-over,v0-over,h0),(u1+over,v0-over,h1),(u1+over,v1+over,h1)])
        Q(gmat,[(u0,v0,h0),(u1,v0,h1),(u1,v0,h0)]); Q(gmat,[(u1,v1,h0),(u0,v1,h0),(u0,v1,h1)])
    F=(-D2,'u',-1); E=(W2,'v',1); Wf=(-W2,'v',-1); B=(D2,'u',1)
    WALLS(-W2,W2,-D2,D2-6.5,0,EAVE); GABLE(-W2,W2,-D2,D2-6.5,EAVE,TOTAL,axis='v',over=0.32)
    WALLS(-W2+0.9,W2-0.9,D2-6.5,D2,0,3.1); GABLE(-W2+0.9,W2-0.9,D2-6.5,D2,3.1,5.2,axis='v',over=0.4)
    WALLS(-W2-1.3,-W2+0.2,-5.6,-1.4,0,2.4); SHEDU(-W2-1.3,-W2+0.2,-5.6,-1.4,2.45,2.9,over=0.15)
    BOX(-W2,W2,-D2-2.1,-D2,0,0.3,mat='roof')
    SHEDV(-W2-0.3,W2+0.3,-D2-2.1,-D2+0.2,2.8,3.28,over=0.0)
    for u in (-3.8,-1.27,1.27,3.8): s.cyl(u,-D2-1.85,0.13,0.3,2.85,mat='wall',seg=10)
    DOOR(F,0,1.7,0.15,2.6,frame='trim',transom=True)
    for u in (-3.25,-2.35,-1.45,1.45,2.35,3.25): WIN(F,u,0.82,0.95,2.75,frame='trim')
    WIN(F,0,1.5,4.6,5.9,frame='trim')
    WIN(F,0,0.07,4.6,5.9,mat='trim',off=0.14)
    for v in (-6.0,-2.0): WIN(E,v,0.95,1.1,2.6,frame='trim')
    DOOR((-W2-1.3,'v',-1),-3.5,0.95,0.15,2.3,frame='trim')
    WIN((-W2-1.3,'v',-1),-4.9,0.8,1.1,2.2,frame='trim')
    WIN(B,-1.4,1.8,1.1,2.4,frame='trim'); WIN(B,1.5,1.2,1.1,2.4,frame='trim')
    WIN((W2-0.9,'v',1),D2-3.2,0.95,1.1,2.4,frame='trim')
    WIN((-W2+0.9,'v',-1),D2-3.2,0.95,1.1,2.4,frame='trim')
    for v in (-6.0,-2.0): WIN(Wf,v,0.95,1.1,2.6,frame='trim')
    BAND(-W2,W2,-D2,D2-6.5,0,0.4,mat='roof',off=0.08)
    BOX(1.45,2.15,D2-3.35,D2-2.65,4.2,5.95,mat='wall')
    BOX(1.35,2.25,D2-3.45,D2-2.55,5.95,6.08,mat='roof')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 7.4m from nomination form, documented dimensions/stories and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=3,wall_color_from_stage=3))
if __name__=="__main__":
    main()
