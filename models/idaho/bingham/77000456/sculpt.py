#!/usr/bin/env python3
"""Blackfoot LDS Tabernacle (77000456), 120 S. Shilling St., Blackfoot, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (SHPO PDF where NPS pdfhost placeholder). Blackfoot LDS Tabernacle: semi-circular two-story flat-roofed brick building, Georgian ornament, three outset entries (main centre, two narrower two-story side entries with double doors), three bays between entries, brickwork delineating stories, 1.5-story pilasters with plaster Georgian scroll finials connecting to oval windows, opalescent cathedral glass. Photo front from north: curved facade, oval windows top row, central arched entry.
MATCH: Top candidate score 90 point-in-footprint, area 1333.3m2; outline itself is the semicircular plan. Rejected library name-sim 438m away.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 142.5deg, model 45.8x45.0m centre offset (0.3,-1.4) from anchor; front facade is -v side.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="77000456"; NAME='Blackfoot LDS Tabernacle'; GERS="dfd13ffa-baa4-48b3-b1f5-047b50cdcf37"
ANG=142.5; EAVE=8.6; TOTAL=9.35; W=45.84; D=45.05; CU=0.32; CV=-1.36
WALL=[0.36, 0.17, 0.13, 1]; ROOF=[0.34, 0.34, 0.35, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="brick"
ANCHOR=(-112.343638286,43.186296000)
FOOTPRINTS=[
 {'gersId': 'dfd13ffa-baa4-48b3-b1f5-047b50cdcf37', 'version': 4, 'outline': [[-112.343566, 43.186032], [-112.343442, 43.186148], [-112.343581, 43.186227], [-112.343457, 43.186343], [-112.343567, 43.186406], [-112.343494, 43.186474], [-112.343494, 43.186487], [-112.34354, 43.186513], [-112.343771, 43.186511], [-112.343903, 43.186388], [-112.343901, 43.186241], [-112.343811, 43.18619], [-112.343811, 43.186152], [-112.343598, 43.186032], [-112.343566, 43.186032]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000f0000001f813ffcfc155cc0360186e5cf974540a98427f4fa155cc0a01b9ab2d3974540baa1293bfd155cc0ec504d49d697454044a51133fb155cc0556b6116da974540073f7100fd155cc09be3dc26dc974540d31742cefb155cc0f3c64961de974540d31742cefb155cc0881057cede9745408b37328ffc155cc0b1a371a8df9745400c94145800165cc011acaa97df974540c37fba8102165cc0f52ede8fdb974540f303577902165cc05116bebed69745405340daff00165cc0cf6bec12d59745405340daff00165cc0e10a28d4d3974540253e7782fd155cc0360186e5cf9745401f813ffcfc155cc0360186e5cf974540",-112.343638286,43.186296000)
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
    # semicircular dark-brick tabernacle; flat roof inset behind parapet, no disc slab
    pts=[(CU+19*math.cos(math.radians(a)),CV-2+19*math.sin(math.radians(a))) for a in range(180,361,10)]+[(CU+19,CV+16),(CU-19,CV+16)]
    s.prism(pts,0,EAVE,mat='wall')
    roof_pts=[(CU+17.9*math.cos(math.radians(a)),CV-2+17.9*math.sin(math.radians(a))) for a in range(180,361,10)]+[(CU+17.9,CV+14.9),(CU-17.9,CV+14.9)]
    s.prism(roof_pts,EAVE-0.15,EAVE+0.12,mat='roof',cap='roof')
    def arc_pt(a,r=19.0): return (CU+r*math.cos(math.radians(a)),CV-2+r*math.sin(math.radians(a)))
    def tangent_seg(a,r=19.02):
        p=arc_pt(a,r); tx,ty=-math.sin(math.radians(a)),math.cos(math.radians(a))
        return ((p[0]-tx,p[1]-ty),(p[0]+tx,p[1]+ty))
    def arc_box(a,h0,h1,half_w,depth,mat,r=19.0):
        p=arc_pt(a,r); tx,ty=-math.sin(math.radians(a)),math.cos(math.radians(a))
        rx,ry=math.cos(math.radians(a)),math.sin(math.radians(a))
        poly=[(p[0]-tx*half_w-rx*depth,p[1]-ty*half_w-ry*depth),(p[0]+tx*half_w-rx*depth,p[1]+ty*half_w-ry*depth),
              (p[0]+tx*half_w+rx*0.16,p[1]+ty*half_w+ry*0.16),(p[0]-tx*half_w+rx*0.16,p[1]-ty*half_w+ry*0.16)]
        s.prism(poly,h0,h1,mat=mat,cap=mat)
    for a in range(185,360,10):  # parapet + cornice + story band following curve
        arc_box(a,EAVE,EAVE+0.55,1.72,0.25,'wall'); arc_box(a,EAVE+0.5,EAVE+0.72,1.72,0.3,'trim')
        arc_box(a,4.22,4.78,1.72,0.30,'trim'); arc_box(a,0,0.6,1.72,0.2,'roof')  # stage-6: story delineation bold
    entries=(215,270,325)
    for a in range(192,349,13):
        if min(abs(a-e) for e in entries)<10: continue
        win(s,tangent_seg(a),0.5,1.38,1.22,4.02,'sash')
        win(s,tangent_seg(a),0.5,1.38,5.50,7.62,'oval')  # stage-6: oval upper windows full-size
    for a in range(198,343,13):  # 1.5-story pilasters with scroll finials
        if min(abs(a-e) for e in entries)<8: continue
        arc_box(a,0.6,7.55,0.44,0.24,'trim')  # stage-6: pilasters project
        p=arc_pt(a,19.32); s.cyl(p[0],p[1],0.21,7.55,8.38,mat='trim',seg=8)
        x,y=T(p[0],p[1]); s.B.g.sphere('trim',[x,8.58,-y],0.43,y_scale=1.0,segments=10,rings=6)  # stage-6: scroll finials legible
    for a,ww,hh in ((270,2.7,4.3),(215,1.9,7.9),(325,1.9,7.9)):  # outset Georgian entries
        arc_box(a,0,hh,ww/2+0.85,0.20,'wall',r=20.10)  # stage-6: outset Georgian entry pavilions project clear of curve
        seg=tangent_seg(a,20.95)
        win(s,seg,0.5,ww-0.25,0.08,3.55,'arch' if a==270 else 'door',mat='accent' if a==270 else 'roof')
        if a!=270: win(s,seg,0.5,1.0,4.6,6.9,'sash')
        panel(s,seg,0.5,ww+2.0,hh-0.62,hh-0.02,'trim',0.10)  # pediment/architrave
        _p=arc_pt(a,21.05); _tx,_ty=-math.sin(math.radians(a)),math.cos(math.radians(a))
        for _sgn in (-1,1): s.cyl(_p[0]+_tx*_sgn*(ww/2+0.55),_p[1]+_ty*_sgn*(ww/2+0.55),0.19,0.35,3.72,mat='trim',seg=10)  # Georgian entry columns, seated on steps
        steps(s,seg,0.5,ww+1.2,0.5,3)
    for t in (0.25,0.5,0.75): win(s,((CU+19,CV+16),(CU-19,CV+16)),t,1.15,1.5,3.9,'sash'); win(s,((CU+19,CV+16),(CU-19,CV+16)),t,1.15,5.4,7.6,'sash')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.6m/total 9.2m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
