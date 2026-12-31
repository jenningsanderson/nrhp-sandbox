#!/usr/bin/env python3
"""US Post Office--Wallace Main (89000137), 403 Cedar St., Wallace, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-5).
Classical Revival post office, buff brick, sandstone trim, flat tar roof, raised basement. South front: projecting three-bay central salient rising above single-bay end wings, centered entry with 5 concrete steps, double doors, 10-light transom, flanking 10/15 sash, wings 6/6 sash; loading dock east set back 47 ft opening front with marquee, two-story rear/east wing (part mid-1960s) three bays 2/4 sash; west facade 1+4+3 bays; square chimney east. Photos front/side with dock canopy right.
MATCH: Chosen dc344914 (name 'Wallace Post Office', L-shaped 36.7x28.2 m) by exact-name identity and L form (main block west, dock/rear wing east-north), rejecting nearer unnamed blocks c754cafe/46c707b6/0ab396fb/0b5eb9ae west/south (neighboring Cedar St buildings, no dock L). NRHP point is offset west of the named footprint. Main block modeled at front-block scale; dock/rear wing secondary, addition demoted.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0deg, model 23.1x19.3 m.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="89000137"; NAME='US Post Office--Wallace Main'; GERS="dc344914-c364-49ef-8a9c-d3b78a2967f1"
ANG=0; EAVE=5.2; TOTAL=8.0; W=23.1; D=19.3
WALL=[0.82, 0.72, 0.55, 1]; ROOF=[0.35, 0.33, 0.3, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="brick"
ANCHOR=(-115.926625,47.472665425)
FOOTPRINTS=[
 {'gersId': 'dc344914-c364-49ef-8a9c-d3b78a2967f1', 'version': 2, 'outline': [[-115.9263442, 47.4727888], [-115.9268305, 47.4727912], [-115.9268314, 47.4727109], [-115.9268139, 47.4727108], [-115.9268158, 47.4725373], [-115.9265096, 47.4725358], [-115.9265086, 47.4726247], [-115.926346, 47.4726239], [-115.9263442, 47.4727888]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000b7f52e3949fb5cc021f5e85784bc4740dc9bdf3051fb5cc016eb0a6c84bc4740faf9a53451fb5cc03bfb6fca81bc47409b7e3feb50fb5cc0a63b99c981bc4740a19a37f350fb5cc0f0d12c1a7cbc474086dbebee4bfb5cc03898970d7cbc47409e1dbaea4bfb5cc012e456f77ebc4740f2b1bb4049fb5cc06ce7a0f07ebc4740b7f52e3949fb5cc021f5e85784bc4740",-115.926625,47.472665425)
T,_th=uv_transform(ANG)
# model centre = footprint uv bbox centre + hand shift (inset for merged footprints)
_uv=[(x*math.cos(_th)+y*math.sin(_th),-x*math.sin(_th)+y*math.cos(_th)) for x,y in PTS]
OX=(max(p[0] for p in _uv)+min(p[0] for p in _uv))/2+(-5.65)
OY=(max(p[1] for p in _uv)+min(p[1] for p in _uv))/2+(-4.45)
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
    # stage-5: salient projects/rises; rear/east wing articulated.
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.box(U0-0.2,U1+0.2,V0-0.2,V1+0.2,EAVE,EAVE+0.35,mat='trim')
    s.walls(U0+5.5,U1-5.5,V0-1.6,V0,0,6.9)
    s.box(U0+5.3,U1-5.3,V0-1.8,V0,6.9,7.4,mat='trim')
    s.walls(U0,U1+12.2,V1-0.8,V1+8.6,0,7.0)
    s.box(U0-0.2,U1+12.4,V1-1.0,V1+8.8,7.0,7.35,mat='trim')
    s.walls(U1,U1+12.2,V0+9.7,V1+8.6,0,6.6)
    SF=((U0+5.5,V0-1.6),(U1-5.5,V0-1.6))
    s.win(SF,0.5,1.8,0.9,3.9,'door'); WIN(SF,[0.18,0.82],1.4,1.4,4.6); s.win(SF,0.5,1.6,4.15,4.75)
    WIN(S,[0.1,0.9],1.3,1.4,3.9); WIN(S,[0.1,0.3,0.7,0.9],1.0,0.25,0.85)
    WIN(Wd,[0.08,0.32,0.44,0.56,0.68,0.84,0.91,0.97],1.0,1.4,3.9)
    s.win(((U1+1,V0+9.7),(U1+11,V0+9.7)),0.5,7.5,0.2,3.6,'shop')
    WIN(((U1+12.2,V1+8.6),(U0,V1+8.6)),[0.18,0.38,0.58],1.2,3.8,6.2)
    WIN(((U1+12.2,V1+8.6),(U0,V1+8.6)),[0.18,0.38,0.58],1.2,1.2,3.2)
    WIN(((U1+12.2,V0+9.7),(U1+12.2,V1+8.6)),[0.3,0.6],1.2,3.8,6.2)
    for u in (U0+5.7,U1-5.7): s.box(u-0.3,u+0.3,V0-1.85,V0-1.35,0,6.9,mat='trim')
    for u in (CX-1.6,CX+1.6): s.box(u-0.16,u+0.16,V0-1.95,V0-1.63,3.2,3.9,mat='trim')
    s.steps(SF,0.5,w=3.0,top=0.9,n=5)
    s.box(U1+0.4,U1+12.0,V0+8.6,V0+9.9,3.7,4.05,mat='trim')
    for u in (U1+1.2,U1+6.2,U1+11.2): s.column(u,V0+8.85,0,3.7,0.16)
    s.box(U1+0.6,U1+11.8,V0+8.9,V0+9.7,0,0.55,mat='trim')
    s.band(U0,U1,V0,V1,4.55,4.8); s.band(U0,U1,V0,V1,0,0.9,mat='trim')
    s.chimney(U1+6,V1+4,6.4,TOTAL,1.1)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.2m/total 7.4m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
