#!/usr/bin/env python3
"""Idaho State Forester's Building (96001591), 801 S. Capitol Blvd., Boise, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-34). One-and-a-half-story peeled round-log building, side-gabled, smaller perpendicular entry gable east (truncated T), vertical board gable ends, shingled entry bay, all windows 8-over-8 sash, east three bays with paired windows flanking entry, north/south gable ends with pair+single below and two windows+vent above, west rear door with shed roof and two window pairs, wood-shake roof, exposed rafter ends, brick chimney rear. Photos: east front, gable-end/rear oblique.
MATCH: Point-in named The Cabin outline; T outline (main block + east entry bay) converges exactly with documented plan. Small 89 m2 outline NW rejected as neighbouring structure.
Anchor = footprint ring vertex-mean (-116.2083118375, 43.60957765), never NRHP point. Frame u at -35 deg from east.
No procedural generator; explicit dimensions from evidence above. Plain dark sash proud of walls; wall texture carries colour, baseColorFactor left white/default."""
import math, sys
from pathlib import Path
REF="96001591"; NAME="Idaho State Forester's Building"; GERS="65e1d3db-3c6f-40b7-a550-fef5ca40a1c6"
ANG=-35; EAVE=3.7; TOTAL=7.6
WALL=[0.45, 0.34, 0.24, 1]; ROOF=[0.42, 0.38, 0.34, 1]; ACCENT=[0.10,0.14,0.18,1]; TEXTURE="clapboard"
ANCHOR=(-116.2083118375,43.60957765)
FOOTPRINTS=[{'gersId': '65e1d3db-3c6f-40b7-a550-fef5ca40a1c6', 'version': 2, 'outline': [[-116.2082165, 43.6096229], [-116.2083663, 43.6096976], [-116.208487, 43.6095707], [-116.2083426, 43.6094986], [-116.208303, 43.6095402], [-116.2082844, 43.609531], [-116.2082408, 43.6095768], [-116.2082541, 43.6095834], [-116.2082165, 43.6096229]], 'wkb_hex': '01030000000100000009000000357f4c6b530d5dc04332891f08ce4540aa059bdf550d5dc08f392a920ace454009a9dbd9570d5dc0c78ca66906ce45404557337c550d5dc099fad40c04ce4540282a1bd6540d5dc0744ccc6905ce454016911788540d5dc0f7729f1c05ce4540586c38d1530d5dc03e33d29c06ce454082300109540d5dc09d972fd406ce4540357f4c6b530d5dc04332891f08ce4540'}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000009000000357f4c6b530d5dc04332891f08ce4540aa059bdf550d5dc08f392a920ace454009a9dbd9570d5dc0c78ca66906ce45404557337c550d5dc099fad40c04ce4540282a1bd6540d5dc0744ccc6905ce454016911788540d5dc0f7729f1c05ce4540586c38d1530d5dc03e33d29c06ce454082300109540d5dc09d972fd406ce4540357f4c6b530d5dc04332891f08ce4540",-116.2083118375,43.60957765)
T,_th=uv_transform(ANG)

def op(s,u,v,w,h0,h1,nx,ny,mat="accent",lintel=True):
    du,dv=-ny,nx; o=0.07
    _fw=w+0.2; _fo=0.045
    _fp=[(u-du*_fw/2+nx*_fo,v-dv*_fw/2+ny*_fo,h0-0.1),(u+du*_fw/2+nx*_fo,v+dv*_fw/2+ny*_fo,h0-0.1),
         (u+du*_fw/2+nx*_fo,v+dv*_fw/2+ny*_fo,h1+0.1),(u-du*_fw/2+nx*_fo,v-dv*_fw/2+ny*_fo,h1+0.1)]
    s.B.g.quad('trim',*[P(s.T(a,b),h) for a,b,h in _fp],normal=[nx,0,-ny])
    pts=[(u-du*w/2+nx*o,v-dv*w/2+ny*o,h0),(u+du*w/2+nx*o,v+dv*w/2+ny*o,h0),
         (u+du*w/2+nx*o,v+dv*w/2+ny*o,h1),(u-du*w/2+nx*o,v-dv*w/2+ny*o,h1)]
    s.B.g.quad(mat,*[P(s.T(a,b),h) for a,b,h in pts],normal=[nx,0,-ny])
    if lintel:
        lw=w+0.24; o2=0.085
        pts=[(u-du*lw/2+nx*o2,v-dv*lw/2+ny*o2,h1),(u+du*lw/2+nx*o2,v+dv*lw/2+ny*o2,h1),
             (u+du*lw/2+nx*o2,v+dv*lw/2+ny*o2,h1+0.16),(u-du*lw/2+nx*o2,v-dv*lw/2+ny*o2,h1+0.16)]
        s.B.g.quad("trim",*[P(s.T(a,b),h) for a,b,h in pts],normal=[nx,0,-ny])
def door(s,u,v,w,nx,ny,h0=0.05,h1=2.3):
    op(s,u,v,w,h0,h1,nx,ny,mat="roof",lintel=True)
def cap(s,u0,u1,v0,v1,h,mat="roof"):
    s.B.g.quad(mat,P(s.T(u0,v0),h),P(s.T(u1,v0),h),P(s.T(u1,v1),h),P(s.T(u0,v1),h),normal=[0,1,0])
def flat(s,u0,u1,v0,v1,h,par=0.45):
    # Flat roof set behind a parapet with a plain cornice band.
    cap(s,u0+0.25,u1-0.25,v0+0.25,v1-0.25,h)
    s.band(u0,u1,v0,v1,h-0.28,h-0.02,mat="trim",off=0.07)
    s.walls(u0,u1,v0,v1,h-0.02,h+par,mat="wall")
    s.band(u0,u1,v0,v1,h+par-0.12,h+par,mat="trim",off=0.09)
def plinth(s):
    # Demoted merged/oversize-footprint remainder: quiet ground-tone slab
    # 0.35 m, no cream/parapet read; sides and cap panelized <=1.2 m.
    _fp=[(x*math.cos(_th)+y*math.sin(_th),-x*math.sin(_th)+y*math.cos(_th)) for x,y in PTS]
    pts=[]
    for i in range(len(_fp)):
        a,b=_fp[i],_fp[(i+1)%len(_fp)]; n=max(1,math.ceil(math.hypot(b[0]-a[0],b[1]-a[1])/1.2))
        for j in range(n): pts.append((a[0]+(b[0]-a[0])*j/n,a[1]+(b[1]-a[1])*j/n))
    s.prism(pts,0,0.35,mat='roof')
    def inside(x,y):
        c=False
        for i in range(len(_fp)):
            a,b=_fp[i],_fp[(i+1)%len(_fp)]
            if (a[1]>y)!=(b[1]>y) and x<(b[0]-a[0])*(y-a[1])/(b[1]-a[1])+a[0]: c=not c
        return c
    x0,x1=min(p[0] for p in _fp),max(p[0] for p in _fp)
    y0,y1=min(p[1] for p in _fp),max(p[1] for p in _fp)
    nx=max(1,math.ceil((x1-x0)/1.2)); ny=max(1,math.ceil((y1-y0)/1.2))
    for i in range(nx):
        for j in range(ny):
            xa,xb=x0+(x1-x0)*i/nx,x0+(x1-x0)*(i+1)/nx
            ya,yb=y0+(y1-y0)*j/ny,y0+(y1-y0)*(j+1)/ny
            if inside((xa+xb)/2,(ya+yb)/2) or any(xa<=p[0]<=xb and ya<=p[1]<=yb for p in _fp):
                s.B.g.quad('roof',P(s.T(xa,ya),0.35),P(s.T(xb,ya),0.35),P(s.T(xb,yb),0.35),P(s.T(xa,yb),0.35),normal=[0,1,0])
def poly_face(s,u,v,pts,nx,ny,mat,off=0.07):
    du,dv=-ny,nx
    pp=[(u+du*a+nx*off,v+dv*a+ny*off,h) for a,h in pts]
    cen=(sum(p[0] for p in pp)/len(pp),sum(p[1] for p in pp)/len(pp),sum(p[2] for p in pp)/len(pp))
    for i in range(len(pp)):
        a,b=pp[i],pp[(i+1)%len(pp)]
        s.B.g.triangle(mat,P(s.T(cen[0],cen[1]),cen[2]),P(s.T(a[0],a[1]),a[2]),P(s.T(b[0],b[1]),b[2]),normal=[nx,0,-ny])
def half_arch(s,u,v,r,hbase,nx,ny):
    for rr,mat,off in ((r+0.13,'trim',0.055),(r,'accent',0.075)):
        pts=[(-rr+2*rr*i/10,hbase+rr*math.sin(math.pi*i/10)) for i in range(11)]
        poly_face(s,u,v,pts,nx,ny,mat,off=off)
def _panelize(s):
    g=s.B.g; _tri=g.triangle; _quad=g.quad
    def tri(mat,a,b,c,uv_a=(0,0),uv_b=(1,0),uv_c=(1,1),normal=None):
        if max(math.dist(a,b),math.dist(b,c),math.dist(c,a))<=1.25:
            return _tri(mat,a,b,c,uv_a,uv_b,uv_c,normal)
        def mid(p,q): return [(p[i]+q[i])/2 for i in range(3)]
        def miduv(p,q): return ((p[0]+q[0])/2,(p[1]+q[1])/2)
        ab,bc,ca=mid(a,b),mid(b,c),mid(c,a)
        uab,ubc,uca=miduv(uv_a,uv_b),miduv(uv_b,uv_c),miduv(uv_c,uv_a)
        tri(mat,a,ab,ca,uv_a,uab,uca,normal); tri(mat,ab,b,bc,uab,uv_b,ubc,normal)
        tri(mat,ca,bc,c,uca,ubc,uv_c,normal); tri(mat,ab,bc,ca,uab,ubc,uca,normal)
    def quad(mat,a,b,c,d,u=1,v=1,normal=None):
        n=max(1,math.ceil(max(math.dist(a,b),math.dist(d,c))/1.2))
        m=max(1,math.ceil(max(math.dist(b,c),math.dist(a,d))/1.2))
        def pt(i,j):
            t,w=i/n,j/m
            return [(a[k]*(1-t)+b[k]*t)*(1-w)+(d[k]*(1-t)+c[k]*t)*w for k in range(3)]
        g.triangle=_tri
        try:
            for i in range(n):
                for j in range(m):
                    _quad(mat,pt(i,j),pt(i+1,j),pt(i+1,j+1),pt(i,j+1),u/n,v/m,normal)
        finally:
            g.triangle=tri
    g.triangle=tri; g.quad=quad
    def shed_v(u0,u1,v0,v1,h0,h1,over=0.25,mat="roof"):
        s.B.roof_quad(mat,(s.T(u0-over,v0-over),h0),(s.T(u1+over,v0-over),h0),(s.T(u1+over,v1+over),h1),(s.T(u0-over,v1+over),h1))
        for u in (u0,u1):
            s.B.g.triangle("wall",P(s.T(u,v0),h0),P(s.T(u,v1),h1),P(s.T(u,v1 if h1>h0 else v0),min(h0,h1)))
    def shed_u(u0,u1,v0,v1,h0,h1,over=0.25,mat="roof"):
        s.B.roof_quad(mat,(s.T(u0-over,v1+over),h0),(s.T(u0-over,v0-over),h0),(s.T(u1+over,v0-over),h1),(s.T(u1+over,v1+over),h1))
        for v in (v0,v1):
            s.B.g.triangle("wall",P(s.T(u0,v),h0),P(s.T(u1,v),h1),P(s.T(u1 if h1>h0 else u0,v),min(h0,h1)))
    s.roof_shed_v=shed_v; s.roof_shed_u=shed_u

def massing(s):
    # Raised poured-concrete foundation, log main block, shingled entry bay.
    s.box(-11.1,4.8,-8.6,8.6,0,0.7,mat="roof")
    s.walls(-11,3.1,-8.5,8.5,0.7,3.7,mat="wall")
    s.walls(3.1,4.7,-3,3.1,0.7,3.5,mat="roof")
    # Side-gabled main roof (ridge along v); vertical-board gable ends in
    # roof-tone. Entry cross-gable ridge along u, shingled gable.
    s.roof_gable(-11,3.1,-8.5,8.5,3.7,7.0,axis="v",over=0.45,gable="roof")
    s.roof_gable(3.1,4.7,-3,3.1,3.5,5.7,axis="u",over=0.35,gable="roof")
    # Entry porch slab + five steps.
    s.steps(((4.7,-1.6),(4.7,1.6)),0.5,w=2.2,top=0.7,n=5)
def openings(s):
    # East (+u) front: entry door, window each side in bay, pairs in outer bays.
    door(s,4.7,0,1.05,1,0,h0=0.7,h1=2.95)
    op(s,4.7,-1.95,0.95,1.35,2.85,1,0); op(s,4.7,1.95,0.95,1.35,2.85,1,0)
    for v in (-6.9,-5.3,5.3,6.9): op(s,3.1,v,0.95,1.35,2.85,1,0)
    half_arch(s,4.7,0,0.55,4.15,1,0)  # semi-circular louvered entry-gable vent
    # North (+v) and south (-v) gable ends: pair + single below,
    # two gable windows + small peak vent above.
    for ny,v in ((1,8.5),(-1,-8.5)):
        op(s,-5.2,v,0.95,1.35,2.85,0,ny); op(s,-3.4,v,0.95,1.35,2.85,0,ny)
        op(s,0.6,v,0.95,1.35,2.85,0,ny)
        op(s,-5.6,v,0.8,4.45,5.65,0,ny); op(s,-2.4,v,0.8,4.45,5.65,0,ny)
        op(s,-4.0,v,0.45,6.15,6.65,0,ny,lintel=False)
    # West (-u) rear: central door under shed roof, two window pairs.
    door(s,-11,0,1.0,-1,0,h0=0.7,h1=2.9)
    s.roof_shed_u(-11.85,-10.9,-1.1,1.1,3.05,3.45,over=0.1)
    for v in (-5.6,-3.9,3.9,5.6): op(s,-11,v,0.95,1.35,2.85,-1,0)
def details(s):
    # Round-log corner ends, alternating, at the four main corners.
    for cu,cv in ((-11,-8.5),(-11,8.5),(3.1,-8.5),(3.1,8.5)):
        for i in range(7):
            h=0.85+i*0.42
            if i%2: s.box(cu-0.32,cu+0.32,cv-0.16,cv+0.16,h,h+0.3,mat="wall")
            else: s.box(cu-0.16,cu+0.16,cv-0.32,cv+0.32,h,h+0.3,mat="wall")
    # Exposed rafter ends under east and west eaves.
    for i in range(12):
        v=-7.7+i*1.4
        s.box(3.1,3.62,v-0.08,v+0.08,3.42,3.66,mat="wall")
        s.box(-11.62,-11.1,v-0.08,v+0.08,3.42,3.66,mat="wall")
    # Simple brick chimney piercing the rear roof slope.
    s.chimney(-9.2,-4.2,4.2,7.6,w=0.8,mat="wall")

def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.2,shed_v_step=1.2); _panelize(s)
    massing(s); openings(s); details(s)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 3.7 m / total 7.6 m (chimney) from one-and-a-half-story form and photo proportion; approx 4,000 sq ft documented.',photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
