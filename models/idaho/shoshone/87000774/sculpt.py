#!/usr/bin/env python3
"""Murray Masonic Hall (87000774), Main St. between Second and Third, Murray, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-5).
Two-and-a-half-story frame Masonic hall, rectangular 24x36 ft (7.3x11.0 m), south side of Main St east of Bedroom Gold Mine Bar, separated ~3 ft, board walkway. Gable roof narrow eaves, metal roofing. Front: first story four uneven bays, pilasters, pent roof on curvilinear brackets, narrow left stair doorway (boarded, transom), two glazed bays flanking main entrance; upper facade four evenly spaced 2/2 sash with keystone lintels, smaller segmentally-arched attic window center, shiplap, false front incorporating gable peak, five pairs brackets under shallow cornice. Photo view from NW: dark hall beside white gabled neighbor.
MATCH: Chosen 66791db1 v2 (score 34.7, 5.3 m) top candidate, but it is a merged 33.4x14.2 m row footprint; historic hall inset at documented 7.3x11.0 m at the east end nearest the NRHP point, remainder demoted low (merged flagged, do not overscale). Rejected 8af2711b (34.3x15.4 m block east, neighbor row) and small 4106c112.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -13deg, model 7.3x11.0 m.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="87000774"; NAME='Murray Masonic Hall'; GERS="66791db1-8a18-4307-a75e-8bc31704b2aa"
ANG=-13; EAVE=7.6; TOTAL=10.6; W=7.3; D=11.0
WALL=[0.30, 0.23, 0.18, 1]; ROOF=[0.4, 0.38, 0.36, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="wood"
ANCHOR=(-115.85770741666666,47.62652835)
FOOTPRINTS=[
 {'gersId': '66791db1-8a18-4307-a75e-8bc31704b2aa', 'version': 2, 'outline': [[-115.8576736, 47.6265562], [-115.857923, 47.6265966], [-115.857962, 47.6264877], [-115.8575308, 47.6264177], [-115.8574867, 47.6265412], [-115.8576684, 47.6265707], [-115.8576736, 47.6265562]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000700000020a9cf1fe4f65cc0930d5afe32d047401edfde35e8f65cc07464405134d047407dcd72d9e8f65cc0526cbbbf30d047400454ddc8e1f65cc0599187742ed047405150e50fe1f65cc05dcc858032d047400234000ae4f65cc0e090fc7733d0474020a9cf1fe4f65cc0930d5afe32d04740",-115.85770741666666,47.62652835)
T,_th=uv_transform(ANG)
# model centre = footprint uv bbox centre + hand shift (inset for merged footprints)
_uv=[(x*math.cos(_th)+y*math.sin(_th),-x*math.sin(_th)+y*math.cos(_th)) for x,y in PTS]
OX=(max(p[0] for p in _uv)+min(p[0] for p in _uv))/2+(12.0)
OY=(max(p[1] for p in _uv)+min(p[1] for p in _uv))/2+(1.6)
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
    # stage-5: dark hall inset east in merged row; demoted remainder articulated.
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis='v',over=0.25)
    s.walls(U0-8.3,U0-0.3,V0+0.8,V1-0.3,0,5.4,mat='trim')  # white gabled neighbour
    s.roof_gable(U0-8.3,U0-0.3,V0+0.8,V1-0.3,5.4,7.0,axis='v',over=0.3,gable='trim')
    WIN(((U0-0.3,V1-0.3),(U0-8.3,V1-0.3)),[0.3,0.7],1.1,1.4,3.4)
    s.win(((U0-0.3,V1-0.3),(U0-8.3,V1-0.3)),0.5,1.1,0.2,2.9,'door')
    s.walls(U0-25.5,U0-8.6,V0+1.5,V1-1.2,0,3.8,mat='trim')
    s.roof_shed_v(U0-25.5,U0-8.6,V0+1.5,V1-1.2,4.4,3.8,over=0.2)
    WIN(((U0-8.6,V1-1.2),(U0-25.5,V1-1.2)),[0.18,0.42,0.66,0.88],1.1,1.2,3.0)
    for u in (U0-12,U0-17,U0-22): s.box(u-0.25,u+0.25,V1-1.45,V1-0.95,0,3.8,mat='wall')
    WIN(N,[0.18,0.4,0.62,0.84],1.0,4.4,6.6)
    for t in (0.18,0.4,0.62,0.84):
        u=U1-t*W; s.box(u-0.65,u+0.65,V1-0.05,V1+0.22,6.6,6.9,mat='trim')
    s.box(U0-0.1,U1+0.1,V1-0.15,V1+0.18,7.6,9.0,mat='wall')  # false front
    tri_panel(s,((U1,V1+0.18),(U0,V1+0.18)),0.5,7.3,9.0,TOTAL,mat='wall',off=0.02)
    s.win(((U1,V1+0.18),(U0,V1+0.18)),0.5,0.8,8.0,9.2,'arch')
    s.win(N,0.12,1.0,0.2,2.9,'door'); WIN(N,[0.38,0.78],1.7,0.7,3.1); s.win(N,0.58,1.2,0.2,2.9,'door')
    WIN(E,[0.35,0.65],0.9,4.4,6.4)
    for u in (U0+0.2,CX,U1-0.2): s.box(u-0.18,u+0.18,V1-0.08,V1+0.2,0,7.6,mat='trim')
    s.box(U0-0.15,U1+0.15,V1-0.1,V1+0.55,3.55,3.8,mat='roof')
    s.brackets(((U1,V1+0.5),(U0,V1+0.5)),3.55,n=5)
    s.band(U0,U1,V0,V1,7.35,7.6); s.brackets(((U1,V1+0.25),(U0,V1+0.25)),7.5,n=5)
    s.box(U0-0.3,U1+0.3,V1+0.55,V1+1.7,0,0.18,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.6m/total 10.6m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
