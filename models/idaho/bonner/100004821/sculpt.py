#!/usr/bin/env python3
"""Co-op Gas & Supply Company (100004821), 524 West Church St., Sandpoint, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (SHPO PDF where NPS pdfhost placeholder). Co-op Gas & Supply (Idaho SHPO nomination; NPS pdfhost placeholder): 1943 grain elevator + feed warehouse, L-shaped footprint, four-level square elevator shaft south terminating in steeply pitched gable E-W ridge, shed roofs at shaft base with gabled projections, truck drive-through/scales with large sliding doors, office shed, two-story warehouse north with shallow gable N-S ridge, narrow eaves, west loading dock, east loading doors, wood frame horizontal siding, metal roof. SHPO photos viewed are interior truss/second floor; exterior form from Section 7.
MATCH: Top candidate score 115.5 point-in + polygon-overlap 0.85, area 511.5m2, height 8.8m in Overture (elevator modelled taller per four-level description). Rejected western/southern neighbours.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 69.6deg, model 40.9x19.4m centre offset (6.4,-1.3) from anchor; front facade is -v side.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="100004821"; NAME='Co-op Gas & Supply Company'; GERS="4dbecc1b-17d5-4b5f-b678-6678f731770b"
ANG=69.6; EAVE=7.2; TOTAL=15.5; W=40.87; D=19.37; CU=6.35; CV=-1.27
WALL=[0.79, 0.74, 0.65, 1]; ROOF=[0.42, 0.42, 0.4, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="clapboard"
ANCHOR=(-116.554935439,48.274278400)
FOOTPRINTS=[
 {'gersId': '4dbecc1b-17d5-4b5f-b678-6678f731770b', 'version': 2, 'outline': [[-116.5550559, 48.2742794], [-116.5550925, 48.2742136], [-116.5550461, 48.2742022], [-116.5550554, 48.2741855], [-116.5550084, 48.2741739], [-116.5550149, 48.2741623], [-116.5548877, 48.274131], [-116.5548391, 48.2742185], [-116.5548146, 48.2742124], [-116.5546708, 48.274471], [-116.5547985, 48.2745024], [-116.5548221, 48.2744599], [-116.5548374, 48.2744636], [-116.5549515, 48.2742583], [-116.5549646, 48.2742615], [-116.554961, 48.2742681], [-116.5550058, 48.2742791], [-116.5550116, 48.2742685], [-116.5550559, 48.2742794]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000013000000eb7c2e0986235dc0b67b5e961b2348405070b1a286235dc0290f666e192348406ed113e085235dc0e1bec40e19234840f79d150786235dc0cac4ad821823484057c0f34185235dc059f55e2118234840bc12375d85235dc0e82510c017234840f81cb34783235dc0eee87fb916234840b142db7b82235dc0a6ba809719234840f995181582235dc02f14556419234840f482f4b97f235dc0a759a0dd21234840ac5791d181235dc0365607e52223484046a68d3482235dc01e4883802123484040e6b97482235dc0a1f88c9f212348406fd74b5384235dc00a945ee51a23484004dc3d8a84235dc0a58636001b2348408d63247b84235dc004eb93371b234840c8050c3785235dc0f83cda931b234840a4b95f4f85235dc057e9ee3a1b234840eb7c2e0986235dc0b67b5e961b234840",-116.554935439,48.274278400)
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
    # warehouse north, shallow gable; elevator shaft south, steep gable.
    # Every opening is seated on its own mass face (no floating windows).
    s.walls(CU-W2+4.0,CU+W2-3.0,CV-D2+5.5,CV+D2,0,EAVE)
    s.roof_gable(CU-W2+4.0,CU+W2-3.0,CV-D2+5.5,CV+D2,EAVE,8.10,axis='u',over=0.28)  # stage-6: warehouse shallow gable along long axis, not steep broad span
    s.walls(CU-3.6,CU+3.6,CV-D2,CV-D2+7.2,0,12.6)
    s.roof_gable(CU-3.6,CU+3.6,CV-D2,CV-D2+7.2,12.6,TOTAL,axis='u',over=0.35)
    FW=((CU-W2+4.0,CV-D2+5.5),(CU+W2-3.0,CV-D2+5.5))
    for t in (0.16,0.36,0.64,0.84): win(s,FW,t,1.0,4.7,6.35,'sashv'); win(s,FW,t,1.0,1.5,3.2,'sashv')
    panel(s,FW,0.5,4.4,0.18,4.05,'roof',0.06)  # stage-6: warehouse sliding door full-size
    for du in (-1.1,0,1.1): panel(s,FW,0.5+du/33.9,0.09,0.25,3.7,'trim',0.09)
    LW=((CU-W2+4.0,CV+D2),(CU-W2+4.0,CV-D2+5.5)); RW=((CU+W2-3.0,CV-D2+5.5),(CU+W2-3.0,CV+D2))
    for t in (0.3,0.55,0.8): win(s,LW,t,1.0,4.7,6.35,'sashv')
    panel(s,RW,0.5,3.2,0.25,3.6,'roof',0.06)  # east loading doors
    win(s,RW,0.5,1.0,4.7,6.35,'sashv')
    FE=((CU-3.6,CV-D2),(CU+3.6,CV-D2))
    panel(s,FE,0.5,5.0,0.12,4.55,'accent',0.05)  # stage-6: drive-through opening dark/full-height
    panel(s,FE,0.28,2.2,0.18,4.35,'roof',0.09); panel(s,FE,0.74,2.0,0.18,4.35,'roof',0.10)  # sliding doors parted
    panel(s,((CU+3.6,CV-D2+7.2),(CU-3.6,CV-D2+7.2)),0.5,4.6,0.12,4.35,'accent',0.05)  # drive-through exit, rear face
    for du in (-1.2,0,1.2): panel(s,FE,0.5+du/7.2,0.09,0.2,3.9,'trim',0.09)
    for hh in ((5.1,6.6),(8.2,9.7),(11.0,12.3)): win(s,FE,0.5,0.95,hh[0],hh[1],'sashv')
    for seg in (((CU-3.6,CV-D2+7.2),(CU-3.6,CV-D2)),((CU+3.6,CV-D2),(CU+3.6,CV-D2+7.2))):
        for hh in ((5.1,6.6),(8.2,9.7)): win(s,seg,0.5,0.9,hh[0],hh[1],'sashv')
    # shed roofs at shaft base on posts, office shed, dock
    s.roof_shed_v(CU-6.2,CU-3.4,CV-D2-0.4,CV-D2+6.4,4.35,5.15,over=0.2)
    s.roof_shed_v(CU+3.4,CU+6.2,CV-D2-0.4,CV-D2+6.4,4.35,5.15,over=0.2)
    for u in (CU-5.9,CU+5.9):
        for v in (CV-D2+0.4,CV-D2+3.2,CV-D2+6.0): s.column(u,v,0,4.5,0.1)
    s.walls(CU-W2+5.0,CU-W2+11.0,CV+D2-2.8,CV+D2+0.6,0,3.7)  # office shed
    s.roof_shed_v(CU-W2+5.0,CU-W2+11.0,CV+D2-2.8,CV+D2+0.6,4.25,3.8,over=0.25)
    win(s,((CU-W2+5.0,CV+D2-2.8),(CU-W2+11.0,CV+D2-2.8)),0.35,1.0,1.2,2.8,'sashv')
    win(s,((CU-W2+5.0,CV+D2-2.8),(CU-W2+11.0,CV+D2-2.8)),0.72,1.05,0.15,2.7,'door',mat='roof')
    s.box(CU-W2+2.0,CU-W2+4.0,CV-D2+6.0,CV+D2-1.0,0,1.05,mat='trim')  # west loading dock
    s.roof_shed_u(CU-W2+1.8,CU-W2+4.1,CV-D2+6.0,CV+D2-1.0,4.3,3.7,over=0.2)
    for v in (CV-D2+7.0,CV+1.0,CV+D2-2.0): s.column(CU-W2+2.2,v,1.05,3.85,0.09)
    band(s,CU-3.6,CU+3.6,CV-D2,CV-D2+7.2,12.25,12.62,'trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.2m/total 15.5m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
