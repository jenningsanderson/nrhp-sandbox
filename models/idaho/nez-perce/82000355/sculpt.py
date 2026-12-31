#!/usr/bin/env python3
"""Lewiston City Hall (82000355), 207 3rd. St., Lewiston, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-5).
1909 two-story commercial city hall 42x85 ft (12.8x25.9 m), two shades finish brick street side, two large bays corner+central pilasters rosy orange brick, stepped metal cornice, corbel tables contrasting brick, upper pair double-hung sash per bay denticulated pale surrounds/lintels, recessed pale panels below sills; street level wooden fronts, left double display windows plate glass + mezzanine lights + recessed entry, right bay similar 1920s fire-dept remodel. Photos from southeast/east-southeast (POLICE sign, fire engine).
MATCH: Chosen 8d2f8814 v1 (score 90, point-in-footprint) but footprint 31.6x15.2 m is merged row segment; historic building inset at documented 25.9x13.5 m, east remainder demoted. Rejected parallel strip segments 0e8bb6df/a9955d5b north/south (segmented grouping).
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0deg, model 25.9x13.5 m.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="82000355"; NAME='Lewiston City Hall'; GERS="8d2f8814-69ce-4e65-a7a7-00c39949ce1a"
ANG=0; EAVE=7.6; TOTAL=8.75; W=25.9; D=13.5
WALL=[0.60, 0.32, 0.20, 1]; ROOF=[0.30, 0.28, 0.26, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="brick"
ANCHOR=(-117.02980017142856,46.42226954285714)
FOOTPRINTS=[
 {'gersId': '8d2f8814-69ce-4e65-a7a7-00c39949ce1a', 'version': 1, 'outline': [[-117.0299661, 46.4223055], [-117.0299727, 46.4222158], [-117.0297137, 46.422205], [-117.0295723, 46.4221991], [-117.0295606, 46.4223211], [-117.0299066, 46.4223369], [-117.0299092, 46.4223034], [-117.0299661, 46.4223055]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000800000046dfeef6ea415dc0e1b54b1b0e36474076919d12eb415dc05f6dd62a0b364740906f4ad4e6415dc0959a3dd00a36474085573783e4415dc04873bf9e0a36474002902452e4415dc09374289e0e364740d03b5ffde9415dc06fb2b2220f3647405ff64608ea415dc0abfead090e36474046dfeef6ea415dc0e1b54b1b0e364740",-117.02980017142856,46.42226954285714)
T,_th=uv_transform(ANG)
# model centre = footprint uv bbox centre + hand shift (inset for merged footprints)
_uv=[(x*math.cos(_th)+y*math.sin(_th),-x*math.sin(_th)+y*math.cos(_th)) for x,y in PTS]
OX=(max(p[0] for p in _uv)+min(p[0] for p in _uv))/2+(-2.4)
OY=(max(p[1] for p in _uv)+min(p[1] for p in _uv))/2+(0)
U0,U1,V0,V1=OX-W/2,OX+W/2,OY-D/2,OY+D/2
CX,CY=OX,OY
S=((U0,V0),(U1,V0)); N=((U1,V1),(U0,V1)); E=((U1,V0),(U1,V1)); Wd=((U0,V1),(U0,V0))

# Plain openings: single-quad dark glazing (accent), simple trim frame,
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
    # Too-big (merged row) cap stands; dark inset flat roof behind a
    # brick parapet, pale stepped cornice/corbel/panels vs rosy brick.
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.box(U0+0.35,U1-0.35,V0+0.35,V1-0.35,EAVE-0.18,EAVE+0.08,mat='roof')
    s.band(U0,U1,V0,V1,EAVE,EAVE+0.35,mat='wall')
    s.band(U0-0.12,U1+0.12,V0-0.12,V1+0.12,EAVE+0.35,EAVE+0.65,mat='trim')
    s.walls(U1,U1+5.4,V0,V1,0,5.4)
    s.box(U1+0.3,U1+5.1,V0+0.3,V1-0.3,5.22,5.48,mat='roof')
    s.band(U1,U1+5.4,V0,V1,5.4,5.85,mat='wall')
    WIN(((U1,V0),(U1+5.4,V0)),[0.3,0.7],1.3,1.2,3.4)
    WIN(((U1+5.4,V1),(U1,V1)),[0.3,0.7],1.3,1.2,3.4)
    s.win(((U1+5.4,V0),(U1+5.4,V1)),0.5,1.3,0.2,2.9,'door')
    for u in (U1+0.3,U1+5.1): s.box(u-0.3,u+0.3,V0-0.25,V0+0.25,0,5.4,mat='wall')
    WIN(S,[0.17,0.32,0.68,0.83],1.6,4.5,6.9)
    for t in (0.17,0.32,0.68,0.83): panel(s,S,t,1.7,3.9,4.45,mat='trim',off=0.08)
    for t in (0.02,0.5,0.98): panel(s,S,t,0.72,5.55,7.05,mat='trim',off=0.30)
    s.win(S,0.16,4.6,0.8,3.5,'shop'); s.win(S,0.16,3.6,3.55,3.95,'shop')
    s.win(S,0.78,4.8,0.2,3.5,'shop'); s.win(S,0.4,1.6,0.2,3.4,'door')
    WIN(N,[0.25,0.5,0.75],1.4,4.5,6.9)
    for u in (U0+0.5,CX,U1-0.5): s.box(u-0.55,u+0.55,V0-0.28,V0+0.28,0,EAVE+0.5,mat='wall')
    s.band(U0,U1,V0,V1,3.95,4.35,mat='trim'); s.band(U0,U1,V0,V1,7.12,7.52,mat='trim')
    s.brackets(((U0,V0-0.3),(U1,V0-0.3)),7.5,n=12)
    s.box(CX-2.2,CX+2.2,V0-0.35,V0+0.35,EAVE+0.65,EAVE+1.15,mat='trim')
    for u in (U0+0.8,U1-0.8): s.box(u-0.9,u+0.9,V0-0.35,V0+0.35,EAVE+0.65,EAVE+0.95,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.6m/total 8.75m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=6,wall_color_from_stage=6))
if __name__=="__main__":
    main()
