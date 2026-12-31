#!/usr/bin/env python3
"""Carnegie Library (100002548), 101 5th St., Lewiston, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-5).
Renaissance Revival Carnegie library, brick on basalt/concrete basement. North facade symmetrical, pedimented full-height central entrance bay projecting, Palladian entry round arch + fanlight flanked rectangular windows, Corinthian columns, entablature/fretwork/coiled brackets, three 1/1 windows each side with concrete hoods/keystones, basement windows below; east/west historic portion three windows, rear addition stepped back plainer brick/concrete, south addition T-shaped split-level with cantilevered pediment entry, chimney SW. Photos north facade, south/east/west elevations, aerial showing historic north + addition south. Photos PDF is a stub; photos are in Text PDF.
MATCH: Chosen 7cf9bcb4 v5 (score 90, point-in-footprint, 21.4x23.3 m). Historic north block modeled at full height; south addition demoted lower/plainer (merged historic+addition footprint flagged, historic portion not overscaled southward).
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0deg, model 21.4x10.0 m.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="100002548"; NAME='Carnegie Library'; GERS="7cf9bcb4-58a7-41d0-8b28-17cdb1b0237f"
ANG=0; EAVE=5.4; TOTAL=7.9; W=21.4; D=10.0
WALL=[0.70, 0.55, 0.40, 1]; ROOF=[0.35, 0.3, 0.26, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="brick"
ANCHOR=(-117.02660065,46.42017883125)
FOOTPRINTS=[
 {'gersId': '7cf9bcb4-58a7-41d0-8b28-17cdb1b0237f', 'version': 5, 'outline': [[-117.0265598, 46.4202796], [-117.0266448, 46.4202807], [-117.0266455, 46.4202543], [-117.0267381, 46.4202554], [-117.0267399, 46.420184], [-117.0267189, 46.4201837], [-117.0267208, 46.4201066], [-117.0266536, 46.4201058], [-117.0266544, 46.420071], [-117.0265441, 46.4200697], [-117.0265434, 46.4200951], [-117.0264834, 46.4200944], [-117.026481, 46.4201925], [-117.0264618, 46.4201923], [-117.0264604, 46.4202475], [-117.0265605, 46.4202487], [-117.0265598, 46.4202796]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000011000000da18e027b3415dc08696d0b8cb354740f126648cb4415dc0ebd10ac2cb3547407ac5538fb4415dc06f4095e4ca354740a943b813b6415dc0d47bcfedca354740e4ff441bb6415dc0b726dd96c8354740d96b30c3b5415dc0f9e75894c8354740df8728cbb5415dc0b8ea950dc635474086144db1b4415dc012eedf06c6354740d912a8b4b4415dc0bf7ff3e2c4354740b65906e6b2415dc030c50bd8c43547402dbb16e3b2415dc0dcda1dadc5354740c3386ee7b1415dc0cb9d3ea7c5354740c93d5dddb1415dc022c32adec8354740f965d58cb1415dc0f8437ddcc8354740e728f686b1415dc0e65c8aabca35474063b7cf2ab3415dc0e0579bb5ca354740da18e027b3415dc08696d0b8cb354740",-117.02660065,46.42017883125)
T,_th=uv_transform(ANG)
# model centre = footprint uv bbox centre + hand shift (inset for merged footprints)
_uv=[(x*math.cos(_th)+y*math.sin(_th),-x*math.sin(_th)+y*math.cos(_th)) for x,y in PTS]
OX=(max(p[0] for p in _uv)+min(p[0] for p in _uv))/2+(0)
OY=(max(p[1] for p in _uv)+min(p[1] for p in _uv))/2+(5.9)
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
    # Pedimented bay with steep pediment, light low hip behind it,
    # T split-level south addition in brick with sash on its side walls.
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_hip(U0,U1,V0,V1,EAVE,6.25,inset=5.6,over=0.30)
    s.walls(CX-4.0,CX+4.0,V1,V1+3.0,0,6.0)
    s.roof_gable(CX-4.0,CX+4.0,V1,V1+3.0,6.0,7.85,axis='v',over=0.30)
    pediment(s,((CX+4.0,V1+3.0),(CX-4.0,V1+3.0)),0.5,8.4,6.0,TOTAL,mat='trim')
    s.win(((CX+4.0,V1+3.0),(CX-4.0,V1+3.0)),0.5,0.55,6.45,7.0,'disc')
    s.walls(CX-5,CX+5,V0-8,V0,0,4.2)
    s.walls(U0+1.5,U1-1.5,V0-11.5,V0-8,0,3.6)
    s.box(CX-5.2,CX+5.2,V0-8.2,V0,4.2,4.45,mat='roof')
    s.box(U0+1.3,U1-1.3,V0-11.7,V0-7.8,3.6,3.85,mat='roof')
    s.win(((CX+4.0,V1+3.0),(CX-4.0,V1+3.0)),0.5,1.9,0.8,4.3,'arch')
    WIN(((CX+4.0,V1+3.0),(CX-4.0,V1+3.0)),[0.14,0.86],1.1,1.7,4.3)
    WIN(N,[0.1,0.22,0.34,0.66,0.78,0.9],1.25,1.7,4.3)
    WIN(N,[0.1,0.22,0.34,0.66,0.78,0.9],1.0,0.25,1.15)
    WIN(E,[0.3,0.55,0.8],1.25,1.7,4.3); WIN(Wd,[0.3,0.55,0.8],1.25,1.7,4.3)
    SA=((U0+1.5,V0-11.5),(U1-1.5,V0-11.5))
    s.win(SA,0.5,1.8,0.2,3.1,'door'); WIN(SA,[0.18,0.82],1.4,1.2,3.1)
    WIN(((CX-5,V0-8),(CX+5,V0-8)),[0.15,0.85],1.2,1.4,3.8)
    WIN(((CX+5,V0-8),(CX+5,V0)),[0.3,0.7],1.15,1.3,3.5)
    WIN(((CX-5,V0),(CX-5,V0-8)),[0.3,0.7],1.15,1.3,3.5)
    WIN(((U1-1.5,V0-11.5),(U1-1.5,V0-8)),[0.5],1.15,1.1,3.0)
    WIN(((U0+1.5,V0-8),(U0+1.5,V0-11.5)),[0.5],1.15,1.1,3.0)
    s.box(CX-2.2,CX+2.2,V0-13.2,V0-11.5,3.3,3.55,mat='trim')  # cantilevered entry slab
    pediment(s,((CX-2.2,V0-13.0),(CX+2.2,V0-13.0)),0.5,4.6,3.55,4.55,mat='trim')
    for u in (CX-1.7,CX+1.7): s.box(u-0.14,u+0.14,V0-12.6,V0-11.5,2.55,3.3,mat='trim')
    for u in (CX-3.4,CX+3.4): s.column(u,V1+2.6,0.6,5.85,0.3)
    s.brackets(((CX+4.0,V1+3.05),(CX-4.0,V1+3.05)),5.95,n=7)
    s.band(U0,U1,V0,V1,5.0,5.4); s.brackets(N,5.0,n=10)
    s.steps(((CX+4.0,V1+3.0),(CX-4.0,V1+3.0)),0.5,w=3.4,top=0.8,n=3)
    s.chimney(U0+3,V0-9,3.2,5.8,0.9)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.4m/total 7.9m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=6,wall_color_from_stage=6))
if __name__=="__main__":
    main()
