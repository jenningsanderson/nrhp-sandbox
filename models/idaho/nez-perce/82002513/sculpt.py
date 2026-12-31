#!/usr/bin/env python3
"""Garfield School (82002513), 2912 5th Ave., Lewiston, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-5).
1910 two-story Colonial Revival school on raised concrete basement, two-story bowed bays either side of parapeted central bay, red brick massive squared grey stucco pilasters, single-light double-hung sash white frames fixed eight-light transoms, double-sloped hipped roof well past walls enclosed white eaves, outset one-story porch massive columns ground entrance, slant bay above porch pent roof figure-four brackets, segmental-arch lintels central/rear bays. Photos from north/northeast: bowed window bays, central porch, parapet crest.
MATCH: Chosen 385626f5 v4 (score 32.2, 7.8 m, 26.7x15.8 m incl south porch outset) nearest with matching bowed-bay/porch outline; assumptive just below 34. Rejected small south blocks 07dab1ea/6899cd8d (porch/steps scale).
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0deg, model 26.7x13.0 m.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="82002513"; NAME='Garfield School'; GERS="385626f5-5dd8-4227-8b4a-71d8da2f5de8"
ANG=0; EAVE=8.6; TOTAL=11.2; W=26.7; D=13.0
WALL=[0.58, 0.32, 0.24, 1]; ROOF=[0.38, 0.34, 0.3, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="brick"
ANCHOR=(-116.9906023375,46.4153599875)
FOOTPRINTS=[
 {'gersId': '385626f5-5dd8-4227-8b4a-71d8da2f5de8', 'version': 4, 'outline': [[-116.9906719, 46.4153375], [-116.9906722, 46.4153125], [-116.9905328, 46.4153116], [-116.9905325, 46.4153367], [-116.9904296, 46.4153361], [-116.9904281, 46.4154526], [-116.9907751, 46.4154547], [-116.9907765, 46.4153382], [-116.9906719, 46.4153375]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000090000003ce41c2b673f5dc0b5a679c7293547409c035f2c673f5dc05c8fc2f5283547406167afe3643f5dc021d335ee2835474002486de2643f5dc00eaac3c029354740623fd532633f5dc0912cbbbb2935474086a28a2c633f5dc0e304018d2d3547403b0cf7db683f5dc018bc9e9e2d3547404d49d6e1683f5dc0c7e358cd293547403ce41c2b673f5dc0b5a679c729354740",-116.9906023375,46.4153599875)
T,_th=uv_transform(ANG)
# model centre = footprint uv bbox centre + hand shift (inset for merged footprints)
_uv=[(x*math.cos(_th)+y*math.sin(_th),-x*math.sin(_th)+y*math.cos(_th)) for x,y in PTS]
OX=(max(p[0] for p in _uv)+min(p[0] for p in _uv))/2+(0)
OY=(max(p[1] for p in _uv)+min(p[1] for p in _uv))/2+(1.3)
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
    # stage-5: unsure cap honest; bowed bays reduced, slant bay added.
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_hip(U0,U1,V0,V1,EAVE,TOTAL,inset=4.4,over=0.8)
    for cxb in (U0+5.2,U1-5.2):
        s.cyl(cxb,V0+1.5,2.6,0,8.2,mat='wall',seg=16)
        for da in (-1.6,0,1.6):
            vv=V0+1.5-math.sqrt(2.6**2-da**2)
            seg=((cxb+da-0.55,vv),(cxb+da+0.55,vv))
            s.win(seg,0.5,1.0,1.6,4.0); s.win(seg,0.5,1.0,5.0,7.6)
    s.walls(CX-4.2,CX+4.2,V0-0.4,V0+1.2,0,8.9)
    CF=((CX-4.2,V0-0.4),(CX+4.2,V0-0.4))
    s.win(CF,0.5,2.2,0.9,3.6,'door'); WIN(CF,[0.18,0.82],1.3,1.4,3.8,'arch'); WIN(CF,[0.12,0.88],1.2,5.2,7.8)
    for u in (CX-4.5,CX+4.5,U0+1.2,U1-1.2): s.box(u-0.42,u+0.42,V0-0.55,V0+0.15,0,8.6,mat='trim')
    s.box(CX-4.8,CX+4.8,V0-3.4,V0-0.2,3.9,4.3,mat='trim')
    for u in (CX-4.2,CX-1.5,CX+1.5,CX+4.2): s.column(u,V0-3.0,0,3.9,0.34)
    s.steps(((CX-4.2,V0-3.4),(CX+4.2,V0-3.4)),0.5,w=3.2,top=0.9,n=4)
    s.prism([(CX-2.6,V0-0.2),(CX+2.6,V0-0.2),(CX+1.9,V0-1.9),(CX-1.9,V0-1.9)],4.3,7.6,mat='wall',cap='trim')
    WIN(((CX-1.9,V0-1.9),(CX+1.9,V0-1.9)),[0.22,0.5,0.78],0.95,5.0,7.3)
    s.box(CX-3.0,CX+3.0,V0-2.3,V0,7.6,7.95,mat='roof')
    s.brackets(((CX-2.6,V0-2.0),(CX+2.6,V0-2.0)),7.6,n=5)
    s.box(CX-3.4,CX+3.4,V0-0.7,V0+0.9,8.9,9.7,mat='trim')
    s.walls(CX-3.5,CX+3.5,V1,V1+1.2,0,8.2)
    WIN(((CX+3.5,V1+1.2),(CX-3.5,V1+1.2)),[0.25,0.5,0.75],1.2,5.0,7.6,'arch')
    WIN(E,[0.35,0.65],1.3,5.0,7.6); WIN(Wd,[0.35,0.65],1.3,5.0,7.6); WIN(N,[0.15,0.85],1.3,5.0,7.6)
    WIN(S,[0.12,0.3,0.7,0.88],1.1,0.2,1.0)
    s.band(U0,U1,V0,V1,8.25,8.6); s.brackets(((CX-4.2,V0-0.75),(CX+4.2,V0-0.75)),8.75,n=6)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.6m/total 11.2m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
