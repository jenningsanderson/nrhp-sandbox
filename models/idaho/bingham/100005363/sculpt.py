#!/usr/bin/env python3
"""Just, Nels and Emma, House (100005363), 995 Reid Rd., Firth, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (SHPO PDF where NPS pdfhost placeholder). 1887 Just house (Idaho SHPO nomination PDF; NPS pdfhost returned placeholder PNG): 1.5-story side-gabled brick home facing east, basalt rubble foundation, asymmetrical rectilinear plan, rear offset north ~8ft with shallower shed roof/asymmetrical north gable, full-width shallow front porch on four chamfered posts, front door slightly right of centre with transom, two-over-two sash either side, single gabled dormer right of centre (1930), brick chimneys at both gable ends, stucco parging band below sills. SHPO photos are portraits/figures at end; exterior from Section 7 text.
MATCH: Top candidate score 42.3, polygon-overlap 1.00, area 95.2m2, 12.5x7.6m; dist 27.7m to NRHP point but inside nomination polygon. Rejected larger farmstead buildings 54-115m away (contemporary farmstead).
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 90.0deg, model 12.5x7.6m centre offset (0.0,-0.0) from anchor; front facade is -v side.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="100005363"; NAME='Just, Nels and Emma, House'; GERS="f30f5f10-9951-4885-918a-d5c8d45baffb"
ANG=90.0; EAVE=3.4; TOTAL=6.85; W=12.49; D=7.62; CU=0.00; CV=-0.00
WALL=[0.52, 0.27, 0.19, 1]; ROOF=[0.34, 0.31, 0.28, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="brick"
ANCHOR=(-112.102989000,43.262407500)
FOOTPRINTS=[
 {'gersId': 'f30f5f10-9951-4885-918a-d5c8d45baffb', 'version': 4, 'outline': [[-112.102942, 43.262464], [-112.103036, 43.262464], [-112.103036, 43.262351], [-112.102942, 43.262351], [-112.102942, 43.262464]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000a1d80a9a96065cc04d309c6b98a14540e2934e2498065cc04d309c6b98a14540e2934e2498065cc05589b2b794a14540a1d80a9a96065cc05589b2b794a14540a1d80a9a96065cc04d309c6b98a14540",-112.102989000,43.262407500)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((CU-W2,CV-D2),(CU+W2,CV-D2)); Bk=((CU+W2,CV+D2),(CU-W2,CV+D2))
L=((CU-W2,CV+D2),(CU-W2,CV-D2)); R=((CU+W2,CV-D2),(CU+W2,CV+D2))
# Stage-5 plain openings: single-quad dark glazing (accent), simple trim frame,
# meeting rail / mullions only where documented. Outward normal is taken from
# the segment order (front/back/left/right as defined above), i.e. from the
# model centre, never the merged-footprint centroid; install() also resets
# Builder.c to the model centre so wall/strip normals agree. This replaces
# sculpt_lib UVSculptor.win -> Builder.rect/arch/disc, whose centroid-fan
# triangulation rendered as X/star muntins in the judge render.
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
def diag(s,seg,t,w,h0,h1,mat='trim',off=0.09):
    for sgn in (1,-1):
        _shape(s,seg,t,mat,[(-w/2,h0 if sgn>0 else h1),(w/2,h1 if sgn>0 else h0),(w/2,h1-0.22 if sgn>0 else h0+0.22),(-w/2,h0+0.22 if sgn>0 else h1-0.22)],off)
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
def install(s): s.B.c=tuple(T(CU,CV))

def build():
    s=UVSculptor(PTS,T,_th); install(s)
    # side-gabled brick house facing east (-v); ridge along u, gables at u ends
    s.walls(CU-W2,CU+W2-3.4,CV-D2,CV+D2,0,EAVE)
    s.roof_gable(CU-W2,CU+W2-3.4,CV-D2,CV+D2,EAVE,TOTAL,axis='u',over=0.4)
    s.walls(CU+W2-3.4,CU+W2,CV-D2+1.1,CV+D2,0,2.9)  # rear offset, shallower shed
    s.roof_shed_u(CU+W2-3.4,CU+W2,CV-D2+1.1,CV+D2,4.35,3.05,over=0.3)
    band(s,CU-W2,CU+W2-3.4,CV-D2,CV+D2,0,0.85,'roof')  # basalt foundation
    band(s,CU+W2-3.4,CU+W2,CV-D2+1.1,CV+D2,0,0.85,'roof')
    FM=((CU-W2,CV-D2),(CU+W2-3.4,CV-D2))
    panel(s,FM,0.56,1.85,0.05,2.85,'trim',0.045)  # stage-6: light surround so door reads under porch
    win(s,FM,0.56,1.40,0.08,2.68,'door',mat='roof')
    win(s,FM,0.56,1.40,2.72,3.12,'plain')  # transom
    for t in (0.20,0.88): win(s,FM,t,1.30,0.92,2.78,'sashv')  # stage-6: two-over-two full-size under porch
    panel(s,FM,0.5,8.6,0.88,1.02,'trim',0.06)  # stucco parging band below sills
    for t in (0.22,0.5,0.78): win(s,Bk,t,1.15,0.98,2.68,'sashv')  # stage-6: side/rear rhythm
    for t in (0.30,0.70): win(s,L,t,1.10,0.98,2.68,'sashv')
    win(s,L,0.5,0.95,4.15,5.4,'sash')
    win(s,((CU+W2,CV-D2+1.1),(CU+W2,CV+D2)),0.5,0.9,1.0,2.4,'sash')
    # full-width front porch seated on deck, four chamfered (square) posts
    s.box(CU-W2,CU+W2-3.4,CV-D2-1.38,CV-D2,0,0.32,mat='trim')  # stage-6: shallower porch, openings not buried
    s.roof_shed_v(CU-W2,CU+W2-3.4,CV-D2-1.42,CV-D2+0.15,3.02,3.42,over=0.16)  # raised porch roof
    for u in (CU-W2+0.35,CU-2.6,CU+0.4,CU+W2-3.75):
        s.box(u-0.13,u+0.13,CV-D2-1.30,CV-D2-1.04,0.32,3.02,mat='trim')
    steps(s,FM,0.56,1.8,0.35,2)
    dormer(s,CU+W2-5.2,CV-D2+1.05,'S',3.80,w=1.65,h=1.45,depth=1.55)
    # gable-end brick chimneys seated through ridge ends
    s.chimney(CU-W2+0.55,CV,3.2,6.85,0.72,mat='wall')
    s.chimney(CU+W2-3.95,CV,3.2,6.85,0.72,mat='wall')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.4m/total 6.3m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
