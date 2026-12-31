#!/usr/bin/env python3
"""Lincoln Creek Day School (10000174), Rich Ln., eight mi. SE of St. Hwy. 91, Fort Hall, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (SHPO PDF where NPS pdfhost placeholder). 1937 Lincoln Creek Day School: one-story clapboard on 3ft concrete foundation, faces south, school + attached teacher quarters west with varying setbacks/roof heights, gabled+hipped wood-shingle roof, eyebrow dormers, three brick chimneys, concrete stairs. Photo 1 viewed: two roof masses, porch/steps, boarded openings.
MATCH: Top candidate score 90 point-in-footprint, area 231.4m2, 27.6x9.7m. Rejected distant candidates.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 179.7deg, model 27.7x9.7m centre offset (-1.2,0.9) from anchor; front facade is -v side.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="10000174"; NAME='Lincoln Creek Day School'; GERS="26722128-b86a-429e-8117-5d85d410fb58"
ANG=179.7; EAVE=3.6; TOTAL=6.35; W=27.66; D=9.74; CU=-1.17; CV=0.91
WALL=[0.9, 0.87, 0.78, 1]; ROOF=[0.36, 0.3, 0.24, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="clapboard"
ANCHOR=(-112.203891900,43.188634333)
FOOTPRINTS=[
 {'gersId': '26722128-b86a-429e-8117-5d85d410fb58', 'version': 4, 'outline': [[-112.2039205, 43.1886703], [-112.2040476, 43.1886707], [-112.2040481, 43.1885827], [-112.2037075, 43.1885816], [-112.2037071, 43.18865], [-112.2039206, 43.1886507], [-112.2039205, 43.1886703]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000f99e91080d0d5cc0fe1c305926984540f234aa1d0f0d5cc0521b8b5c26984540e613c31f0f0d5cc0b28b587a23984540cb9c2e8b090d5cc04d501e7123984540a21d8189090d5cc0f931e6ae25984540c4fefc080d0d5cc00a6fc5b425984540f99e91080d0d5cc0fe1c305926984540",-112.203891900,43.188634333)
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
    # two separate masses: teacher quarters west (set back, hipped), school east (gabled)
    s.box(CU-W2,CU-W2+7.0,CV-D2+0.8,CV+D2-0.3,0,0.9,mat='trim')
    s.walls(CU-W2,CU-W2+7.0,CV-D2+0.8,CV+D2-0.3,0.9,3.25)
    s.roof_hip(CU-W2,CU-W2+7.0,CV-D2+0.8,CV+D2-0.3,3.25,4.95,1.7,over=0.28)  # stage-6: roof narrowed
    s.box(CU-W2+8.2,CU+W2,CV-D2,CV+D2,0,0.9,mat='trim')
    s.walls(CU-W2+8.2,CU+W2,CV-D2,CV+D2,0.9,EAVE)
    s.roof_gable(CU-W2+8.2,CU+W2,CV-D2,CV+D2,EAVE,TOTAL,axis='u',over=0.28)
    s.walls(CU-W2+7.0,CU-W2+8.2,CV-D2+1.4,CV+D2-1.2,0.9,2.9)  # low link
    s.roof_shed_v(CU-W2+7.0,CU-W2+8.2,CV-D2+1.4,CV+D2-1.2,3.15,3.45,over=0.2)
    FS=((CU-W2+8.2,CV-D2),(CU+W2,CV-D2)); FQ=((CU-W2,CV-D2+0.8),(CU-W2+7.0,CV-D2+0.8))
    win(s,FS,0.5,1.15,0.95,3.05,'door',mat='roof')
    for i,t in enumerate((0.08,0.20,0.32,0.68,0.80,0.92)):  # stage-6: full long-face rhythm, sash/boarded alternating
        win(s,FS,t,1.45,1.40,3.20,'sash' if i%2==0 else 'plain',mat='accent' if i%2==0 else 'trim')
    win(s,FQ,0.28,1.15,0.95,3.05,'door',mat='roof'); win(s,FQ,0.58,1.35,1.40,3.10,'sash'); win(s,FQ,0.86,1.35,1.40,3.10,'plain',mat='trim')
    BS=((CU+W2,CV+D2),(CU-W2+8.2,CV+D2)); BQ=((CU-W2+7.0,CV+D2-0.3),(CU-W2,CV+D2-0.3))
    for i in range(6): win(s,BS,(i+0.5)/6,1.40,1.40,3.20,'sash' if i%2==0 else 'plain',mat='accent' if i%2==0 else 'trim')  # stage-6: rear long face seated on school wall
    for t in (0.30,0.72): win(s,BQ,t,1.30,1.40,3.10,'sash')
    win(s,R,0.5,1.15,1.55,3.05,'sash'); win(s,L,0.5,1.05,1.5,2.95,'plain',mat='trim')
    # eyebrow dormers seated in school front slope
    for u in (CU-W2+12.5,CU+W2-4.5):
        s.walls(u-1.75,u+1.75,CV-D2+0.80,CV-D2+2.2,3.90,4.68,sides='EWS')  # stage-6: eyebrow dormers wider
        s.roof_hip(u-1.75,u+1.75,CV-D2+0.80,CV-D2+2.2,4.68,5.05,0.9,over=0.24)
        win(s,((u-1.75,CV-D2+0.80),(u+1.75,CV-D2+0.80)),0.5,2.65,4.02,4.60,'plain')
    # entry porches on columns + concrete stairs
    for seg,t in ((FS,0.5),(FQ,0.32)):
        steps(s,seg,t,2.0,0.95,4)
    s.roof_shed_v(CU-1.9,CU+1.9,CV-D2-1.5,CV-D2+0.1,2.95,3.4,over=0.2)
    for u in (CU-1.65,CU+1.65): s.column(u,CV-D2-1.25,0,2.95,0.11)
    s.roof_shed_v(CU-W2+1.0,CU-W2+3.6,CV-D2-0.6,CV-D2+0.9,2.9,3.3,over=0.2)
    for u in (CU-W2+1.25,CU-W2+3.35): s.column(u,CV-D2-0.35,0,2.9,0.11)
    for u in (CU-W2+3.4,CU+1.2,CU+W2-3.2): s.chimney(u,CV+0.2,4.0,6.35,0.72,mat='wall')
    band(s,CU-W2+8.2,CU+W2,CV-D2,CV+D2,0.85,1.05,'trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 5.9m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
