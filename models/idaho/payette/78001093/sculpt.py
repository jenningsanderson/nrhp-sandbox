#!/usr/bin/env python3
"""Moss, A. B., Building (78001093), 137 N. 8th St., Payette, Idaho.
Evidence read/viewed: NPS Section 7 + Photo (front from northeast) viewed. 1895 two-story brick commercial, twin brick chevron false fronts, banded brick ornament, abbreviated piers with brick finials, segmental-arch windows stone sills/keystones united by brick banding, recessed centre doorway, black-bordered plate-glass first story.
MATCH: Chosen ddb71276 v2 score90 point-in but 2500m2 merged block 44.5x89.2m; historic twin-chevron block inset 26.4x18.2m at north-east portion near NRHP point, rest not modelled overscaled. Rejected 047f2a6b west neighbour and 8bd4b1c2 merged east.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0deg from east; explicit dimensions in build functions below.
No procedural generator; hand-sculpted from nomination text/photos."""
import math, sys
from pathlib import Path
REF="78001093"; NAME='Moss, A. B., Building'; GERS="ddb71276-6a17-42b4-88ef-78ab5f9e6a15"
ANG=0; EAVE=8.2; TOTAL=10.6; W=26.4; D=18.2; CX=8.9; CY=40.35
WALL=[0.56, 0.32, 0.24, 1]; ROOF=[0.34, 0.31, 0.28, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="brick"
ANCHOR=(-116.93549567142857,44.07644693333333)
FOOTPRINTS=[
 {'gersId': 'ddb71276-6a17-42b4-88ef-78ab5f9e6a15', 'version': 2, 'outline': [[-116.9352194, 44.076894], [-116.9355499, 44.0768925], [-116.9355485, 44.0767292], [-116.9354992, 44.0767294], [-116.9354984, 44.0766504], [-116.9355723, 44.07665], [-116.9355714, 44.0765612], [-116.9354384, 44.076562], [-116.9354375, 44.0764829], [-116.935598, 44.076482], [-116.9355971, 44.0763926], [-116.9356141, 44.0763925], [-116.9356134, 44.0763445], [-116.93545, 44.0763457], [-116.9354495, 44.0763096], [-116.9357695, 44.0763071], [-116.9357671, 44.0761457], [-116.9354395, 44.0761482], [-116.9353048, 44.0760869], [-116.9352584, 44.0761395], [-116.9352127, 44.0761397], [-116.9352194, 44.076894]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000160000006c6578a2da3b5dc01ba19fa9d7094640ab11b00ce03b5dc062670a9dd709464099d4d006e03b5dc0fa522e43d2094640c95b0938df3b5dc023d2db44d2094640765dae34df3b5dc0d79c28aecf094640c9e2a36ae03b5dc0849ecdaacf094640ab84dd66e03b5dc03e12e5c1cc0946400bdb0539de3b5dc0e50e9bc8cc094640ee7c3f35de3b5dc0041a1131ca094640fe0c6fd6e03b5dc0c85d8429ca094640e0aea8d2e03b5dc00554933bc70946404b4bf619e13b5dc07094bc3ac7094640c2ac0617e13b5dc05f5d15a8c5094640c442ad69de3b5dc0595826b2c5094640d0639467de3b5dc0782f5283c409464009c6c1a5e33b5dc0ef79596ec40946400fcbb09be33b5dc0929d6d24bf094640bef8a23dde3b5dc01b536639bf094640adf2a908dc3b5dc0b7932d37bd094640cb530c46db3b5dc086376bf0be09464072535e86da3b5dc0b0b618f2be0946406c6578a2da3b5dc01ba19fa9d7094640",-116.93549567142857,44.07644693333333)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
FS=((-W2+CX,-D2+CY),(W2+CX,-D2+CY)); FN=((W2+CX,D2+CY),(-W2+CX,D2+CY))
FE=((W2+CX,-D2+CY),(W2+CX,D2+CY)); FW=((-W2+CX,D2+CY),(-W2+CX,-D2+CY))

# Stage-5 plain openings: single-quad dark glazing (accent), simple trim frame,
# meeting rail/mullions only where documented. Outward normal from segment
# order (FS L->R, FN R->L, FE bottom->top, FW top->bottom), i.e. model centre,
# never merged-footprint centroid; install() resets Builder.c likewise.
# Replaces UVSculptor.win centroid-fan X/star triangulation.
def _pt(seg,t,along,h,off):
    a,b=seg; du,dv=b[0]-a[0],b[1]-a[1]; L=math.hypot(du,dv) or 1
    cu=a[0]+du*t+du/L*along+dv/L*off; cv=a[1]+dv*t+dv/L*along-du/L*off
    x,y=T(cu,cv); return [x,h,-y]
def _quad(s,seg,t,mat,a0,a1,h0,h1,off=0.07):
    s.B.g.quad(mat,_pt(seg,t,a0,h0,off),_pt(seg,t,a1,h0,off),_pt(seg,t,a1,h1,off),_pt(seg,t,a0,h1,off),u=1,v=1)
def _shape(s,seg,t,mat,outline,off=0.07):
    pts=[_pt(seg,t,a,h,off) for a,h in outline]
    for i in range(1,len(pts)-1): s.B.g.triangle(mat,pts[0],pts[i],pts[i+1])
def _arch_out(w,h0,h1):
    r=w/2; sp=h1-r; o=[(-r,h0),(r,h0),(r,sp)]
    for i in range(1,8):
        ang=math.pi*i/8; o.append((r*math.cos(ang),sp+r*math.sin(ang)))
    o.append((-r,sp)); return o
def win(s,seg,t,w,h0,h1,kind='sash',mat='accent',frame='trim'):
    if kind in ('arch','gothic'):
        def out(ww,hh0,hh1):
            if kind=='arch': return _arch_out(ww,hh0,hh1)
            r=ww/2; return [(-r,hh0),(r,hh0),(r,hh1-ww*0.55),(0,hh1),(-r,hh1-ww*0.55)]
        _shape(s,seg,t,frame,out(w+0.30,h0-0.07,h1+0.15),0.055)
        _shape(s,seg,t,mat,out(w,h0,h1),0.075)
        _quad(s,seg,t,frame,-0.035,0.035,h0,h1-w*0.38,0.09)
        if kind=='arch': _quad(s,seg,t,frame,-w/2,w/2,(h0+h1)/2-0.035,(h0+h1)/2+0.035,0.09)
        _quad(s,seg,t,frame,-w/2-0.15,w/2+0.15,h0-0.17,h0-0.03,0.09); return
    if kind in ('disc','oval'):
        hc=(h0+h1)/2; hh=(h1-h0)/2
        for ww,ry,mm,off in ((w+0.36,hh+0.18,frame,0.055),(w,hh,mat,0.075)):
            _shape(s,seg,t,mm,[(ww/2*math.cos(2*math.pi*i/20),hc+ry*math.sin(2*math.pi*i/20)) for i in range(20)],off)
        return
    _quad(s,seg,t,frame,-w/2-0.09,w/2+0.09,h0-0.08,h1+0.08,0.055)
    _quad(s,seg,t,mat,-w/2,w/2,h0,h1,0.075)
    if kind in ('sash','sashv'):
        _quad(s,seg,t,frame,-w/2,w/2,(h0+h1)/2-0.04,(h0+h1)/2+0.04,0.09)
        if kind=='sashv': _quad(s,seg,t,frame,-0.035,0.035,h0,h1,0.09)
    elif kind=='shop':
        n=max(1,int(w/1.15))
        for i in range(1,n): _quad(s,seg,t,frame,-w/2+w*i/n-0.035,-w/2+w*i/n+0.035,h0,h1,0.09)
        _quad(s,seg,t,frame,-w/2,w/2,h1-0.58,h1-0.50,0.09)
    elif kind=='door':
        _quad(s,seg,t,'accent',-w*0.32,w*0.32,h1-0.88,h1-0.20,0.09)
        if w>1.3: _quad(s,seg,t,frame,-0.04,0.04,h0,h1,0.095)
def panel(s,seg,t,w,h0,h1,mat='trim',off=0.06): _quad(s,seg,t,mat,-w/2,w/2,h0,h1,off)
def tri_panel(s,seg,t,w,h0,h1,mat='trim',off=0.10):
    _shape(s,seg,t,mat,[(-w/2,h0),(w/2,h0),(0,h1)],off)
def pediment(s,seg,t,w,h0,h1,mat='trim',off=0.12):
    tri_panel(s,seg,t,w,h0,h1,mat,off)
    for sgn in (-1,1):
        _shape(s,seg,t,mat,[(sgn*w/2,h0),(0,h1),(0,h1-0.22),(sgn*w/2,h0-0.22)],off+0.03)
    panel(s,seg,t,w+0.3,h0-0.28,h0,mat,off)
def band(s,u0,u1,v0,v1,h0,h1,mat='trim',off=0.06):
    for seg in (((u0,v0),(u1,v0)),((u1,v1),(u0,v1)),((u0,v1),(u0,v0)),((u1,v0),(u1,v1))):
        L=math.hypot(seg[1][0]-seg[0][0],seg[1][1]-seg[0][1]); _quad(s,seg,0.5,mat,-L/2,L/2,h0,h1,off)
def steps(s,seg,t,w=2.0,top=0.9,n=4):
    a,b=seg; du,dv=b[0]-a[0],b[1]-a[1]; L=math.hypot(du,dv) or 1
    pa,pb=T(*a),T(*b); yaw=math.atan2(-(pb[1]-pa[1])/L,(pb[0]-pa[0])/L)
    for i in range(n):
        hh=top*(n-i)/n; off=0.28+i*0.32
        cu=a[0]+du*t+dv/L*off; cv=a[1]+dv*t-du/L*off; x,y=T(cu,cv)
        s.B.g.box('trim',[x,hh/2,-y],[w,hh,0.36],yaw=yaw)
def brackets(s,seg,h,n=8,mat='trim'):
    a,b=seg; L=math.hypot(b[0]-a[0],b[1]-a[1])
    _quad(s,seg,0.5,mat,-L/2,L/2,h-0.54,h-0.40,0.06)
    for i in range(n):
        t=(i+0.5)/n; u=a[0]+(b[0]-a[0])*t; v=a[1]+(b[1]-a[1])*t
        s.box(u-0.10,u+0.10,v-0.10,v+0.10,h-0.52,h,mat=mat)
def rail(s,seg,h0,h1,n=9,mat='trim'):
    a,b=seg; L=math.hypot(b[0]-a[0],b[1]-a[1])
    _quad(s,seg,0.5,mat,-L/2,L/2,h1-0.09,h1,0.06)
    _quad(s,seg,0.5,mat,-L/2,L/2,h0,h0+0.09,0.06)
    for i in range(n):
        t=(i+0.5)/n; _quad(s,seg,t,mat,-0.035,0.035,h0,h1,0.06)
def dormer(s,u,v,face,h_base,w=1.0,h=1.5,depth=1.3,kind='sash'):
    if face in 'SN':
        v1=v+depth if face=='S' else v-depth
        s.walls(u-w/2,u+w/2,min(v,v1),max(v,v1),h_base,h_base+h,sides='EW'+face)
        s.roof_gable(u-w/2,u+w/2,min(v,v1),max(v,v1),h_base+h,h_base+h+w*0.5,axis='v',over=0.14)
        seg=((u-w/2,v),(u+w/2,v)) if face=='S' else ((u+w/2,v),(u-w/2,v))
    else:
        u1=u+depth if face=='W' else u-depth
        s.walls(min(u,u1),max(u,u1),v-w/2,v+w/2,h_base,h_base+h,sides='NS'+face)
        s.roof_gable(min(u,u1),max(u,u1),v-w/2,v+w/2,h_base+h,h_base+h+w*0.5,axis='u',over=0.14)
        seg=((u,v+w/2),(u,v-w/2)) if face=='W' else ((u,v-w/2),(u,v+w/2))
    win(s,seg,0.5,w*0.62,h_base+0.22,h_base+h-0.14,kind)
def frustum(s,u0,u1,v0,v1,h0,h1,inset,mat='roof',over=0.0):
    a=[(u0-over,v0-over),(u1+over,v0-over),(u1+over,v1+over),(u0-over,v1+over)]
    b=[(u0+inset,v0+inset),(u1-inset,v0+inset),(u1-inset,v1-inset),(u0+inset,v1-inset)]
    for k in range(4):
        p=[a[k],a[(k+1)%4],b[(k+1)%4],b[k]]; hs=[h0,h0,h1,h1]
        pts=[]
        for (u,v),h in zip(p,hs):
            x,y=T(u,v); pts.append([x,h,-y])
        s.B.g.quad(mat,*pts,u=3,v=2)
    return b
def dome(s,u,v,r,h0,h1,mat='roof',seg=20):
    rings=7
    for i in range(rings):
        a0=math.pi/2*i/rings; a1=math.pi/2*(i+1)/rings
        r0,r1=r*math.cos(a0),r*math.cos(a1)
        z0,z1=h0+(h1-h0)*math.sin(a0),h0+(h1-h0)*math.sin(a1)
        for k in range(seg):
            t0,t1=2*math.pi*k/seg,2*math.pi*(k+1)/seg
            pts=[]
            for rr,tt,zz in ((r0,t0,z0),(r0,t1,z0),(r1,t1,z1),(r1,t0,z1)):
                x,y=T(u+rr*math.cos(tt),v+rr*math.sin(tt)); pts.append([x,zz,-y])
            s.B.g.quad(mat,*pts,u=1,v=1)
def install(s): s.B.c=tuple(T(CX,CY))


def massing(s):
    s.walls(CX-W2,CX+W2,CY-D2,CY+D2,0,EAVE)  # inset in merged footprint
    band(s,CX-W2,CX+W2,CY-D2,CY+D2,EAVE,EAVE+0.55,'wall',0.10)
    s.box(CX-W2+1.0,CX+W2-1.0,CY-D2+1.0,CY+D2-1.0,EAVE+0.1,EAVE+0.4,mat='roof')
def openings(s):
    for t in (0.13,0.30,0.70,0.87): win(s,FE,t,1.5,4.55,7.7,'arch')
    win(s,FE,0.5,1.8,0.1,3.45,'door')
    for t in (0.16,0.34,0.66,0.84): win(s,FE,t,2.7,0.3,3.4,'shop')  # plate glass
    for t in (0.14,0.32,0.5,0.68,0.86): win(s,FN,t,1.4,4.55,7.7,'arch')
    for t in (0.3,0.7): win(s,FS,t,1.3,4.55,7.5,'arch')
    for t in (0.25,0.5,0.75):  # stage-6 rear (west) articulation
        win(s,FW,t,1.4,4.55,7.7,'arch'); win(s,FW,t,1.5,0.4,3.4,'shop')
    for t in (0.25,0.75): win(s,FN,t,1.6,0.4,3.4,'shop')
def refinement(s):
    # stage-6: twin ornate brick chevrons as 3D extruded false fronts (were flat pediments)
    for t in (0.25,0.75):
        cv=CY-D2+t*D; uf=CX+W2+0.62; ub=CX+W2-0.05
        tri=[(cv-4.0,7.95),(cv+4.0,7.95),(cv,TOTAL+0.35)]
        def P3(u,v,h):
            x,y=T(u,v); return [x,h,-y]
        s.B.g.triangle('wall',P3(uf,tri[0][0],tri[0][1]),P3(uf,tri[1][0],tri[1][1]),P3(uf,tri[2][0],tri[2][1]))
        for i in range(3):
            a,b=tri[i],tri[(i+1)%3]
            s.B.g.quad('wall',P3(ub,a[0],a[1]),P3(ub,b[0],b[1]),P3(uf,b[0],b[1]),P3(uf,a[0],a[1]),u=2,v=1)
        for w,base,apex,mat in ((6.6,8.3,TOTAL-0.05,'trim'),(5.2,8.56,TOTAL-0.38,'wall'),(3.6,8.82,TOTAL-0.75,'roof')):
            s.B.g.triangle(mat,P3(uf+0.03,cv-w/2,base),P3(uf+0.03,cv+w/2,base),P3(uf+0.03,cv,apex))
        disc=[P3(uf+0.06,cv+0.44*math.cos(2*math.pi*i/16),9.18+0.44*math.sin(2*math.pi*i/16)) for i in range(16)]
        for i in range(1,15): s.B.g.triangle('trim',disc[0],disc[i],disc[i+1])
        for k in range(11):  # dentil course under chevron
            v=cv-3.2+k*0.64; s.box(CX+W2+0.15,CX+W2+0.68,v-0.16,v+0.16,7.72,8.04,mat='trim')
        s.cone(CX+W2+0.3,cv,0.34,TOTAL-0.05,TOTAL+0.65,mat='trim',seg=4)  # apex finial
        panel(s,FE,t,8.8,EAVE-0.05,EAVE+0.38,'trim',0.22)  # banded ornament below chevron
    for v in (CY-D2+0.45,CY,CY+D2-0.45):  # abbreviated piers + brick finials
        s.box(CX+W2-0.32,CX+W2+0.34,v-0.36,v+0.36,4.35,EAVE+1.35,mat='wall')
        s.cone(CX+W2+0.02,v,0.46,EAVE+1.35,EAVE+2.05,mat='trim',seg=4)
    band(s,CX-W2,CX+W2,CY-D2,CY+D2,4.3,4.62,'trim',0.11)
    band(s,CX-W2,CX+W2,CY-D2,CY+D2,7.72,8.12,'trim',0.13)
def build():
    s=UVSculptor(PTS,T,_th); install(s); massing(s); openings(s); refinement(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Two-story commercial eave 8.2m/chevron top 10.6m from photo; Overture height 4.64m is merged average.',photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
