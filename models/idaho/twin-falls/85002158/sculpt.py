#!/usr/bin/env python3
"""Hotel Buhl (85002158), 1004 Main St., Buhl, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-11).
Hotel Buhl, 1004 Main: three-story commercial, continuous streetscape, front wall two three-bay sections each central double-hung sash flanked by pairs, brick masonry/reinforced concrete, brick veneer with decorative stretcher panel designs, orange hollow-tile side walls, eight-over-one sash, concrete lintels continuous across third story, L-shaped plan, storefronts below (two north, one large south), canopy. Property also 1-story lava-rock jail ruin (contributory) and post-WWII cold storage (noncontributory). Photo from south.
MATCH: Same merged GERS 0cfe1be4 v2 score90 area2078.7m2 as IOOF 84000482 — duplicate GERS for adjacent Main St buildings; modelled brick hotel inset at SW end by address order, footprint_problem one-of-several. Parent must group shared GERS in index. Jail ruin not in footprint, not modelled.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u = front width at
45.6deg, v = depth, front at -v. Model 16.5x28.0m.
Individual specification; no procedural generator."""
import math, sys
from pathlib import Path
REF="85002158"; NAME='Hotel Buhl'; GERS="0cfe1be4-704b-4c57-9de4-2e883880ca77"
ANG=45.6; EAVE=10.6; TOTAL=11.1; W=16.5; D=28.0
CU=-13.0; CV=-2.0
WALL=[0.58, 0.36, 0.29, 1]; ROOF=[0.68, 0.42, 0.28, 1]; ACCENT=[0.1, 0.14, 0.18, 1]; TEXTURE="brick"
ANCHOR=(-114.76053798000001,42.59881299)
FOOTPRINTS=[
 {'gersId': '0cfe1be4-704b-4c57-9de4-2e883880ca77', 'version': 2, 'outline': [[-114.7603504, 42.5988643], [-114.7605521, 42.5990088], [-114.760661, 42.5989264], [-114.7604882, 42.5988026], [-114.7605591, 42.598749], [-114.7607384, 42.5988774], [-114.7610134, 42.5986692], [-114.760674, 42.5984262], [-114.760106, 42.598856], [-114.7602372, 42.59895], [-114.7603504, 42.5988643]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000b0000000860b994a9b05cc0f89edb95a74c4540dd19b7e2acb05cc013020352ac4c4540ee9579abaeb05cc0035bca9ea94c45409cffb2d6abb05cc040e14790a54c4540364b1300adb05cc0a0c1a6cea34c4540ed331df0afb05cc021a8bf03a84c454056348c71b4b05cc0ae8f3d31a14c4540b83a00e2aeb05cc0e708cf3a994c454093dfa293a5b05cc0b6813b50a74c4540f8ccedb9a7b05cc038f8c264aa4c45400860b994a9b05cc0f89edb95a74c4540",-114.76053798000001,42.59881299)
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
    def CAP(u0,u1,v0,v1,h,mat='roof'):
        Q(mat,[(u0,v0,h),(u1,v0,h),(u1,v1,h),(u0,v1,h)])
    def SHEDV(u0,u1,v0,v1,h0,h1,over=0.25,mat='roof',gmat='wall'):
        Q(mat,[(u0-over,v0-over,h0),(u1+over,v0-over,h0),(u1+over,v1+over,h1),(u0-over,v1+over,h1)])
        Q(gmat,[(u0,v0,h0),(u0,v1,h1),(u0,v1,h0)]); Q(gmat,[(u1,v1,h0),(u1,v0,h0),(u1,v1,h1)])
    U0,U1,V0,V1=CU-W2,CU+W2,CV-D2,CV+D2
    F=(V0,'u',-1); B=(V1,'u',1); E=(U1,'v',1); Wf=(U0,'v',-1)
    WALLS(U0,U1,V0,CV+6.0,0,EAVE); CAP(U0+0.35,U1-0.35,V0+0.35,CV+5.65,EAVE+0.05,mat='accent')
    BAND(U0,U1,V0,CV+6.0,EAVE,TOTAL,mat='wall',off=0.08)
    WALLS(CU+2.0,U1,CV+6.0,V1,0,7.2); CAP(CU+2.35,U1-0.35,CV+6.35,V1-0.35,7.25,mat='accent')
    BAND(CU+2.0,U1,CV+6.0,V1,7.2,7.55,mat='wall',off=0.08)
    WIN(E,CV-4.0,19.0,0,10.55,mat='roof',off=0.04)
    WIN(Wf,CV-4.0,19.0,0,10.55,mat='roof',off=0.04)
    for du in (-6.6,-4.2,-1.8,1.8,4.2,6.6):
        WIN(F,CU+du,1.05,4.5,7.1,frame='trim'); WIN(F,CU+du,1.05,7.9,10.15,frame='trim')
        WIN(F,CU+du,0.07,4.5,7.1,mat='trim',off=0.14)
        WIN(F,CU+du,0.07,7.9,10.15,mat='trim',off=0.14)
        WIN(F,CU+du,1.35,7.18,7.78,mat='roof',off=0.05)
        WIN(F,CU+du,1.45,7.12,7.3,mat='trim',off=0.12)
        WIN(F,CU+du,1.45,10.17,10.35,mat='trim',off=0.12)
    WIN(F,CU,W-0.6,10.18,10.42,mat='roof',off=0.09)
    BAND(U0,U1,V0,CV+6.0,3.7,4.05,mat='roof',off=0.11)
    for du in (-5.4,0.0,5.4): WIN(F,CU+du,3.6,0.35,3.4,frame='trim')
    DOOR(F,CU,1.7,0.15,3.3,frame='trim')
    SHEDV(U0+0.3,U1-0.3,V0-1.7,V0+0.2,3.45,3.88,over=0.1,mat='roof',gmat='roof')
    for du in (-7.5,-2.5,2.5,7.5): s.cyl(CU+du,V0-1.55,0.05,0,3.5,mat='accent',seg=6)
    for v in (V0+4,V0+9,V0+14):
        WIN(E,v,1.1,4.5,7.1,frame='wall',off=0.12); WIN(E,v,1.1,7.9,10.15,frame='wall',off=0.12)
        WIN(Wf,v,1.1,4.5,7.1,frame='wall',off=0.12); WIN(Wf,v,1.1,7.9,10.15,frame='wall',off=0.12)
    for v in (CV+9.5,CV+12.5):
        WIN(E,v,1.1,1.2,3.4,frame='trim'); WIN(E,v,1.1,4.3,6.6,frame='trim')
    for du in (4.0,6.2): WIN(B,CU+du,1.1,1.2,3.4,frame='trim'); WIN(B,CU+du,1.1,4.3,6.6,frame='trim')
    DOOR(B,CU+5.1,1.4,0.15,3.1,frame='trim')
    for du in (-6.6,-4.2,-1.8):
        WIN((CV+6.0,'u',1),CU+du,1.05,4.5,7.1,frame='trim')
        WIN((CV+6.0,'u',1),CU+du,1.05,7.9,10.15,frame='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 10.6m/total 11.1m from nomination form, documented dimensions/stories and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=3,wall_color_from_stage=3))
if __name__=="__main__":
    main()
