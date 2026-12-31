#!/usr/bin/env python3
"""McCall District Administrative Site (91001892), Jct. of W. Lake and Mission Sts., McCall, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (SHPO PDF where NPS pdfhost placeholder). McCall District Administrative Site (8 contributing buildings); Section 7 Building A Hay Barn 1934, 96x40ft wood frame, white clapboard/green trim, corrugated metal gable roof, 10 casement windows north/11 south, sliding garage doors east/west ends, five-panel east door. Photo A viewed facing west: gable end, big X-braced sliding door, pedestrian door left. Model is the principal footprint building (Building A scale) only; other site buildings lie outside this footprint. Nomination amended county to Valley; tranche/match record county is Payette.
MATCH: Top candidate score 62.5, dist 7.5m, polygon-overlap 1.00, area 458.6m2; 30.2x16.8m bbox vs documented 29.3x12.2m barn (notch/addition in outline). Rejected smaller in-polygon candidates (142.9/25.9m2) as secondary site buildings.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0.0deg, model 30.2x16.8m centre offset (2.0,2.4) from anchor; front facade is -v side.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="91001892"; NAME='McCall District Administrative Site'; GERS="df4e9729-ca2c-4281-a9ea-7df50834df9d"
ANG=0.0; EAVE=4.2; TOTAL=7.6; W=30.23; D=16.80; CU=2.05; CV=2.38
WALL=[0.93, 0.91, 0.85, 1]; ROOF=[0.42, 0.5, 0.45, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="clapboard"
ANCHOR=(-116.106913125,44.909320000)
FOOTPRINTS=[
 {'gersId': 'df4e9729-ca2c-4281-a9ea-7df50834df9d', 'version': 1, 'outline': [[-116.1066954, 44.9094175], [-116.1070789, 44.9094175], [-116.1070789, 44.9092987], [-116.1070447, 44.9092987], [-116.1070447, 44.9092655], [-116.1068335, 44.9092655], [-116.1068335, 44.9092983], [-116.1066954, 44.9092983], [-116.1066954, 44.9094175]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000090000008e68f118d4065dc07e74eaca67744640de657561da065dc07e74eaca67744640de657561da065dc0cd6559e663744640736d03d2d9065dc0cd6559e663744640736d03d2d9065dc0c7f0d8cf6274464080272d5cd6065dc0c7f0d8cf6274464080272d5cd6065dc07a67fee2637446408e68f118d4065dc07a67fee2637446408e68f118d4065dc07e74eaca67744640",-116.106913125,44.909320000)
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
    # Building A hay barn at documented 96x40ft scale, steep gable (not hip slab)
    w2,d2=29.3/2,12.2/2
    s.walls(CU-w2,CU+w2,CV-d2,CV+d2,0,EAVE)
    s.roof_gable(CU-w2,CU+w2,CV-d2,CV+d2,EAVE,TOTAL,axis='u',over=0.5)
    F2=((CU-w2,CV-d2),(CU+w2,CV-d2)); B2=((CU+w2,CV+d2),(CU-w2,CV+d2))
    L2=((CU-w2,CV+d2),(CU-w2,CV-d2)); R2=((CU+w2,CV-d2),(CU+w2,CV+d2))
    for i in range(11): win(s,F2,(i+0.5)/11,1.35,1.30,3.30,'sashv',frame='roof')  # stage-6: 11 south casements, full-size/even
    for i in range(10): win(s,B2,(i+0.5)/10,1.35,1.30,3.30,'sashv',frame='roof')  # stage-6: 10 north casements
    for seg in (L2,R2):
        panel(s,seg,0.56,5.2,0.08,3.85,'trim',0.06)
        diag(s,seg,0.56,5.2,0.15,3.78,'roof',0.10)
        panel(s,seg,0.56,4.7,3.68,3.88,'roof',0.09); panel(s,seg,0.56,4.7,0.02,0.20,'roof',0.09)
        win(s,seg,0.56,1.05,4.65,6.0,'sash',frame='roof')
    win(s,R2,0.16,1.0,0.05,2.35,'door',mat='roof',frame='trim')
    band(s,CU-w2,CU+w2,CV-d2,CV+d2,0,0.45,'trim'); band(s,CU-w2,CU+w2,CV-d2,CV+d2,EAVE-0.22,EAVE,'roof')
    for u in (CU-w2,CU+w2):
        for v in (CV-d2,CV+d2): s.box(u-0.14,u+0.14,v-0.14,v+0.14,0,EAVE,mat='roof')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.2m/total 7.6m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
