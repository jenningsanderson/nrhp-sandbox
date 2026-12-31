#!/usr/bin/env python3
"""Lewiston Depot (73000687), 13th and Main Sts., Lewiston, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-5).
Lewiston Depot, light pressed brick, two-story central block topped by squared Dutch-character gable, flanked by long one-story wings (baggage/storage, one originally open cart shelter), brick-columned portico to street at main entrance, trackside bay ticket/telegraph offices. Photos looking northwest + ca.1915: central block with steep gable/dormer, long wings, platform canopies.
MATCH: Chosen 4e45985f v3 (score 24.8, 15.2 m, 61.5x19.1 m axis -14deg, central outset + long wings in outline) nearest with matching depot form; rejected cc4175d8 larger merged block south and named police/fire blocks. Assumptive (no candidate >=34).
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -14deg, model 61.5x13.0 m.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="73000687"; NAME='Lewiston Depot'; GERS="4e45985f-a585-457c-82b0-915a94edf51f"
ANG=-14; EAVE=4.2; TOTAL=10.2; W=61.5; D=13.0
WALL=[0.72, 0.54, 0.38, 1]; ROOF=[0.35, 0.3, 0.26, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="brick"
ANCHOR=(-117.01607456111111,46.4187266)
FOOTPRINTS=[
 {'gersId': '4e45985f-a585-457c-82b0-915a94edf51f', 'version': 3, 'outline': [[-117.0161723, 46.4188327], [-117.016434, 46.4188779], [-117.0164745, 46.4187665], [-117.0162276, 46.4187238], [-117.0162313, 46.4187135], [-117.016111, 46.4186927], [-117.0161171, 46.4186759], [-117.0161244, 46.4186558], [-117.016085, 46.418649], [-117.0160777, 46.4186693], [-117.0160709, 46.418688], [-117.0159502, 46.4186671], [-117.0159467, 46.4186769], [-117.015696, 46.4186337], [-117.0156578, 46.418739], [-117.0159007, 46.4187809], [-117.0158958, 46.4187945], [-117.0161691, 46.4188416], [-117.0161723, 46.4188327]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000001300000078e68af708415dc0697f564f9c354740b82231410d415dc032c280ca9d354740f3ad0feb0d415dc0871403249a354740b9d27cdf09415dc04787d1bd98354740fbaa01ef09415dc065726a6798354740c6866ef607415dc077c9eeb897354740025a041008415dc0ca0f012c97354740baaaa22e08415dc0efa3648396354740323d618907415dc066c0594a9635474079ecc26a07415dc06baba3f496354740b57a3d4e07415dc0249d81919735474057d7fc5305415dc0a1342fe296354740aabe4e4505415dc09b8b64349735474065abcb2901415dc0724001ca9535474059bb928900415dc0a647533d99354740f29e5e8404415dc040d8ce9c9a3547403349d16f04415dc0519fe40e9b3547402bed1eea08415dc0271aff999c35474078e68af708415dc0697f564f9c354740",-117.01607456111111,46.4187266)
T,_th=uv_transform(ANG)
# model centre = footprint uv bbox centre + hand shift (inset for merged footprints)
_uv=[(x*math.cos(_th)+y*math.sin(_th),-x*math.sin(_th)+y*math.cos(_th)) for x,y in PTS]
OX=(max(p[0] for p in _uv)+min(p[0] for p in _uv))/2+(0)
OY=(max(p[1] for p in _uv)+min(p[1] for p in _uv))/2+(2.3)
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
    # Unsure-match cap stands; taller central block with a steep squared
    # Dutch gable (stepped shoulders) clear of the long low wings.
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_gable(U0,U1,V0,V1,EAVE,5.8,axis='u',over=0.7)
    s.walls(CX-7.5,CX+7.5,V0-0.6,V1+0.6,0,7.8)
    s.roof_gable(CX-7.5,CX+7.5,V0-0.6,V1+0.6,7.8,TOTAL,axis='v',over=0.5)
    tri_panel(s,((CX+7.5,V0-0.6),(CX-7.5,V0-0.6)),0.5,10.0,7.8,TOTAL,mat='wall',off=0.08)
    tri_panel(s,((CX-7.5,V1+0.6),(CX+7.5,V1+0.6)),0.5,10.0,7.8,TOTAL,mat='wall',off=0.08)
    for sgn in (-1,1):
        for v in (V0-0.6,V1+0.6):
            s.box(CX+sgn*5.0-1.5,CX+sgn*5.0+1.5,v-0.25,v+0.25,7.8,8.65,mat='wall')
            s.box(CX+sgn*3.6-1.1,CX+sgn*3.6+1.1,v-0.25,v+0.25,8.65,9.35,mat='wall')
    s.win(((CX+7.5,V0-0.6),(CX-7.5,V0-0.6)),0.5,1.0,8.35,9.75,'arch')
    WIN(S,[0.07,0.15,0.32],1.1,1.1,3.2); s.win(S,0.24,1.6,0.2,3.3,'door')
    s.win(S,0.68,1.6,0.2,3.3,'door'); WIN(S,[0.78,0.86,0.94],1.1,1.1,3.2)
    CF=((CX+7.5,V0-0.6),(CX-7.5,V0-0.6))
    WIN(CF,[0.18,0.36,0.64,0.82],1.2,1.1,3.4); WIN(CF,[0.18,0.36,0.5,0.64,0.82],1.1,4.9,7.1)
    s.win(CF,0.5,1.8,0.2,3.4,'door')
    for a,b in ((CX-6,CX-2.5),(CX+2.5,CX+6)):
        s.walls(a,b,V1,V1+1.6,0,3.6); s.roof_hip(a,b,V1,V1+1.6,3.6,4.4,inset=1.2,over=0.25)
        WIN(((a,V1+1.6),(b,V1+1.6)),[0.3,0.7],1.0,1.1,3.1)
    WIN(N,[0.12,0.3,0.7,0.88],1.1,1.1,3.2)
    s.box(U0+3,U1-3,V1+0.2,V1+3.2,3.4,3.65,mat='roof')
    for i in range(11): s.column(U0+4+i*(W-8)/10,V1+2.9,0,3.4,0.14)
    s.box(CX-4.5,CX+4.5,V0-4.6,V0-0.6,3.5,3.85,mat='roof')
    for u in (CX-4.1,CX-1.4,CX+1.4,CX+4.1): s.column(u,V0-4.2,0,3.5,0.26)
    s.band(CX-7.5,CX+7.5,V0-0.6,V1+0.6,7.5,7.8); s.chimney(CX+4.5,CY,8.2,10.65,0.9)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.2m/total 10.2m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=6,wall_color_from_stage=6))
if __name__=="__main__":
    main()
