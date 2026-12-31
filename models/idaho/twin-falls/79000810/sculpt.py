#!/usr/bin/env python3
"""Stricker Store and Farm (79000810), N of Rock Creek, Twin Falls, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-11).
Stricker Store and Farm: five significant structures 1865 log store to early-20th frame barn. Store: small rectangular hewn-log, log-lap corners, doors front/rear centre, horizontal casements sidewalls (two west, one east), shed-roofed porch added, original pole-supported sod roof under modern protective canopy. Also storage cellar north, log animal shelter south, frame barn east, 1.5-story ell farmhouse. Photos: store from southeast, farmhouse, barn.
MATCH: Chosen bad7adf5 v4 score64.6 dist5.4m area57.1m2 8.7x6.6m polygon-overlap 1.00, nearest in nominated polygon; modelled store only (matched building), other four structures on other footprints, footprint_problem one-of-several. Rejected f4e35830 176m2 (farmhouse/barn scale) for store script.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u = front width at
177.8deg, v = depth, front at -v. Model 8.2x6.1m.
Individual specification; no procedural generator."""
import math, sys
from pathlib import Path
REF="79000810"; NAME='Stricker Store and Farm'; GERS="bad7adf5-f065-41c9-a44f-63f3502e8af0"
ANG=177.8; EAVE=2.6; TOTAL=3.9; W=8.2; D=6.1
CU=0.0; CV=0.0
WALL=[0.46, 0.37, 0.27, 1]; ROOF=[0.55, 0.5, 0.42, 1]; ACCENT=[0.1, 0.14, 0.18, 1]; TEXTURE="clapboard"
ANCHOR=(-114.32193025,42.459239249999996)
FOOTPRINTS=[
 {'gersId': 'bad7adf5-f065-41c9-a44f-63f3502e8af0', 'version': 4, 'outline': [[-114.321876, 42.459267], [-114.321981, 42.459271], [-114.321985, 42.459211], [-114.321879, 42.459208], [-114.321876, 42.459267]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000050000008257cb9d99945cc0e690d442c93a4540bc3b32569b945cc028806264c93a45405d33f9669b945cc0537b116dc73a45403a9160aa99945cc0e107e753c73a45408257cb9d99945cc0e690d442c93a4540",-114.32193025,42.459239249999996)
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
    WALLS(-W2,W2,-D2,D2,0,EAVE); GABLE(-W2,W2,-D2,D2,EAVE,3.25,axis='u',over=0.25,mat='trim')
    Q('roof',[(-W2-0.25,-D2-1.55,3.42),(W2+0.25,-D2-1.55,3.42),(W2+0.25,0.2,TOTAL),(-W2-0.25,0.2,TOTAL)])
    Q('roof',[(W2+0.25,D2+0.3,3.42),(-W2-0.25,D2+0.3,3.42),(-W2-0.25,0.2,TOTAL),(W2+0.25,0.2,TOTAL)])
    for u,v in ((-W2-0.12,-D2-1.4),(W2+0.12,-D2-1.4),(-W2-0.12,D2+0.18),(W2+0.12,D2+0.18)):
        s.cyl(u,v,0.09,0,3.46,mat='wall',seg=10)
    BOX(-3.2,3.2,-D2-1.9,-D2,0,0.25,mat='roof')
    SHEDV(-3.2,3.2,-D2-1.9,-D2+0.2,2.18,2.55,over=0.15)
    for u in (-3.0,3.0): s.cyl(u,-D2-1.7,0.09,0.25,2.22,mat='wall',seg=10)
    DOOR(F,0,1.0,0.15,2.25,frame='trim'); DOOR(B,0,1.0,0.15,2.25,frame='trim')
    for v in (-1.4,1.4): WIN(Wf,v,1.25,1.25,2.05,frame='trim')
    WIN(E,0,1.25,1.25,2.05,frame='trim')
    BAND(-W2,W2,-D2,D2,0,0.3,mat='roof',off=0.07)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 2.6m/total 3.9m from nomination form, documented dimensions/stories and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=3,wall_color_from_stage=3))
if __name__=="__main__":
    main()
