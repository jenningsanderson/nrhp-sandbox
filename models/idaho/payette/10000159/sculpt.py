#!/usr/bin/env python3
"""Portia Club (10000159), 225 N. 9th St., Payette, Idaho.
Evidence read/viewed: NPS Section 7 read; Photos PDF not digitized, nomination text/photos in Text PDF. 1927 single-story stucco Spanish Colonial Revival clubhouse 32x56ft + rear kitchen ell 18x24ft, east facade four windows with blind arches/heavy hoods/diamond tile, arched entry portico near NE corner with barrel-tile gable, parapet obscuring shed roof, north end-wall brick chimney, south stage end.
MATCH: Chosen 3ba42107 v2 score39.1 dist0.9m but 7703m2 merged campus polygon; historic 9.8x17.1m block modelled at documented scale inset at NRHP-point offset from vertex-mean, flag merged. Rejected b560db75 2521m2 merged diagonal.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0deg from east; explicit dimensions in build functions below.
No procedural generator; hand-sculpted from nomination text/photos."""
import math, sys
from pathlib import Path
REF="10000159"; NAME='Portia Club'; GERS="3ba42107-96f1-4bb4-a6d4-4b3c90bdc4da"
ANG=0; EAVE=4.6; TOTAL=5.6; W=9.8; D=17.1; CX=-35.7; CY=-29.3
WALL=[0.88, 0.82, 0.7, 1]; ROOF=[0.62, 0.34, 0.22, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="stucco"
ANCHOR=(-116.93440449166667,44.07978028333333)
FOOTPRINTS=[
 {'gersId': '3ba42107-96f1-4bb4-a6d4-4b3c90bdc4da', 'version': 2, 'outline': [[-116.9336608, 44.0808824], [-116.9339461, 44.0809742], [-116.9355512, 44.0783514], [-116.9352809, 44.078255], [-116.9344953, 44.0795779], [-116.9343186, 44.0795167], [-116.9341462, 44.0798165], [-116.9343122, 44.0798746], [-116.9343059, 44.0798899], [-116.9344251, 44.0799312], [-116.9342846, 44.0801743], [-116.934127, 44.0801193], [-116.9336608, 44.0808824]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d000000a9633a19c13b5dc03769bf5a5a0a464083eedcc5c53b5dc0ee68d25c5d0a4640f3ee2312e03b5dc0444c2e6b070a4640b3846ba4db3b5dc0cedf8442040a464001f15fc5ce3b5dc0fffdce9b2f0a4640d9c23de0cb3b5dc030fe6c9a2d0a4640b1ab240dc93b5dc03197546d370a46403ed065c5cb3b5dc0fa63b554390a46406e3df9aacb3b5dc0eee30dd5390a4640f043ef9ecd3b5dc00bf7802f3b0a4640038aa251cb3b5dc0673dc626430a4640e1d39cbcc83b5dc0a3a36659410a4640a9633a19c13b5dc03769bf5a5a0a4640",-116.93440449166667,44.07978028333333)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
FS=((-W2+CX,-D2+CY),(W2+CX,-D2+CY)); FN=((W2+CX,D2+CY),(-W2+CX,D2+CY))
FE=((W2+CX,-D2+CY),(W2+CX,D2+CY)); FW=((-W2+CX,D2+CY),(-W2+CX,-D2+CY))

# Stage-5 plain openings: single-quad dark glazing (accent), simple trim frame,
# meeting rail/mullions only where documented. Outward normal from segment
# order (FS L->R, FN R->L, FE bottom->top, FW top->bottom), i.e. model centre,
# never merged-footprint centroid; install() resets Builder.c likewise.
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
def frustum(s,u0,u1,v0,v1,h0,h1,inset,mat='roof',over=0.0):
    a=[(u0-over,v0-over),(u1+over,v0-over),(u1+over,v1+over),(u0-over,v1+over)]
    b=[(u0+inset,v0+inset),(u1-inset,v0+inset),(u1-inset,v1-inset),(u0+inset,v1-inset)]
    for k in range(4):
        p=[a[k],a[(k+1)%4],b[(k+1)%4],b[k]]; hs=[h0,h0,h1,h1]
        pts=[]
        for (u,v),h in zip(p,hs):
            x,y=T(u,v); pts.append([x,h,-y])
        s.B.g.quad(mat,*pts,u=3,v=2)
    return b
def dome(s,u,v,r,h0,h1,mat='roof',seg=20):
    rings=7
    for i in range(rings):
        a0=math.pi/2*i/rings; a1=math.pi/2*(i+1)/rings
        r0,r1=r*math.cos(a0),r*math.cos(a1)
        z0,z1=h0+(h1-h0)*math.sin(a0),h0+(h1-h0)*math.sin(a1)
        for k in range(seg):
            t0,t1=2*math.pi*k/seg,2*math.pi*(k+1)/seg
            pts=[]
            for rr,tt,zz in ((r0,t0,z0),(r0,t1,z0),(r1,t1,z1),(r1,t0,z1)):
                x,y=T(u+rr*math.cos(tt),v+rr*math.sin(tt)); pts.append([x,zz,-y])
            s.B.g.quad(mat,*pts,u=1,v=1)
def install(s): s.B.c=tuple(T(CX,CY))


def massing(s):
    s.walls(CX-W2,CX+W2,CY-D2,CY+D2,0,EAVE)  # documented 9.8x17.1 inset in merged campus
    band(s,CX-W2,CX+W2,CY-D2,CY+D2,EAVE,EAVE+0.45,'wall',0.10)  # parapet
    s.roof_shed_u(CX-W2+0.65,CX+W2-0.65,CY-D2+0.65,CY+D2-0.65,EAVE-0.35,EAVE+0.28,over=0.0,mat='roof')  # stage-6: tile shed sunk behind parapet, not pale slab
    s.walls(CX-W2-5.5,CX-W2,CY+1.0,CY+6.5,0,3.5)  # west kitchen ell demoted
    band(s,CX-W2-5.5,CX-W2,CY+1.0,CY+6.5,3.5,3.8,'wall',0.08)
    s.roof_shed_u(CX-W2-5.1,CX-W2-0.4,CY+1.4,CY+6.1,3.4,3.85,over=0.0,mat='roof')
    # battered portico NE east: stepped battered side walls seated to ground
    for v in (CY+D2-4.6,CY+D2-1.2):
        s.box(CX+W2,CX+W2+2.1,v-0.42,v+0.42,0,1.15,mat='wall')
        s.box(CX+W2,CX+W2+1.9,v-0.34,v+0.34,1.15,2.3,mat='wall')
        s.box(CX+W2,CX+W2+1.7,v-0.27,v+0.27,2.3,3.3,mat='wall')
    s.roof_gable(CX+W2-0.1,CX+W2+2.0,CY+D2-4.6,CY+D2-1.2,3.3,4.75,axis='u',over=0.28,mat='roof',gable='wall')  # barrel-tile read
def openings(s):
    for t in (0.10,0.30,0.50,0.68):  # stage-6: all four east windows clear of NE portico, legible
        _shape(s,FE,t,'trim',_arch_out(2.4,0.6,4.42),0.04)  # blind arch + heavy hood field
        win(s,FE,t,1.8,0.85,4.05,'arch',frame='roof')  # triple-hung
        _shape(s,FE,t,'roof',[(0,4.32),(0.2,4.12),(0,3.92),(-0.2,4.12)],0.12)  # centred diamond tile
    port=((CX+W2+2.0,CY+D2-4.6),(CX+W2+2.0,CY+D2-1.2))
    win(s,port,0.5,1.65,0.05,3.05,'arch')
    for t in (0.18,0.82): win(s,FS,t,1.0,1.45,3.15)
    for t in (0.2,0.42,0.64): win(s,FW,t,1.1,1.15,3.25)
    win(s,FW,0.08,1.0,0.05,2.45,'door')
    for t in (0.58,0.82): win(s,FN,t,1.05,1.25,3.25)  # sash west of chimney (FN R->L)
def refinement(s):
    band(s,CX-W2,CX+W2,CY-D2,CY+D2,EAVE+0.32,EAVE+0.55,'roof',0.13)  # tile coping
    # diamond tiles sit in the blind arches (openings, stage-6)
    for u in (CX-2.6,CX+2.6): win(s,FS,(u-(CX-W2))/W,0.6,3.68,4.28,'disc',frame='roof')
    s.chimney(CX+2.4,CY+D2+0.15,0,6.3,1.25,mat='roof')  # brick end-wall chimney seated
    for v in (CY+D2-4.15,CY+D2-1.65): s.box(CX+W2+0.2,CX+W2+1.9,v-0.30,v+0.30,0,0.72,mat='wall')  # planters
    panel(s,FE,0.95,0.7,0.25,1.15,'trim',0.08)  # dedication block SE
def build():
    s=UVSculptor(PTS,T,_th); install(s); massing(s); openings(s); refinement(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Single-story clubhouse parapet eave 4.6m/total 5.6m (portico gable) from Section 7 form; Overture height 3.58m is merged-polygon average.',photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
