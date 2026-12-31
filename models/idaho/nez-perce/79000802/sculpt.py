#!/usr/bin/env python3
"""Lewiston Methodist Church (79000802), 805 6th Ave., Lewiston, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-5).
Romanesque Revival massive reddish random-coursed sandstone church, square-planned hip-roofed, large parapeted gables on both streetside elevations (NE corner 6th Ave/8th St), outset buttressed battlemented towers flanking/joining at corner, round/round-arched/segmentally-arched openings stained glass, main entrance Sixth via steps square-arched inset porch square columns between towers. Photo corner view: twin crenellated towers, steep gable, arched windows.
MATCH: Chosen fea46392 v4 (score 90, point-in-footprint, 26.5x32.1 m); rejected 2a16594e east annex-scale block and named Truth Baptist. South/west streetside elevations modeled with towers/gables.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0deg, model 26.5x32.1 m.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="79000802"; NAME='Lewiston Methodist Church'; GERS="fea46392-1871-4808-882b-474c72d36df3"
ANG=0; EAVE=9.6; TOTAL=14.6; W=26.5; D=32.1
WALL=[0.55, 0.4, 0.3, 1]; ROOF=[0.36, 0.32, 0.29, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="stone"
ANCHOR=(-117.0212344,46.4147415)
FOOTPRINTS=[
 {'gersId': 'fea46392-1871-4808-882b-474c72d36df3', 'version': 4, 'outline': [[-117.0211356, 46.4148151], [-117.0210606, 46.4148146], [-117.0210593, 46.4149042], [-117.0214009, 46.4149065], [-117.021405, 46.4146162], [-117.0213379, 46.4146157], [-117.0213377, 46.4146305], [-117.0211382, 46.4146292], [-117.0211356, 46.4148151]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000900000001b221495a415dc0883144a918354740fc0e8f0e59415dc0a07312a518354740b5311b0959415dc08dfcb0941b354740b866e1a15e415dc0ec32fca71b35474023be13b35e415dc026b2c5241235474095aaa3995d415dc03ef493201235474000ebcc985d415dc04ab6ba9c12354740906c09545a415dc0bbfbd2911235474001b221495a415dc0883144a918354740",-117.0212344,46.4147415)
T,_th=uv_transform(ANG)
# model centre = footprint uv bbox centre + hand shift (inset for merged footprints)
_uv=[(x*math.cos(_th)+y*math.sin(_th),-x*math.sin(_th)+y*math.cos(_th)) for x,y in PTS]
OX=(max(p[0] for p in _uv)+min(p[0] for p in _uv))/2+(0)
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
    # Steep narrow parapeted gables on both streetsides rising clear of
    # a lowered hip; tall sandstone towers, small stone crenellation.
    s.walls(U0,U1,V0+1.6,V1,0,EAVE)
    s.roof_hip(U0,U1,V0+1.6,V1,EAVE,10.7,inset=9.5,over=0.35)
    for u,v in ((U0+2.2,V0+3.4),(U1-2.2,V0+3.4),(U0+2.2,V1-2.2)):
        s.walls(u-2.2,u+2.2,v-2.2,v+2.2,0,13.2)
        s.box(u-2.38,u+2.38,v-2.38,v+2.38,13.2,13.55,mat='wall')
        for du in (-1.85,-0.95,0,0.95,1.85):
            s.box(u+du-0.21,u+du+0.21,v-2.38,v-1.96,13.55,14.0,mat='wall')
            s.box(u+du-0.21,u+du+0.21,v+1.96,v+2.38,13.55,14.0,mat='wall')
            s.box(u-2.38,u-1.96,v+du-0.21,v+du+0.21,13.55,14.0,mat='wall')
            s.box(u+1.96,u+2.38,v+du-0.21,v+du+0.21,13.55,14.0,mat='wall')
    s.walls(CX-4.5,CX+4.5,V0+1.2,V0+3.4,0,11.9)
    s.roof_gable(CX-4.5,CX+4.5,V0+1.2,V0+3.4,11.9,TOTAL,axis='v',over=0.3)
    s.walls(U0-0.4,U0+1.8,CY-4.5,CY+4.5,0,11.9)
    s.roof_gable(U0-0.4,U0+1.8,CY-4.5,CY+4.5,11.9,TOTAL,axis='u',over=0.3)
    SF=((CX-4.5,V0+1.2),(CX+4.5,V0+1.2)); WF=((U0-0.4,CY+4.5),(U0-0.4,CY-4.5))
    s.win(SF,0.5,2.4,0.4,4.4,'arch'); WIN(SF,[0.16,0.84],1.2,2.2,6.6,'arch')
    s.win(SF,0.5,1.5,7.8,9.6,'disc'); s.win(SF,0.5,0.95,12.4,14.0,'arch')
    s.win(WF,0.5,2.2,1.2,5.8,'arch'); WIN(WF,[0.16,0.84],1.2,2.2,6.6,'arch')
    s.win(WF,0.5,1.5,7.8,9.6,'disc'); s.win(WF,0.5,0.95,12.4,14.0,'arch')
    WIN(Wd,[0.12,0.88],1.2,2.4,6.8,'arch')
    WIN(E,[0.35,0.6,0.85],1.2,2.4,6.8,'arch'); WIN(N,[0.3,0.55,0.8],1.2,2.4,6.8,'arch')
    for u in (U0+7,CX-7.5,CX+7.5,U1-7): s.box(u-0.4,u+0.4,V0+1.1,V0+2.1,0,8.6,mat='wall')
    for v in (V0+8,V1-8): s.box(U0-0.5,U0+0.5,v-0.4,v+0.4,0,8.6,mat='wall')
    for u in (CX-2.2,CX+2.2): s.column(u,V0+0.7,0,4.2,0.26)
    s.box(CX-2.8,CX+2.8,V0+0.3,V0+1.3,4.2,4.55,mat='trim')
    s.steps(SF,0.5,w=4.0,top=1.0,n=5)
    s.band(U0,U1,V0+1.6,V1,9.2,9.6)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 9.6m/total 14.6m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=6,wall_color_from_stage=6))
if __name__=="__main__":
    main()
