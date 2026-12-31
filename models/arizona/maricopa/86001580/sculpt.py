#!/usr/bin/env python3
"""House at 185 Washington (86001580), 185 Washington, Wickenburg.
Evidence: c.1915 Transitional Bungalow 48x25ft, rusticated CMU walls, gable v-crimp metal roof, exposed rafters, 6/1 wood double-hung, offset-left 15-lite entry with sidelights, entry porch; photo shows front gable, recessed porch at right and chimney.
MATCH: Score21.3 dist18.7m, candidate named The Henry Wickenburg House (127m2, 12.1x10.6m) vs documented 14.6x7.6m; nearest defensible, modelled 12.0x7.6m inside footprint. identity_held (name/dims). Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at -46.4deg from east, v perpendicular; ranges/openings explicit below.
No procedural generator; individual specification from evidence above."""
import math, sys
from pathlib import Path
REF="86001580"; NAME='House at 185 Washington'; GERS="28a2af5f-6713-4faf-b5e8-72b412846c21"
ANG=-46.4; EAVE=3.3; TOTAL=5.7
WALL=[0.62, 0.55, 0.47, 1]; ROOF=[0.55, 0.57, 0.58, 1]; ACCENT=[0.09, 0.12, 0.16, 1]; TEXTURE="ashlar"
ANCHOR=(-112.72919415,33.96617355)
FOOTPRINTS=[
 {'gersId': '28a2af5f-6713-4faf-b5e8-72b412846c21', 'version': 3, 'outline': [[-112.7292808, 33.9661802], [-112.7291911, 33.9661014], [-112.7291075, 33.9661669], [-112.7291972, 33.9662457], [-112.7292808, 33.9661802]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000500000072666089ac2e5cc07885f4caabfb404031c22511ab2e5cc056cfee35a9fb40402cf180b2a92e5cc025fd625babfb40406d95bb2aab2e5cc048b368f0adfb404072666089ac2e5cc07885f4caabfb4040',-112.72919415,33.96617355)
T,_th=uv_transform(ANG)
s=None
R=(-5.7,5.7,-3.8,3.8); P=(2.6,5.7,1.2,3.8)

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
    walls(R,0,3.3)
    gable(R,3.3,5.7,axis='u',over=0.3)
def openings(sc):
    global s; s=sc
    op(R,'N',-3.4,1.15,0.15,2.5,'door')
    op(R,'N',-4.45,0.5,0.7,2.5); op(R,'N',-2.35,0.5,0.7,2.5)
    ops(R,'N',[-0.8,0.9],1.0,1.0,2.55)
    ops(R,'S',[-4.6,-2.4,-0.2,2.0,4.2],1.0,1.0,2.55)
    ops(R,'W',[-2.2,0.2,2.4],1.0,1.0,2.55); op(R,'E',-1.6,1.0,1.0,2.55)
def refine(sc):
    global s; s=sc
    porch((2.6,5.7,3.8,5.1),0.4,2.8,[(2.9,4.85),(4.15,4.85),(5.4,4.85)],roof='shed_back')
    chimney(-4.8,-1.8,3.8,5.7,0.68)
    steps_at(-3.4,3.8,1.9,0.4,2,1)
    # stage-5: front cross-gable over recessed right porch; exposed rafter tails
    gable((2.6,5.7,3.8,5.1),3.12,4.35,axis='v',over=0.16)
    for uu in [x*1.15-5.2 for x in range(10)]:
        box((uu,uu+0.12,-4.15,-3.75),3.02,3.28,'trim')
    for uu in [x*1.15-5.2 for x in range(7)]:
        box((uu,uu+0.12,3.75,4.15),3.02,3.28,'trim')
def build():
    sc=UVSculptor(PTS,T,_th)
    massing(sc); openings(sc); refine(sc)
    return sc
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.3m/total 5.7m from nomination stories/dimensions + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
        # stage-5 fix: encode wall colour - texture_from_stage makes near-white pattern texture,
    # wall_color_from_stage writes wall baseColorFactor=WALL (without both, brick/CMU/board render pale beige)
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
