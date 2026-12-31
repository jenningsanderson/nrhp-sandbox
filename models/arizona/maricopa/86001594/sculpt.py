#!/usr/bin/env python3
"""Wickenburg High School Gymnasium (86001594), 252 S. Tegner, Wickenburg.
Evidence: Text not digitized; Photos form read: Wickenburg HS Gymnasium 1934-35 Moderne, 2-story 110x60ft cast concrete painted, bow-truss roof built-up sheathing, parapet with piers extending above eave, steel 6-lite windows, central and side entries, 2 large round recessed medallions on west facade, stage along north, shed addition east.
MATCH: Shared point with HS+Annex; tall 872m2 candidate (h7.8m) assigned to gym by height/size vs documented 33.5x18.3m, annex/school candidate separate. identity_held (shared point). Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 48.4deg from east, v perpendicular; ranges/openings explicit below.
No procedural generator; individual specification from evidence above."""
import math, sys
from pathlib import Path
REF="86001594"; NAME='Wickenburg High School Gymnasium'; GERS="3a7e954c-ba5c-4107-aaf6-bf016adae967"
ANG=48.4; EAVE=7.6; TOTAL=9.4
WALL=[0.84, 0.78, 0.68, 1]; ROOF=[0.78, 0.74, 0.66, 1]; ACCENT=[0.09, 0.12, 0.16, 1]; TEXTURE="stucco"
ANCHOR=(-112.72748202,33.967372499999996)
FOOTPRINTS=[
 {'gersId': '3a7e954c-ba5c-4107-aaf6-bf016adae967', 'version': 2, 'outline': [[-112.7272879, 33.9674078], [-112.7275039, 33.9675657], [-112.7277444, 33.9673395], [-112.7275374, 33.9671881], [-112.7273365, 33.9673614], [-112.7272879, 33.9674078]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000006000000b2518ce28b2e5cc09972cf04d4fb4040998d846c8f2e5cc09d1d5f31d9fb404038763f5d932e5cc08350dec7d1fb40407be706f98f2e5cc04a4ad5d1ccfb4040fa2b64ae8c2e5cc0d634947fd2fb4040b2518ce28b2e5cc09972cf04d4fb4040',-112.72748202,33.967372499999996)
T,_th=uv_transform(ANG)
s=None
R=(-18.0,14.0,-8.0,10.0)

def P3(u,v,h): return [T(u,v)[0],h,-T(u,v)[1]]
def quad(mat,pts):
    # panelized bilinear quad, panels ~1.6m (no fan/bowtie shards)
    import math as _m
    nu=max(1,int(_m.ceil(max(_m.dist(pts[0],pts[1]),_m.dist(pts[3],pts[2]))/1.6)))
    nv=max(1,int(_m.ceil(max(_m.dist(pts[1],pts[2]),_m.dist(pts[0],pts[3]))/1.6)))
    def mix(i,j):
        a,b=i/nu,j/nv
        return [pts[0][k]*(1-a)*(1-b)+pts[1][k]*a*(1-b)+pts[2][k]*a*b+pts[3][k]*(1-a)*b for k in range(3)]
    for i in range(nu):
        for j in range(nv):
            s.B.g.quad(mat,mix(i,j),mix(i+1,j),mix(i+1,j+1),mix(i,j+1),u=2,v=1)
def tri(mat,a,b,c):
    import math as _m
    n=max(1,int(_m.ceil(max(_m.dist(a,b),_m.dist(b,c),_m.dist(c,a))/1.6)))
    def mix(i,j):
        k=n-i-j; return [(a[q]*k+b[q]*i+c[q]*j)/n for q in range(3)]
    for i in range(n):
        for j in range(n-i):
            s.B.g.triangle(mat,mix(i,j),mix(i+1,j),mix(i,j+1))
            if i+j<n-1: s.B.g.triangle(mat,mix(i+1,j),mix(i+1,j+1),mix(i,j+1))
def wallseg(p,q,h0,h1,mat="wall",off=0.0):
    # outward normal from segment direction (p->q CCW around range)
    dx,dy=q[0]-p[0],q[1]-p[1]; L=(dx*dx+dy*dy)**.5 or 1; nx,ny=dy/L,-dx/L
    quad(mat,[P3(p[0]+nx*off,p[1]+ny*off,h0),P3(q[0]+nx*off,q[1]+ny*off,h0),
              P3(q[0]+nx*off,q[1]+ny*off,h1),P3(p[0]+nx*off,p[1]+ny*off,h1)])
def walls(r,h0,h1,mat="wall",sides="NESW"):
    u0,u1,v0,v1=r
    if "S" in sides: wallseg((u0,v0),(u1,v0),h0,h1,mat)
    if "E" in sides: wallseg((u1,v0),(u1,v1),h0,h1,mat)
    if "N" in sides: wallseg((u1,v1),(u0,v1),h0,h1,mat)
    if "W" in sides: wallseg((u0,v1),(u0,v0),h0,h1,mat)
def cap(r,h,mat="roof"):
    u0,u1,v0,v1=r; quad(mat,[P3(u0,v0,h),P3(u1,v0,h),P3(u1,v1,h),P3(u0,v1,h)])
def box(r,h0,h1,mat="trim"):
    walls(r,h0,h1,mat); cap(r,h1,mat)
def band(r,h0,h1,mat="trim",off=0.06):
    u0,u1,v0,v1=r
    for p,q in [((u0,v0),(u1,v0)),((u1,v0),(u1,v1)),((u1,v1),(u0,v1)),((u0,v1),(u0,v0))]:
        wallseg(p,q,h0,h1,mat,off)
def face_pts(face,r):
    u0,u1,v0,v1=r
    return {"S":((u0,v0),(u1,v0)),"E":((u1,v0),(u1,v1)),"N":((u1,v1),(u0,v1)),"W":((u0,v1),(u0,v0))}[face]
def op(r,face,c,w,h0,h1,kind="win"):
    # flat dark strip-panel proud of wall, trim backing, sub-panels <=1.1m.
    # c = centre coordinate along face axis (u for S/N faces, v for E/W faces)
    u0,u1,v0,v1=r
    if face in "SN":
        fv=v0 if face=="S" else v1; out=-1 if face=="S" else 1
        def seg(c0,c1,hh0,hh1,off,mat): wallseg((c1,fv+out*off),(c0,fv+out*off),hh0,hh1,mat) if out>0 else wallseg((c0,fv+out*off),(c1,fv+out*off),hh0,hh1,mat)
    else:
        fu=u1 if face=="E" else u0; out=1 if face=="E" else -1
        def seg(c0,c1,hh0,hh1,off,mat): wallseg((fu+out*off,c0),(fu+out*off,c1),hh0,hh1,mat) if out>0 else wallseg((fu+out*off,c1),(fu+out*off,c0),hh0,hh1,mat)
    if kind=="blank":  # infilled opening: pale trim panel, no dark glass
        seg(c-w/2,c+w/2,h0,h1,0.10,"trim"); return
    seg(c-w/2-0.09,c+w/2+0.09,h0-0.07,h1+0.07,0.10,"trim")
    n=max(1,int(-(-w//1.1)))
    for i in range(n):
        a=c-w/2+w*i/n; b=c-w/2+w*(i+1)/n
        seg(a+0.015,b-0.015,h0,h1,0.17,"accent")
    if kind in ("win","store"):
        seg(c-w/2-0.12,c+w/2+0.12,h0-0.14,h0-0.05,0.20,"trim")  # sill
        if h1-h0>1.2: seg(c-w/2,c+w/2,(h0+h1)/2-0.035,(h0+h1)/2+0.035,0.20,"trim")
    if kind=="door":
        seg(c-w*0.31,c+w*0.31,h1-0.85,h1-0.18,0.20,"trim")  # glazed upper panel frame
        seg(c-w*0.24,c+w*0.24,h1-0.78,h1-0.25,0.23,"accent")
def ops(r,face,centres,w,h0,h1,kind="win"):
    for c in centres: op(r,face,c,w,h0,h1,kind)
def arch_op(r,face,c,w,h0,h1):
    # segmental-arch opening as stacked proud strips, trim backing
    op(r,face,c,w,h0,h1-0.28,"win")
    op(r,face,c,w*0.82,h1-0.28,h1-0.1,"win")
    op(r,face,c,w*0.5,h1-0.1,h1,"win")
def gable(r,eave,ridge,axis="u",over=0.3,mat="roof",gmat="wall"):
    u0,u1,v0,v1=r
    if axis=="u":
        vm=(v0+v1)/2
        quad(mat,[P3(u0-over,v0-over,eave),P3(u1+over,v0-over,eave),P3(u1+over,vm,ridge),P3(u0-over,vm,ridge)])
        quad(mat,[P3(u1+over,v1+over,eave),P3(u0-over,v1+over,eave),P3(u0-over,vm,ridge),P3(u1+over,vm,ridge)])
        tri(gmat,P3(u0,v0,eave),P3(u0,v1,eave),P3(u0,vm,ridge))
        tri(gmat,P3(u1,v1,eave),P3(u1,v0,eave),P3(u1,vm,ridge))
    else:
        um=(u0+u1)/2
        quad(mat,[P3(u1+over,v0-over,eave),P3(u1+over,v1+over,eave),P3(um,v1+over,ridge),P3(um,v0-over,ridge)])
        quad(mat,[P3(u0-over,v1+over,eave),P3(u0-over,v0-over,eave),P3(um,v0-over,ridge),P3(um,v1+over,ridge)])
        tri(gmat,P3(u0,v0,eave),P3(u1,v0,eave),P3(um,v0,ridge))
        tri(gmat,P3(u1,v1,eave),P3(u0,v1,eave),P3(um,v1,ridge))
def hip(r,eave,ridge,inset,over=0.3,mat="roof"):
    u0,u1,v0,v1=[r[0]-over,r[1]+over,r[2]-over,r[3]+over]
    if (u1-u0)>=(v1-v0):
        vm=(v0+v1)/2; a,b=u0+inset,u1-inset
        quad(mat,[P3(u0,v0,eave),P3(u1,v0,eave),P3(b,vm,ridge),P3(a,vm,ridge)])
        quad(mat,[P3(u1,v1,eave),P3(u0,v1,eave),P3(a,vm,ridge),P3(b,vm,ridge)])
        tri(mat,P3(u1,v0,eave),P3(u1,v1,eave),P3(b,vm,ridge))
        tri(mat,P3(u0,v1,eave),P3(u0,v0,eave),P3(a,vm,ridge))
    else:
        um=(u0+u1)/2; a,b=v0+inset,v1-inset
        quad(mat,[P3(u1,v0,eave),P3(u1,v1,eave),P3(um,b,ridge),P3(um,a,ridge)])
        quad(mat,[P3(u0,v1,eave),P3(u0,v0,eave),P3(um,a,ridge),P3(um,b,ridge)])
        tri(mat,P3(u0,v1,eave),P3(u1,v1,eave),P3(um,b,ridge))
        tri(mat,P3(u1,v0,eave),P3(u0,v0,eave),P3(um,a,ridge))
def shed(r,h_s,h_n,over=0.25,mat="roof"):
    u0,u1,v0,v1=r
    quad(mat,[P3(u0-over,v0-over,h_s),P3(u1+over,v0-over,h_s),P3(u1+over,v1+over,h_n),P3(u0-over,v1+over,h_n)])
    tri("wall",P3(u0,v0,h_s),P3(u0,v1,h_n),P3(u0,v1,h_s))
    tri("wall",P3(u1,v1,h_n),P3(u1,v0,h_s),P3(u1,v0,h_n))
def flat(r,h,par=0.55,mat="trim"):
    # pale flat roof inset behind parapets (wall-material parapet, trim coping)
    u0,u1,v0,v1=r
    cap((u0+0.18,u1-0.18,v0+0.18,v1-0.18),h,mat)
    walls(r,h,h+par,"wall"); band(r,h+par-0.12,h+par,"trim",0.05)
    cap((u0-0.05,u1+0.05,v0-0.05,v1+0.05),h+par,"trim") if False else None
def porch(r,deck,roofh,posts,roof="shed",h_back=None):
    # OPEN colonnade: deck, posts, roof slab/hip/gable; posts=[(u,v),...]
    box(r,0,deck,"trim")
    for u,v in posts: s.column(u,v,deck,roofh,0.11,mat="trim")
    if roof=="hip": hip(r,roofh,roofh+0.85,min(r[1]-r[0],r[3]-r[2])*0.42,over=0.18)
    elif roof=="gable_u": gable(r,roofh,roofh+0.8,axis="u",over=0.18)
    elif roof=="gable_v": gable(r,roofh,roofh+0.8,axis="v",over=0.18)
    elif roof=="shed_back": shed(r,roofh-0.35,roofh,over=0.18)
    else: box((r[0]-0.15,r[1]+0.15,r[2]-0.15,r[3]+0.15),roofh,roofh+0.18,"roof")
def chimney(u,v,h0,h1,w=0.7):
    box((u-w/2,u+w/2,v-w/2,v+w/2),h0,h1,"wall")
    box((u-w/2-0.09,u+w/2+0.09,v-w/2-0.09,v+w/2+0.09),h1-0.14,h1,"trim")
def steps_at(u,v,w,top,n=3,dirv=-1):
    for i in range(n):
        d=0.32*(n-i); box((u-w/2,u+w/2,min(v,v+dirv*d),max(v,v+dirv*d)),0,top*(i+1)/n,"trim")
def disc_on(r,face,c,hc,diam,mat="trim"):
    # small octagonal medallion/vent, proud of wall
    u0,u1,v0,v1=r; import math as _m
    if face in "SN":
        fv=(v0-0.15) if face=="S" else (v1+0.15)
        ctr=P3(c,fv,hc); pts=[P3(c+diam/2*_m.cos(2*_m.pi*i/8),fv,hc+diam/2*_m.sin(2*_m.pi*i/8)) for i in range(8)]
    else:
        fu=(u1+0.15) if face=="E" else (u0-0.15)
        ctr=P3(fu,c,hc); pts=[P3(fu,c+diam/2*_m.cos(2*_m.pi*i/8),hc+diam/2*_m.sin(2*_m.pi*i/8)) for i in range(8)]
    for i in range(8): s.B.g.triangle(mat,ctr,pts[i],pts[(i+1)%8])

def massing(sc):
    global s; s=sc
    walls(R,0,7.6)
    # bowstring roof: curved segments across v, panelized along u
    import math as _m
    for i in range(9):
        a0=_m.pi*i/9; a1=_m.pi*(i+1)/9
        v0=1.0-8.6*_m.cos(a0); v1=1.0-8.6*_m.cos(a1)
        h0=7.6+1.8*_m.sin(a0); h1=7.6+1.8*_m.sin(a1)
        quad('roof',[P3(-17.8,v0,h0),P3(13.8,v0,h0),P3(13.8,v1,h1),P3(-17.8,v1,h1)])
    tri('wall',P3(-18.0,-8.0,7.6),P3(-18.0,10.0,7.6),P3(-18.0,1.0,9.4))
    tri('wall',P3(14.0,10.0,7.6),P3(14.0,-8.0,7.6),P3(14.0,1.0,9.4))
def openings(sc):
    global s; s=sc
    op(R,'W',1.0,1.9,0.12,3.1,'door')
    ops(R,'W',[-4.5,6.5],1.4,4.6,6.9)
    ops(R,'S',[-15.5,-12.0,-8.5,-5.0,-1.5,2.0,5.5,9.0,12.0],1.7,4.4,7.0)
    ops(R,'N',[-15.5,-12.0,-8.5,-5.0,-1.5,2.0,5.5,9.0,12.0],1.7,4.4,7.0)
    ops(R,'S',[-13.5,-6.5,0.5,7.5],1.3,1.2,3.2); ops(R,'N',[-13.5,-6.5,0.5,7.5],1.3,1.2,3.2)
    op(R,'E',1.0,1.6,0.12,3.0,'door'); ops(R,'E',[-4.5,6.5],1.4,4.6,6.9)
def refine(sc):
    global s; s=sc
    disc_on(R,'W',-2.2,5.9,1.7,'trim'); disc_on(R,'W',4.2,5.9,1.7,'trim')
    # parapet piers above eave along long sides (wall material)
    for u in (-16.5,-12.5,-8.5,-4.5,-0.5,3.5,7.5,11.5):
        box((u-0.45,u+0.45,-8.35,-7.85),0,8.35,'wall')
        box((u-0.45,u+0.45,9.85,10.35),0,8.35,'wall')
    band(R,3.65,3.9,'trim',0.07); steps_at(-18.0,1.0,2.4,0.35,2,-1) if False else None
    # stage-5: east shed addition as distinct lower annex range inside footprint (north side in uv)
    walls((-6.0,8.0,10.0,13.2),0,4.0); shed((-6.0,8.0,10.0,13.2),4.0,4.75,over=0.2)
    ops((-6.0,8.0,10.0,13.2),'N',[-4.0,-1.0,2.0,5.0],1.25,1.3,3.3)
    op((-6.0,8.0,10.0,13.2),'E',11.6,1.25,0.12,2.9,'door')
def build():
    sc=UVSculptor(PTS,T,_th)
    massing(sc); openings(sc); refine(sc)
    return sc
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.6m/total 9.4m from nomination stories/dimensions + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
        # stage-5 fix: encode wall colour - texture_from_stage makes near-white pattern texture,
    # wall_color_from_stage writes wall baseColorFactor=WALL (without both, brick/CMU/board render pale beige)
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
