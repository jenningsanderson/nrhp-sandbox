#!/usr/bin/env python3
"""First Lapwai Bank (80001331), 302 W. 1st St., Lapwai, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-5).
1909 one-story frame/concrete bank, shingled hip-and-ridge roof overhanging filled eaves, faces east, inset entry porch right of center with horseshoe/'Islamic' corbelled arch + tall keystone, pebble-concrete spandrels/pilasters/frieze, two large 24-light-over-single-pane windows left of facade, corner pilasters. Roof tepee lost (not modeled). Photos from southeast/east + pre-1936 northeast with tepee.
MATCH: Rejected nearest 8f274ad3 (24.7 m, 17.4x8.6 m south block, east facade too narrow vs photo) for 22f2bc6d (25.0 m, 17.6x11.1 m north side of 1st St, east facade width matching photo two-window+porch rhythm); assumptive flagged, confidence medium-low. Rejected merged 4f27516a and small blocks.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0deg, model 17.6x11.1 m.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="80001331"; NAME='First Lapwai Bank'; GERS="22f2bc6d-7fef-4fde-ae4a-ca33643d55ea"
ANG=0; EAVE=3.7; TOTAL=6.0; W=17.6; D=11.1
WALL=[0.78, 0.7, 0.58, 1]; ROOF=[0.4, 0.35, 0.3, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="wood"
ANCHOR=(-116.80647267500001,46.403384599999995)
FOOTPRINTS=[
 {'gersId': '22f2bc6d-7fef-4fde-ae4a-ca33643d55ea', 'version': 5, 'outline': [[-116.8063563, 46.4034331], [-116.8065856, 46.4034368], [-116.8065891, 46.4033361], [-116.8063597, 46.4033324], [-116.8063563, 46.4034331]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000001c5b74579b335dc0dc4f21b2a33347402c5b35199f335dc05f002bd1a3334740d873e3279f335dc0e9656f84a0334740fe13b7659b335dc066b56565a03347401c5b74579b335dc0dc4f21b2a3334740",-116.80647267500001,46.403384599999995)
T,_th=uv_transform(ANG)
# model centre = footprint uv bbox centre + hand shift (inset for merged footprints)
_uv=[(x*math.cos(_th)+y*math.sin(_th),-x*math.sin(_th)+y*math.cos(_th)) for x,y in PTS]
OX=(max(p[0] for p in _uv)+min(p[0] for p in _uv))/2+(0)
OY=(max(p[1] for p in _uv)+min(p[1] for p in _uv))/2+(0)
U0,U1,V0,V1=OX-W/2,OX+W/2,OY-D/2,OY+D/2
CX,CY=OX,OY
S=((U0,V0),(U1,V0)); N=((U1,V1),(U0,V1)); E=((U1,V0),(U1,V1)); Wd=((U0,V1),(U0,V0))

# Stage-5 plain openings: single-quad dark glazing (accent), simple trim frame,
# meeting rail only on sash. Outward normal from segment order (S L->R, N R->L,
# E bottom->top, W top->bottom), i.e. model centre, never merged centroid.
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
def install(s):
    s.B.c=tuple(T(CX,CY))
    s.win=lambda seg,t,w,h0,h1,kind='rect',mat='accent': win(s,seg,t,w,h0,h1,('sash' if w<=2.0 else 'shop') if kind=='rect' else kind,mat)
    s.band=lambda u0,u1,v0,v1,h0,h1,mat='trim',off=0.06: band(s,u0,u1,v0,v1,h0,h1,mat,off)
    s.steps=lambda seg,t,w=2.0,top=0.9,n=4: steps(s,seg,t,w,top,n)
    s.rail=lambda seg,h0,h1,n=9: rail(s,seg,h0,h1,n)
    s.brackets=lambda seg,h,n=8: brackets(s,seg,h,n)
    s.dormer=lambda u,v,face,h_base,w=1.0,h=1.5,depth=1.3,kind='sash': dormer(s,u,v,face,h_base,w,h,depth,kind)

def build():
    s=UVSculptor(PTS,T,_th); install(s)
    def WIN(seg,ts,w,h0,h1,kind='rect'):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # stage-5: identity UNPROVEN/held; near-square documented bank inset east.
    BX0,BX1,BY0,BY1=U1-11.5,U1,V0+0.3,V1-0.3
    s.walls(BX0,BX1,BY0,BY1,0,EAVE)
    s.roof_hip(BX0,BX1,BY0,BY1,EAVE,TOTAL,inset=3.8,over=0.65)
    s.walls(U0,BX0-0.4,V0,V0+6.5,0,2.3,mat='trim')
    s.roof_shed_v(U0,BX0-0.4,V0,V0+6.5,2.3,2.9,over=0.15)
    WIN(((U0,V0),(BX0-0.4,V0)),[0.3,0.7],1.0,0.9,2.0)
    E2=((BX1,BY0),(BX1,BY1)); S2=((BX0,BY0),(BX1,BY0)); N2=((BX1,BY1),(BX0,BY1)); W2=((BX0,BY1),(BX0,BY0))
    WIN(E2,[0.22,0.45],1.9,0.9,3.1,'shop')
    panel(s,E2,0.78,2.3,0.15,3.55,mat='trim',off=0.05)
    s.win(E2,0.78,1.7,0.25,3.35,'arch')
    for i,dz in enumerate((0,0.45,0.9)):
        for sgn in (-1,1):
            vv=BY0+(BY1-BY0)*0.78+sgn*(1.15-i*0.22)
            s.box(BX1-0.05,BX1+0.38,vv-0.2,vv+0.2,2.55+dz,2.95+dz,mat='trim')
    s.box(BX1-0.05,BX1+0.42,BY0+(BY1-BY0)*0.78-0.22,BY0+(BY1-BY0)*0.78+0.22,3.35,4.05,mat='trim')
    WIN(S2,[0.25,0.5],1.9,0.9,3.1,'shop'); s.win(S2,0.8,1.5,0.25,3.2,'arch')
    WIN(N2,[0.25,0.5,0.75],0.9,1.5,2.7)
    WIN(W2,[0.3,0.55],0.9,1.5,2.7); s.win(W2,0.82,1.2,0.25,2.9,'door')
    for u,v in ((BX0,BY0),(BX1,BY0),(BX0,BY1),(BX1,BY1)):
        s.box(u-0.32,u+0.32,v-0.32,v+0.32,0,EAVE,mat='trim')
    s.band(BX0,BX1,BY0,BY1,3.35,3.7)
    s.steps(E2,0.78,w=2.2,top=0.55,n=3); s.steps(S2,0.8,w=2.0,top=0.55,n=3)
    s.chimney(BX0+0.8,BY1-0.8,4.2,6.5,0.7)  # NW chimney
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.7m/total 6.0m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
