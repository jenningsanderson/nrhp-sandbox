#!/usr/bin/env python3
"""Fremont County Courthouse (79000789), 151 W. 1st St., N., St. Anthony, Idaho.
Evidence read/viewed: NPS Section 7 + Photo (front from northeast) viewed. 1909 Neoclassical Revival brick, raised foundation, two stories, low silver dome, outset central bay with two-story Ionic columns in antis, pedimented entry, banded brick, denticulated cornice/parapet with balustrade, terra-cotta sills.
MATCH: Chosen 1947ff17 v4 score64.7 named Fremont County Courthouse 0.3m, complex 40.8x25m; historic block inset 31.4x24.7m, appendages demoted. Rejected Law Enforcement Complex/Annex named neighbours.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0deg from east; explicit dimensions in build functions below.
No procedural generator; hand-sculpted from nomination text/photos."""
import math, sys
from pathlib import Path
REF="79000789"; NAME='Fremont County Courthouse'; GERS="1947ff17-4c6d-4cc8-87e4-11b98e7a3f87"
ANG=0; EAVE=9.6; TOTAL=14.6; W=31.4; D=24.7; CX=0.85; CY=3.35
WALL=[0.55, 0.32, 0.24, 1]; ROOF=[0.62, 0.64, 0.66, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="brick"
ANCHOR=(-111.68451056666667,43.96776461111111)
FOOTPRINTS=[
 {'gersId': '1947ff17-4c6d-4cc8-87e4-11b98e7a3f87', 'version': 4, 'outline': [[-111.684489, 43.967907], [-111.684695, 43.9679067], [-111.6846947, 43.9677756], [-111.6847889, 43.9677755], [-111.6847888, 43.9677215], [-111.6847374, 43.9677216], [-111.6846939, 43.9677217], [-111.6846938, 43.9676812], [-111.6845963, 43.9676809], [-111.6845517, 43.9676814], [-111.6844004, 43.9676833], [-111.684308, 43.9676817], [-111.6843081, 43.9677252], [-111.6842791, 43.9677252], [-111.6842792, 43.9677573], [-111.6842794, 43.967855], [-111.6843032, 43.967855], [-111.6843033, 43.9679072], [-111.684489, 43.967907]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000013000000315ef3aaceeb5bc0e4486760e4fb4540062ffa0ad2eb5bc0260ae35de4fb4540a60fb809d2eb5bc0f3ee2312e0fb45407c8ad294d3eb5bc05e2f4d11e0fb4540b22a6794d3eb5bc06b11514cdefb454047d6d0bcd2eb5bc0ffd0274ddefb454053115d06d2eb5bc09490fe4ddefb454089b1f105d2eb5bc01e7a41fadcfb45409bddff6cd0eb5bc05f3bbdf7dcfb4540f5faeeb1cfeb5bc047f9eefbdcfb4540a3d75537cdeb5bc05331df0bddfb45400919c8b3cbeb5bc0063873fedcfb4540d37833b4cbeb5bc0edc15a6bdefb454086f5903acbeb5bc0edc15a6bdefb45405155fc3acbeb5bc08efba078dffb4540e514d33bcbeb5bc0922232ace2fb45401523a69fcbeb5bc0922232ace2fb4540df8211a0cbeb5bc00ec81462e4fb4540315ef3aaceeb5bc0e4486760e4fb4540",-111.68451056666667,43.96776461111111)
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
    s.walls(CX-W2,CX+W2,CY-D2,CY+D2,0,EAVE)
    band(s,CX-W2,CX+W2,CY-D2,CY+D2,EAVE,EAVE+0.55,'wall',0.10)  # parapet, not slab
    s.box(CX-W2+1.1,CX+W2-1.1,CY-D2+1.1,CY+D2-1.1,EAVE+0.05,EAVE+0.32,mat='roof')  # flat roof inset
    s.walls(CX-5.2,CX+5.2,CY+D2,CY+D2+1.7,0,EAVE,sides='EWN')  # outset central bay
    s.cyl(CX,CY+1.2,4.5,EAVE+0.2,11.5,mat='wall',seg=20)  # drum seated on roof
    band(s,CX-4.6,CX+4.6,CY-3.4,CY+5.8,11.35,11.65,'trim',0.05)
    dome(s,CX,CY+1.2,4.75,11.55,TOTAL,'roof')  # low silver dome, lathed not cone
    s.cyl(CX,CY+1.2,0.5,TOTAL-0.25,TOTAL+0.45,mat='trim',seg=10)
    s.walls(CX-W2-6.0,CX-W2,CY-6.5,CY+1.0,0,4.3)  # demoted merged appendage
    band(s,CX-W2-6.0,CX-W2,CY-6.5,CY+1.0,4.3,4.65,'wall',0.08)
    s.box(CX-W2-5.6,CX-W2-0.4,CY-6.1,CY+0.6,4.35,4.6,mat='roof')
def openings(s):
    for t in (0.07,0.19,0.31,0.69,0.81,0.93):
        win(s,FN,t,1.5,1.7,4.9); win(s,FN,t,1.5,5.6,8.85)  # tall sash, taller 2nd story
    bay=((CX+5.2,CY+D2+1.7),(CX-5.2,CY+D2+1.7))
    win(s,bay,0.5,2.1,1.0,4.3,'door'); win(s,bay,0.5,2.6,5.6,8.85,'sashv')
    for t in (0.16,0.38,0.62,0.84):
        win(s,FE,t,1.45,1.7,4.9); win(s,FE,t,1.45,5.6,8.85)
        win(s,FW,t,1.45,1.7,4.9); win(s,FW,t,1.45,5.6,8.85)
    for t in (0.25,0.5,0.75): win(s,FS,t,1.35,5.6,8.6)
    for i in range(8):  # drum lights
        a=2*math.pi*i/8; u,v=CX+4.5*math.cos(a),CY+1.2+4.5*math.sin(a)
        seg=((u-0.45*math.sin(a),v+0.45*math.cos(a)),(u+0.45*math.sin(a),v-0.45*math.cos(a))) if math.sin(a)>0 else ((u+0.45*math.sin(a),v-0.45*math.cos(a)),(u-0.45*math.sin(a),v+0.45*math.cos(a)))
        win(s,seg,0.5,0.8,10.35,11.2)
def refinement(s):
    for u in (CX-3.7,CX+3.7): s.column(u,CY+D2+2.05,1.0,8.85,0.46)  # Ionic, seated sill->entablature
    s.box(CX-5.5,CX+5.5,CY+D2+1.55,CY+D2+2.45,8.85,9.45,mat='trim')
    pediment(s,((CX+5.5,CY+D2+2.45),(CX-5.5,CY+D2+2.45)),0.5,10.6,9.45,10.75,'trim',0.06)
    s.roof_gable(CX-5.2,CX+5.2,CY+D2+0.6,CY+D2+2.3,9.45,10.65,axis='v',over=0.15,mat='roof',gable='trim')
    band(s,CX-W2,CX+W2,CY-D2,CY+D2,9.05,9.55,'trim',0.16)  # denticulated cornice read
    band(s,CX-W2,CX+W2,CY-D2,CY+D2,5.15,5.5,'trim',0.10)
    band(s,CX-W2,CX+W2,CY-D2,CY+D2,0,1.0,'trim',0.08)  # raised foundation
    for h in (1.9,2.9,3.9): band(s,CX-W2,CX+W2,CY-D2,CY+D2,h,h+0.16,'trim',0.05)
    rail(s,((CX+4.6,CY+D2+0.15),(CX-4.6,CY+D2+0.15)),EAVE+0.55,EAVE+1.3,n=13)
    steps(s,((CX+5.2,CY+D2+1.7),(CX-5.2,CY+D2+1.7)),0.5,w=4.4,top=1.0,n=5)
def build():
    s=UVSculptor(PTS,T,_th); install(s); massing(s); openings(s); refinement(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Two stories on raised basement eave/parapet 9.6m, dome top 14.6m from photo proportion; Overture height 7.7m understates parapet+dome.',photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
