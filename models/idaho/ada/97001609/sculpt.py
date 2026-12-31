#!/usr/bin/env python3
"""Boulevard Mo-tel (97001609), 1121 S. Capitol Blvd., Boise, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-34). One-story 21-unit motor court forming a wide front-facing integrated U, simplified Tudor, fired-brick front, rough stucco side/rear, side-gabled asphalt roof with cross gables (chevron weatherboard gable ends) and gabled dormers above each unit entrance, narrow central passage between Units 10 and 11, single brick chimney rear, each unit door with two concrete steps + single 8-over-8 window. Photos: street front with cross gables, rear stucco bar, office detail.
MATCH: Named Boulevard Motel outline; clean U (rear bar + two street wings) converges with documented plan. Distant unnamed outlines rejected.
Anchor = footprint ring vertex-mean (-116.21114875, 43.60672565), never NRHP point. Frame u at 63 deg from east.
Stage-5 fix: projecting cream-chevron cross gables rear+wings, open central passage (split bar/roof, no panel), 21 units, no plinth. No procedural generator; explicit dimensions from evidence above. Plain dark sash proud of walls; wall texture carries colour, baseColorFactor left white/default."""
import math, sys
from pathlib import Path
REF="97001609"; NAME='Boulevard Mo-tel'; GERS="f3e207f3-bcec-49b8-82a9-9ef59c80c686"
ANG=63; EAVE=3.1; TOTAL=6.2
WALL=[0.54, 0.32, 0.25, 1]; ROOF=[0.56, 0.53, 0.48, 1]; ACCENT=[0.10,0.14,0.18,1]; TEXTURE="brick"
ANCHOR=(-116.21114875,43.60672565)
FOOTPRINTS=[{'gersId': 'f3e207f3-bcec-49b8-82a9-9ef59c80c686', 'version': 2, 'outline': [[-116.2110382, 43.6069827], [-116.210908, 43.606935], [-116.2108616, 43.6070014], [-116.2110768, 43.6070802], [-116.2114436, 43.6065557], [-116.2112128, 43.6064711], [-116.2111658, 43.6065382], [-116.2112248, 43.6065599], [-116.2112369, 43.6065511], [-116.211319, 43.6065812], [-116.2110382, 43.6069827]], 'wkb_hex': '0103000000010000000b0000003bcd5da6810d5dc070deee9bb1cd4540bf9d44847f0d5dc01de6cb0bb0cd4540ddfea6c17e0d5dc028d0cc38b2cd4540703c4448820d5dc04a86d2cdb4cd4540b4bcbc4a880d5dc0e859ff9da3cd4540c81fb182840d5dc00d3c52d8a0cd454028428fbd830d5dc02a63320ba3cd4540aa0606b5840d5dc053c83ac1a3cd4540574dc6e7840d5dc029ed6877a3cd454080812040860d5dc0292fe873a4cd45403bcd5da6810d5dc070deee9bb1cd4540'}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000b0000003bcd5da6810d5dc070deee9bb1cd4540bf9d44847f0d5dc01de6cb0bb0cd4540ddfea6c17e0d5dc028d0cc38b2cd4540703c4448820d5dc04a86d2cdb4cd4540b4bcbc4a880d5dc0e859ff9da3cd4540c81fb182840d5dc00d3c52d8a0cd454028428fbd830d5dc02a63320ba3cd4540aa0606b5840d5dc053c83ac1a3cd4540574dc6e7840d5dc029ed6877a3cd454080812040860d5dc0292fe873a4cd45403bcd5da6810d5dc070deee9bb1cd4540",-116.21114875,43.60672565)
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
    if mat=="accent" and h1-h0>1.1 and w<1.7:  # plain sash meeting rail
        _mh=(h0+h1)/2; _o3=0.085
        _sp=[(u-du*w/2+nx*_o3,v-dv*w/2+ny*_o3,_mh-0.035),(u+du*w/2+nx*_o3,v+dv*w/2+ny*_o3,_mh-0.035),
             (u+du*w/2+nx*_o3,v+dv*w/2+ny*_o3,_mh+0.035),(u-du*w/2+nx*_o3,v-dv*w/2+ny*_o3,_mh+0.035)]
        s.B.g.quad("trim",*[P(s.T(a,b),h) for a,b,h in _sp],normal=[nx,0,-ny])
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
def plinth(s,h=0.15,mat='roof',tight=None):
    if tight is not None:
        # tight plinth clipped to the footprint outline: grid cells kept only
        # when every corner lies inside the outline (never overshoots it);
        # quiet 0.15 m ground-tone slab under the inset documented building
        u0,u1,v0,v1=tight
        def _inside(x,y):
            c=False
            for i in range(len(PTS)):
                a,b=PTS[i],PTS[(i+1)%len(PTS)]
                if (a[1]>y)!=(b[1]>y) and x<(b[0]-a[0])*(y-a[1])/(b[1]-a[1])+a[0]: c=not c
            return c
        step=1.05; cells=set()
        nu=max(1,int((u1-u0)/step)); nv=max(1,int((v1-v0)/step))
        for i in range(nu):
            for j in range(nv):
                xa,xb=u0+(u1-u0)*i/nu,u0+(u1-u0)*(i+1)/nu
                ya,yb=v0+(v1-v0)*j/nv,v0+(v1-v0)*(j+1)/nv
                if all(_inside(*s.T(x,y)) for x,y in ((xa,ya),(xb,ya),(xb,yb),(xa,yb))):
                    cells.add((i,j))
        for i,j in cells:
            xa,xb=u0+(u1-u0)*i/nu,u0+(u1-u0)*(i+1)/nu
            ya,yb=v0+(v1-v0)*j/nv,v0+(v1-v0)*(j+1)/nv
            cap(s,xa,xb,ya,yb,h,mat=mat)
            if (i,j-1) not in cells: s.seg((xb,ya),(xa,ya),0,h,mat)
            if (i,j+1) not in cells: s.seg((xa,yb),(xb,yb),0,h,mat)
            if (i+1,j) not in cells: s.seg((xb,ya),(xb,yb),0,h,mat)
            if (i-1,j) not in cells: s.seg((xa,yb),(xa,ya),0,h,mat)
        return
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

CROSS_U=(-22.98,-14.08,-5.18,9.98,17.88,25.78,33.68)  # rear cross gables, each spanning a unit pair
def massing(s):
    # Integrated U: rear bar (NW, +v) split by the open central passage
    # between Units 10 and 11 (u 4.15..5.95, full height, roof split too),
    # and two wings toward Capitol Blvd (SE). Footprint fit is clean
    # (none), so no demoted plinth: walls root directly in the outline.
    s.walls(-27.5,4.15,5,12.6,0,3.1,mat="wall")
    s.walls(5.95,37.6,5,12.6,0,3.1,mat="wall")
    s.walls(-27.4,-19.1,-8.2,5,0,3.1,mat="wall")
    s.walls(29.4,37.7,-6.8,5,0,3.1,mat="wall")
    # Stucco side/rear veneer (roof-tone) on outer faces; brick to courtyard.
    s.box(-27.5,37.6,12.6,12.72,0,3.1,mat="roof")
    s.box(-27.52,-27.4,-8.2,12.6,0,3.1,mat="roof"); s.box(37.6,37.72,-6.8,12.6,0,3.1,mat="roof")
    # Side-gabled roofs along each bar; rear roof split at the passage,
    # gable ends (cream chevron weatherboard = trim) facing the passage.
    s.roof_gable(-27.5,4.15,5,12.6,3.1,5.4,axis="u",over=0.35,gable="trim")
    s.roof_gable(5.95,37.6,5,12.6,3.1,5.4,axis="u",over=0.35,gable="trim")
    s.roof_gable(-27.4,-19.1,-8.2,5,3.1,5.2,axis="v",over=0.4,gable="trim")
    s.roof_gable(29.4,37.7,-6.8,5,3.1,5.2,axis="v",over=0.4,gable="trim")
    # Projecting cross gables on the courtyard front (varied wall plane):
    # brick projection to v=3.8, cream chevron gable triangle, roof slopes
    # running back into the main side-gabled roof, ridge capped at 5.35 m.
    for cu in CROSS_U:
        s.walls(cu-3.7,cu+3.7,3.8,6.5,0,3.1,mat="wall",sides="EWS")
        s.roof_gable(cu-3.7,cu+3.7,3.8,8.8,3.1,5.35,axis="v",over=0.3,gable="trim")
        poly_face(s,cu,3.8,[(-3.7,3.1),(3.7,3.1),(0,5.35)],0,-1,'trim',off=0.06)
        # chevron weatherboard read: two diagonal roof-tone strips
        poly_face(s,cu,3.8,[(-3.0,3.35),(-0.15,4.95),(0.15,4.8),(-2.7,3.2)],0,-1,'roof',off=0.1)
        poly_face(s,cu,3.8,[(3.0,3.35),(0.15,4.95),(-0.15,4.8),(2.7,3.2)],0,-1,'roof',off=0.1)
    # One projecting cross gable on each wing courtyard face.
    s.walls(-21.0,-18.0,-5.4,0.2,0,3.1,mat="wall",sides="NSE")
    s.roof_gable(-21.0,-15.5,-5.4,0.2,3.1,5.3,axis="u",over=0.3,gable="trim")
    poly_face(s,-18.0,-2.6,[(-2.8,3.1),(2.8,3.1),(0,5.3)],1,0,'trim',off=0.06)
    s.walls(28.3,31.0,-4.1,1.5,0,3.1,mat="wall",sides="NSW")
    s.roof_gable(25.8,31.0,-4.1,1.5,3.1,5.3,axis="u",over=0.3,gable="trim")
    poly_face(s,28.3,-1.3,[(-2.8,3.1),(2.8,3.1),(0,5.3)],-1,0,'trim',off=0.06)
    # Brick piers flanking the open passage mouth.
    s.box(3.85,4.15,4.7,5.3,0,3.1,mat="wall"); s.box(5.95,6.25,4.7,5.3,0,3.1,mat="wall")
def _unit(s,u,v,nx,ny):
    # One motor-court unit: solid door, single 8-over-8 sash, concrete step.
    du,dv=-ny,nx
    door(s,u-du*0.85,v-dv*0.85,0.92,nx,ny,h0=0.28,h1=2.42)
    op(s,u+du*1.15,v+dv*1.15,0.95,1.05,2.45,nx,ny)
    # step slab oriented to the face (1.3 wide x 0.75 deep)
    if nx==0: s.box(u-du*0.85-0.65,u-du*0.85+0.65,min(v,v+ny*0.75),max(v,v+ny*0.75),0,0.28,mat="roof")
    else: s.box(min(u,u+nx*0.75),max(u,u+nx*0.75),v-dv*0.85-0.65,v-dv*0.85+0.65,0,0.28,mat="roof")
def openings(s):
    # 21 units: rear bar 7 left of passage + 8 right, wings 3 + 3.
    # Units under a cross gable open on its projecting front (v=3.8);
    # the rest on the main courtyard wall (v=5) -- varied wall plane.
    for i in range(7):
        u=-25.2+i*4.45; _unit(s,u,3.8 if any(abs(u-c)<3.6 for c in CROSS_U) else 5,0,-1)
    for i in range(8):
        u=8.0+i*3.95; _unit(s,u,3.8 if any(abs(u-c)<3.6 for c in CROSS_U) else 5,0,-1)
    # Wing units facing the courtyard; centre unit on the cross-gable front.
    for v in (-6.2,-2.6,1.0): _unit(s,-18.0 if v==-2.6 else -19.1,v,1,0)
    for v in (-4.9,-1.3,2.3): _unit(s,28.3 if v==-1.3 else 29.4,v,-1,0)
    # Small rear/side stucco-elevation windows.
    for i in range(10): op(s,-22+i*6.2,12.72,0.8,1.25,2.35,0,1)
    for v in (-5.5,-1,3.5): op(s,-27.52,v,0.8,1.25,2.35,-1,0)
    for v in (-4,0.5): op(s,37.72,v,0.8,1.25,2.35,1,0)
def details(s):
    # Gabled dormers between the cross gables on the courtyard slope
    # (small gable alternating with large cross gable, per photos);
    # none at the passage centre.
    for u in (-18.53,-9.63,13.93,21.83,29.73):
        s.walls(u-0.85,u+0.85,4.7,6.6,3.3,4.5,mat="trim",sides="EWS")
        s.roof_gable(u-0.85,u+0.85,4.7,6.6,4.5,5.15,axis="v",over=0.16,gable="trim")
        op(s,u,4.7,0.75,3.6,4.35,0,-1,lintel=False)
    # Wing street-end gable triangles in cream chevron weatherboard.
    for cu,cv in ((-23.25,-8.2),(33.55,-6.8)):
        poly_face(s,cu,cv,[(-3.4,3.1),(3.4,3.1),(0,5.2)],0,-1,'trim',off=0.06)
    # Single fired-brick chimney at the rear bar.
    s.chimney(20,10.5,4.6,6.2,w=0.85,mat="wall")

def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.2,shed_v_step=1.2); _panelize(s)
    massing(s); openings(s); details(s)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 3.1 m / total 6.2 m (chimney), ridge 5.4 m, from one-story form and photo proportion.',photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
