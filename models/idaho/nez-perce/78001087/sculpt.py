#!/usr/bin/env python3
"""St. Stanislaus Catholic Church (78001087), 633 5th Ave., Lewiston, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-5).
Gothic basalt church, 48 ft (14.6 m) octagonal bell tower domical roof with cross, abbreviated cruciform plan gabled transepts, all first-story and belfry openings Gothic arches, abbreviated buttresses at corners and demarcating three side bays, dormers in nave roof, round window front. Photo front from south: tower center, steep nave gable, statue niche right of entry (niche modeled, statue not).
MATCH: Chosen 07970f67 v1 (score 51.9, name 'Saint Stanislaus', cruciform 14.5x32.6 m) exact-name; rejected d0eb1e1d merged 872 m2 complex east and 7b681162 west block.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0deg, model 14.5x32.6 m.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="78001087"; NAME='St. Stanislaus Catholic Church'; GERS="07970f67-80c6-4662-93d6-28db889125ea"
ANG=0; EAVE=7.8; TOTAL=14.6; W=14.5; D=32.6
WALL=[0.3, 0.26, 0.24, 1]; ROOF=[0.32, 0.3, 0.28, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="stone"
ANCHOR=(-117.02385477,46.41592949)
FOOTPRINTS=[
 {'gersId': '07970f67-80c6-4662-93d6-28db889125ea', 'version': 1, 'outline': [[-117.0239267, 46.4157594], [-117.0237956, 46.4157596], [-117.023796, 46.4158924], [-117.0237578, 46.4158924], [-117.0237583, 46.4160543], [-117.0237719, 46.416054], [-117.0239218, 46.4160541], [-117.0239465, 46.416054], [-117.023946, 46.4158873], [-117.0239271, 46.4158874], [-117.0239267, 46.4157594]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b0000001480da0388415dc09600a19a373547407af2fadd85415dc0c07f4e9c37354740a471a8df85415dc0d55350f63b35474098816f3f85415dc0d55350f63b3547408c60884185415dc01aee6d44413547401544937a85415dc05cafe94141354740552a4def87415dc0f06ec04241354740a296e65688415dc05cafe94141354740aeb7cd5488415dc02f2988cb3b3547403dff870588415dc0c4e85ecc3b3547401480da0388415dc09600a19a37354740",-117.02385477,46.41592949)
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
    # Tall narrow octagonal tower (48 ft total) joined to the nave;
    # front gable kept below the belfry so the tower reads tall.
    s.walls(U0+1.2,U1-1.2,V0+5.5,V1,0,EAVE)
    s.roof_gable(U0+1.2,U1-1.2,V0+5.5,V1,EAVE,10.9,axis='v',over=0.45)
    s.walls(U0,U1,V1-9,V1-3.5,0,6.8)
    s.roof_gable(U0,U1,V1-9,V1-3.5,6.8,9.8,axis='u',over=0.4)
    s.walls(CX-4.6,CX+4.6,V0,V0+6.5,0,7.8)
    s.roof_gable(CX-4.6,CX+4.6,V0,V0+6.5,7.8,9.5,axis='v',over=0.4)
    s.cyl(CX,V0+3.4,2.35,7.4,12.9,mat='wall',seg=8)
    s.cyl(CX,V0+3.4,2.48,10.05,10.25,mat='trim',seg=8)
    s.cyl(CX,V0+3.4,2.58,12.72,12.96,mat='trim',seg=8)
    FF=((CX-4.6,V0),(CX+4.6,V0))
    s.win(FF,0.5,2.0,0.3,4.2,'gothic')
    s.win(FF,0.16,0.9,1.4,3.8,'gothic'); s.win(FF,0.84,0.9,1.4,3.8,'gothic')
    s.win(FF,0.68,0.7,2.2,4.0,'gothic',mat='trim')
    s.win(FF,0.5,1.5,5.2,6.7,'disc')
    WIN(((U1-1.2,V0+5.5),(U1-1.2,V1)),[0.22,0.45,0.68],1.1,2.0,5.8,'gothic')
    WIN(((U0+1.2,V1),(U0+1.2,V0+5.5)),[0.32,0.55,0.78],1.1,2.0,5.8,'gothic')
    s.win(((CX-1.6,V0+1.10),(CX+1.6,V0+1.10)),0.5,1.0,10.5,12.6,'gothic')
    s.win(((CX+2.32,V0+1.8),(CX+2.32,V0+5.0)),0.5,0.95,10.5,12.6,'gothic')
    s.win(((CX-2.32,V0+5.0),(CX-2.32,V0+1.8)),0.5,0.95,10.5,12.6,'gothic')
    s.cone(CX,V0+3.4,2.62,12.9,14.15,mat='roof',seg=8)
    s.box(CX-0.09,CX+0.09,V0+3.31,V0+3.49,14.1,TOTAL,mat='trim')
    s.box(CX-0.5,CX+0.5,V0+3.31,V0+3.49,14.36,14.52,mat='trim')
    for u in (U0+1.2,U1-1.2):
        for v in (V0+7,V0+12,V0+17,V0+22): s.box(u-0.45,u+0.45,v-0.45,v+0.45,0,5.6,mat='wall')
    s.dormer(U1-1.6,CY+5,'E',7.9,w=1.2,h=1.3,depth=1.5)
    s.dormer(U0+1.6,CY+5,'W',7.9,w=1.2,h=1.3,depth=1.5)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.8m/total 14.6m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=6,wall_color_from_stage=6))
if __name__=="__main__":
    main()
