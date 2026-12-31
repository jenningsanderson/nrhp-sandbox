#!/usr/bin/env python3
"""Nave Apartments (78001085), 600 block of 8th St., Lewiston, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-5).
Three-story stone/brick Swiss Chalet apartment block, dark brown sandstone; symmetrical facade centered second/third-story rustic wood balconies flanked by 2.5-story bays with bracketed gables, shed dormer, abbreviated left wing gabled with balconies, diamond-pattern windows flanking doors, exposed rafters overhanging eaves. Nomination dims 80x120 ft conflict with footprint 21.1x13.3 m — footprint scale governs, not overscaled. Photo front from southwest: steep gable, balconies, grouped windows, two chimneys.
MATCH: Chosen e3c9e800 v4 (score 39.7, 0.3 m) top with margin; rejected 1c624b53 south block and small neighbors. Text/footprint dimension discrepancy flagged.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0deg, model 21.1x13.3 m.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="78001085"; NAME='Nave Apartments'; GERS="e3c9e800-4667-4485-a55d-400520b5dbb4"
ANG=0; EAVE=9.2; TOTAL=13.0; W=21.1; D=13.3
WALL=[0.38, 0.27, 0.19, 1]; ROOF=[0.22, 0.19, 0.17, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="stone"
ANCHOR=(-117.02183945,46.413898366666665)
FOOTPRINTS=[
 {'gersId': 'e3c9e800-4667-4485-a55d-400520b5dbb4', 'version': 4, 'outline': [[-117.0218267, 46.4138626], [-117.0217087, 46.4138624], [-117.0217083, 46.4139761], [-117.0219829, 46.4139766], [-117.0219834, 46.4138564], [-117.0218267, 46.4138561], [-117.0218267, 46.4138626]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000070000007fabd09b65415dc0ce041e73f93447407a22e3ac63415dc0a4857071f934474050a335ab63415dc0ae69392bfd3447408f24f72a68415dc096276b2ffd3447408303102d68415dc0c29e1b3ff93447407fabd09b65415dc00360973cf93447407fabd09b65415dc0ce041e73f9344740",-117.02183945,46.413898366666665)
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
    # Documented asymmetry, abbreviated left (east) wing; openings sit
    # on the projecting bay faces themselves, not the wall behind them.
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis='u',over=0.85)
    s.walls(U0+2.2,U0+6.4,V0-1.1,V0,0,7.6)
    s.roof_gable(U0+2.2,U0+6.4,V0-1.1,V0,7.6,10.8,axis='v',over=0.5)
    s.walls(U1-5.2,U1-1.6,V0-0.45,V0,0,6.4)
    s.roof_gable(U1-5.2,U1-1.6,V0-0.45,V0,6.4,8.6,axis='v',over=0.45)
    s.win(S,0.5,1.4,0.3,2.9,'door')
    s.win(S,0.43,0.7,1.7,2.6,'disc'); s.win(S,0.57,0.7,1.7,2.6,'disc')
    BF=((U0+2.2,V0-1.1),(U0+6.4,V0-1.1)); AF=((U1-5.2,V0-0.45),(U1-1.6,V0-0.45))
    for h0,h1 in ((1.2,2.9),(4.0,5.8),(6.9,8.55)): WIN(BF,[0.32,0.68],1.15,h0,h1)
    for h0,h1 in ((1.2,2.9),(4.0,5.8)): WIN(AF,[0.32,0.68],1.15,h0,h1)
    WIN(((U0+6.4,V0-1.1),(U0+6.4,V0)),[0.5],0.85,4.0,5.8)
    WIN(((U1-5.2,V0),(U1-5.2,V0-0.45)),[0.5],0.7,4.0,5.8)
    s.brackets(((U0+2.2,V0-1.35),(U0+6.4,V0-1.35)),7.55,n=5)
    s.brackets(((U1-5.2,V0-0.7),(U1-1.6,V0-0.7)),6.35,n=5)
    WIN(S,[0.44,0.56],1.2,4.0,5.8); WIN(S,[0.44,0.56],1.2,6.9,8.7)
    WIN(E,[0.35,0.65],1.1,4.0,5.8); WIN(Wd,[0.35,0.65],1.1,4.0,5.8); WIN(N,[0.3,0.5,0.7],1.1,4.0,5.8)
    for z in (3.55,6.45):
        s.box(CX-2.3,CX+2.3,V0-1.5,V0,z,z+0.28,mat='roof')
        s.rail(((CX-2.2,V0-1.45),(CX+2.2,V0-1.45)),z+0.28,z+1.15,n=9)
        s.brackets(((CX-2.3,V0-1.2),(CX+2.3,V0-1.2)),z,n=5)
    s.box(U1-5.0,U1-1.8,V0-1.35,V0-0.45,3.55,3.8,mat='roof')
    s.rail(((U1-5.0,V0-1.3),(U1-1.8,V0-1.3)),3.8,4.65,n=7)
    s.brackets(((U0,V0-0.75),(U1,V0-0.75)),9.1,n=13)
    s.dormer(CX,V0+1.6,'S',9.4,w=3.2,h=1.4,depth=1.9)
    s.chimney(U0+4,CY,10.2,13.6,0.95); s.chimney(U1-4,CY,10.2,13.6,0.95)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 9.2m/total 13.0m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=6,wall_color_from_stage=6))
if __name__=="__main__":
    main()
