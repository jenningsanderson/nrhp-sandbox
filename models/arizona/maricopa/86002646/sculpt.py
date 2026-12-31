#!/usr/bin/env python3
"""Gates, Neil H., House (86002646), 4602 N. Elsie Ave., Phoenix.
Evidence: Gates House 1929 Spanish Colonial Revival 2-story adobe stucco, irregular L/U plan, shed+flat roofs mission tile, flat parapeted roof gardens SE/NE wings, exposed viga rafters, prolific French doors/casements, south solarium 4 pairs French doors, 2nd-floor loggia with spindle balustrade/turned columns, west bedroom wing corredor 3 square openings, living wing massive tapered chimney, east entry gable-wall chimney, north 1-story additions curved wall flat roof end chimney, west entries/chimneys, fireplaces each room.
MATCH: Score90 point-in-footprint 627m2 irregular polygon; central block, bedroom/living/north wings modelled as ranges inside polygon (u=south, v=east). Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at -88.6deg from east, v perpendicular; ranges/openings explicit below.
No procedural generator; individual specification from evidence above."""
import math, sys
from pathlib import Path
REF="86002646"; NAME='Gates, Neil H., House'; GERS="15e1dd67-ef23-460c-b5ab-a8c9dc310cba"
ANG=-88.6; EAVE=6.3; TOTAL=7.8
WALL=[0.92, 0.88, 0.8, 1]; ROOF=[0.58, 0.36, 0.26, 1]; ACCENT=[0.09, 0.12, 0.16, 1]; TEXTURE="stucco"  # stage-5: muted mission tile
ANCHOR=(-111.9537347,33.5044737)
FOOTPRINTS=[
 {'gersId': '15e1dd67-ef23-460c-b5ab-a8c9dc310cba', 'version': 2, 'outline': [[-111.9538919, 33.5046082], [-111.9538838, 33.5043234], [-111.9537252, 33.5043776], [-111.953587, 33.5044183], [-111.9536439, 33.5045065], [-111.9536764, 33.5046082], [-111.9538919, 33.5046082]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000007000000d69a9c900cfd5bc08f25620097c04040ca4ba36e0cfd5bc0c3cd4eab8dc04040bfd76bd509fd5bc0e06af8718fc0404002b9c49107fd5bc0800063c790c04040eaa16c8008fd5bc0490f43ab93c04040e43dbd0809fd5bc08f25620097c04040d69a9c900cfd5bc08f25620097c04040',-111.9537347,33.5044737)
T,_th=uv_transform(ANG)
s=None
C=(-4.0,7.0,-5.0,5.0); B=(-2.0,12.0,-13.0,-7.0); L=(7.0,9.8,-1.0,3.5); N=(-13.0,-4.0,-6.0,4.0)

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
    walls(C,0,6.3); flat(C,6.3,0.45); shed((2.0,7.0,-5.0,5.0),7.8,6.75,over=0.3)  # stage-5: terracotta only on smaller shed roof; rest flat roof-garden
    walls(B,0,3.6); flat(B,3.6,0.55)
    walls(L,0,3.9); flat(L,3.9,0.55)
    walls(N,0,3.5,sides="NES"); flat(N,3.5,0.5)  # stage-5: west end is curved wall (refine), not straight
def openings(sc):
    global s; s=sc
    op(C,'N',1.0,1.25,0.12,2.65,'door')
    ops(C,'N',[-2.5,4.5],1.7,0.95,2.75); ops(C,'N',[-2.0,1.0,4.0],1.5,4.15,5.85)
    ops(C,'S',[-2.0,2.0],1.6,0.95,2.75); ops(C,'S',[-2.0,2.0],1.6,4.15,5.85)
    ops(C,'W',[-3.0,0.0,3.0],1.6,4.15,5.85)
    ops(B,'S',[0.5,4.5,8.5],1.5,0.95,2.75); ops(B,'N',[0.5,4.5,8.5],1.5,0.35,2.75,'door')
    ops(B,'E',[-11.2,-8.8],1.4,0.35,2.75,'door')
    ops(L,'E',[0.2,2.4],1.5,0.35,2.8,'door'); ops(L,'N',[8.0,9.2],1.2,0.95,2.8)
    ops(N,'W',[-4.0,0.0],1.6,0.35,2.7,'door'); ops(N,'S',[-10.5,-7.5],1.5,0.95,2.7); ops(N,'N',[-10.5,-7.5],1.5,0.95,2.7)
def refine(sc):
    global s; s=sc
    # south solarium French doors + loggia balcony (open colonnade, south=+u face)
    ops(C,'E',[-3.6,-1.2,1.2,3.6],1.4,0.3,2.85,'door')  # stage-5: solarium four pairs of French doors
    box((7.0,8.55,-4.8,0.6),3.25,3.5,'trim')
    for v in (-4.5,-3.2,-1.9,-0.6,0.4): s.column(8.35,v,3.5,6.05,0.11,mat='trim')
    box((8.15,8.6,-4.8,0.6),6.05,6.3,'trim')  # stage-5: loggia flat roof pale, not red tile
    for i in range(8): box((8.28,8.42,-4.6+i*0.68,-4.48+i*0.68),3.5,4.35,'trim')
    box((8.26,8.44,-4.8,0.6),4.28,4.42,'trim')
    # corredor posts east of bedroom wing
    # corredor: deck/posts/pale flat slab (stage-5: not a red tile plane)
    box((-2.0,12.0,-7.0,-5.55),0,0.25,'trim')
    for uu in (0.0,3.5,7.0,10.5): s.column(uu,-5.8,0.25,3.35,0.11,mat='trim')
    box((-2.15,12.15,-7.15,-5.4),3.35,3.53,'trim')
    # vigas under central shed eave (trim, not accent)
    for v in (-4.2,-2.8,-1.4,0.0,1.4,2.8,4.2): box((6.85,7.55,v-0.11,v+0.11),6.05,6.3,'trim')
    chimney(1.5,5.35,0,7.8,1.05)  # east gable-wall chimney
    box((9.75,10.25,-0.2,1.4),0,5.6,'wall')  # living-wing tapered chimney south
    box((9.7,10.3,-0.3,1.5),5.45,5.65,'trim')
    chimney(-12.4,2.8,3.0,5.4,0.75); chimney(-1.2,-12.5,3.0,5.3,0.72); chimney(9.5,-7.6,3.0,5.3,0.72)
    # stage-5: curved north-addition west wall (shallow arc, sagitta 1.6m, inside footprint)
    arc=[(-6.0-math.sqrt(8.6**2-(4.0-i*1.0+1.0)**2),4.0-i*1.0) for i in range(11)]
    for i in range(10):
        wallseg(arc[i],arc[i+1],0,3.5); wallseg(arc[i],arc[i+1],3.5,4.0)
        wallseg(arc[i],arc[i+1],3.88,4.02,'trim',0.05)
    # stage-5: angled living-wing bay (irregular plan, not only rectangles)
    bay=[(9.8,-1.0),(10.5,0.0),(10.5,2.8),(9.8,3.5)]
    for i in range(4): wallseg(bay[i],bay[(i+1)%4],0,3.4)
    for i in range(1,3): tri('trim',P3(9.8,-1.0,3.4),P3(bay[i][0],bay[i][1],3.4),P3(bay[i+1][0],bay[i+1][1],3.4))
    ops((10.5,10.5,0.0,2.8),'E',[0.7,2.1],1.1,0.35,2.75,'door')
def build():
    sc=UVSculptor(PTS,T,_th)
    massing(sc); openings(sc); refine(sc)
    return sc
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.3m/total 7.8m from nomination stories/dimensions + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
        # stage-5 fix: encode wall colour - texture_from_stage makes near-white pattern texture,
    # wall_color_from_stage writes wall baseColorFactor=WALL (without both, brick/CMU/board render pale beige)
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
