#!/usr/bin/env python3
"""Children's Home Finding and Aid Society of North Idaho (07000090), 1805 19th Ave., Lewiston, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-5).
Hurlbut Mansion (1906, Kirtland Cutter), Colonial Revival brick veneer on basalt foundation, 2.5 stories + partial basement, square massing incl porch, reduced rear wing, hipped roof with balustraded deck, two-story gabled wings west/south, Ionic entablature, Palladian dormers N/W/E, three large brick chimneys, north monumental two-story portico four fluted Ionic columns + inset balconied porch. Site has four buildings; only mansion modeled, rear wing demoted. Photo looking southwest at mansion; cottage/annex separate.
MATCH: Chosen 0cd656b9 v4 (score 26.9, 13.1 m, 15.8x24.1 m) nearest; north square portion modeled as mansion, south rear wing demoted. Rejected 27559876 east block, dd8a7360 large south annex block, f848c613 west cottage-scale block. Assumptive (no candidate >=34), complex flagged.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0deg, model 15.8x15.0 m.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="07000090"; NAME="Children's Home Finding and Aid Society of North Idaho"; GERS="0cd656b9-ffbf-41d9-b8b5-7dc6d949fc92"
ANG=0; EAVE=8.2; TOTAL=11.0; W=15.8; D=15.0
WALL=[0.55, 0.3, 0.22, 1]; ROOF=[0.32, 0.3, 0.28, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="brick"
ANCHOR=(-117.00605011,46.401611009999996)
FOOTPRINTS=[
 {'gersId': '0cd656b9-ffbf-41d9-b8b5-7dc6d949fc92', 'version': 4, 'outline': [[-117.0059795, 46.4015981], [-117.0059526, 46.4015977], [-117.0059487, 46.401732], [-117.0061525, 46.4017348], [-117.0061546, 46.4016616], [-117.0061332, 46.4016613], [-117.0061374, 46.4015182], [-117.0060312, 46.4015167], [-117.0060304, 46.4015452], [-117.005981, 46.4015445], [-117.0059795, 46.4015981]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b000000923cd7f761405dc060d1089167334740e094038761405dc00dd3ad8d673347400afda77661405dc0dbe044f46b334740799274cd64405dc022d5c10b6c334740146e43d664405dc08e07b6a569334740de5a817c64405dc0d0c831a36933474014121f8e64405dc0d8dfc8f2643347405cb0afd062405dc020a633e66433474009b254cd62405dc0d2ee46d5653347406fd921fe61405dc0c0b167cf65334740923cd7f761405dc060d1089167334740",-117.00605011,46.401611009999996)
T,_th=uv_transform(ANG)
# model centre = footprint uv bbox centre + hand shift (inset for merged footprints)
_uv=[(x*math.cos(_th)+y*math.sin(_th),-x*math.sin(_th)+y*math.cos(_th)) for x,y in PTS]
OX=(max(p[0] for p in _uv)+min(p[0] for p in _uv))/2+(0)
OY=(max(p[1] for p in _uv)+min(p[1] for p in _uv))/2+(4.5)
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
    # stage-5: mansion only of complex (cap honest); rear wing articulated.
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_hip(U0,U1,V0,V1,EAVE,10.6,inset=4.2,over=0.5)
    s.walls(U0+1.5,U1-2.5,V0-8.6,V0,0,6.4)
    s.roof_hip(U0+1.5,U1-2.5,V0-8.6,V0,6.4,8.2,inset=3.0,over=0.4)
    RW=((U0+1.5,V0-8.6),(U1-2.5,V0-8.6))
    WIN(RW,[0.22,0.5,0.78],1.1,1.2,3.2); WIN(RW,[0.22,0.5,0.78],1.1,4.2,6.0)
    WIN(((U1-2.5,V0-8.6),(U1-2.5,V0)),[0.35,0.65],1.0,1.2,3.2)
    s.walls(CX-2.6,CX+2.6,V0-10.2,V0-8.6,0,5.6)
    s.roof_gable(CX-2.6,CX+2.6,V0-10.2,V0-8.6,5.6,7.4,axis='v',over=0.3)
    WIN(((CX-2.6,V0-10.2),(CX+2.6,V0-10.2)),[0.3,0.7],1.0,1.2,3.2)
    s.walls(U0-2.2,U0+1.0,CY-3,CY+3,0,6.8)
    s.roof_gable(U0-2.2,U0+1.0,CY-3,CY+3,6.8,8.8,axis='u',over=0.3)
    WIN(((U0-2.2,CY+3),(U0-2.2,CY-3)),[0.3,0.7],1.1,1.2,3.4)
    WIN(((U0-2.2,CY+3),(U0-2.2,CY-3)),[0.3,0.7],1.1,4.4,6.4)
    s.win(N,0.5,1.6,0.4,3.2,'door'); WIN(N,[0.16,0.34,0.66,0.84],1.2,1.2,3.4); WIN(N,[0.16,0.34,0.5,0.66,0.84],1.2,4.6,6.8)
    WIN(E,[0.25,0.5,0.75],1.2,1.2,3.4); WIN(E,[0.25,0.5,0.75],1.2,4.6,6.8)
    for u in (U0+1.6,U0+5.4,U1-5.4,U1-1.6): s.column(u,V1+1.7,0,7.9,0.34)
    s.box(U0+0.6,U1-0.6,V1+0.2,V1+2.5,7.9,8.5,mat='trim')
    s.box(U0+0.8,U1-0.8,V1,V1+2.4,4.15,4.4,mat='trim')
    s.rail(((U1-0.8,V1+2.3),(U0+0.8,V1+2.3)),4.4,5.3,n=12)
    s.dormer(CX,V1-1.2,'N',8.4,w=2.6,h=1.6,depth=1.8,kind='arch')
    s.dormer(U1-1.2,CY,'E',8.4,w=2.2,h=1.5,depth=1.8,kind='arch')
    s.dormer(U0+1.2,CY,'W',8.4,w=2.2,h=1.5,depth=1.8,kind='arch')
    s.box(CX-3.5,CX+3.5,CY-2.5,CY+2.5,10.35,10.6,mat='trim')
    s.rail(((CX-3.5,CY-2.5),(CX+3.5,CY-2.5)),10.6,11.0,n=10)
    s.rail(((CX+3.5,CY+2.5),(CX-3.5,CY+2.5)),10.6,11.0,n=10)
    s.rail(((CX-3.5,CY+2.5),(CX-3.5,CY-2.5)),10.6,11.0,n=7)
    s.rail(((CX+3.5,CY-2.5),(CX+3.5,CY+2.5)),10.6,11.0,n=7)
    for u,v in ((U0+3,V0+3),(U1-3,CY),(CX,V1-3.5)): s.chimney(u,v,8.6,11.5,1.0)
    s.band(U0,U1,V0,V1,7.8,8.2); s.band(U0,U1,V0,V1,0,0.8,mat='roof')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.2m/total 11.0m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
