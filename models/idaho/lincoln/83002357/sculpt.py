#!/usr/bin/env python3
"""Arambarri, Galo, Boarding House (83002357), 109 N. Greenwood St., Shoshone, Idaho.
Evidence read/viewed: Section 7 + photo from southeast viewed: 1.5-story lava-rock boarding house approx 31x60 ft, narrow gable wall to street, shingled gable roof wide eaves, three shallow gable dormers each with two double-hung windows (plain sash), shiplap dormers/gables above stone walls, two display windows with mezzanine panes flanking high recessed entrance, two sash in front gable, no first-floor windows south wall, five symmetrically spaced low windows north wall with curved heads, rear door + two windows + two gable windows.
MATCH: Chosen GERS 684eea99-836e-461a-9183-27ce9a547c87 v2, score 24.9, dist 15.1 m, area 163.5 m2, Overture 2026-12-16.0. Nearest footprint 15.1 m (assumptive <=25 m), score 24.9; irregular 164 m2 outline wrong-shape vs documented 172 m2 rectangle; modelled at documented size inside extents, flagged in held reason.
Anchor = footprint ring vertex-mean (-114.4055765, 42.937733), never the NRHP point (-114.40556080699997, 42.93751594100007).
Footprint problem: wrong-shape. Gaps: Assumptive match; sign lettering omitted; dormer windows plain sash pairs.
No procedural generator; hand-sculpted explicit dimensions below. Clean final
script: no arguments, no stage parameter; rounds/stage-1..3.gltf are the
massing / openings / refinement saves of this same build."""
import math, sys
from pathlib import Path
REF="83002357"; NAME='Arambarri, Galo, Boarding House'; GERS="684eea99-836e-461a-9183-27ce9a547c87"
ANG=-20; EAVE=4.6; TOTAL=8.3
WALL=[0.33, 0.29, 0.25, 1]; ROOF=[0.27, 0.24, 0.21, 1]; ACCENT=[0.08, 0.11, 0.14, 1]; TEXTURE="stone"
ANCHOR=(-114.4055765, 42.937733)
FOOTPRINTS=[
 {'gersId': '684eea99-836e-461a-9183-27ce9a547c87', 'version': 2, 'outline': [[-114.405629, 42.937783], [-114.405661, 42.937736], [-114.405612, 42.937717], [-114.405629, 42.937692], [-114.4055, 42.937645], [-114.405436, 42.937739], [-114.405565, 42.937787], [-114.40558, 42.937765], [-114.405629, 42.937783]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000009000000ca5356d3f5995cc055dff94509784540cf108e59f6995cc01424b6bb077845405fb7088cf5995cc09df3531c07784540ca5356d3f5995cc044dc9c4a06784540cba145b6f3995cc0042159c004784540bf27d6a9f2995cc08597e0d407784540bed9e6c6f4995cc096ce87670978454059fad005f5995cc0ae2afbae08784540ca5356d3f5995cc055dff94509784540",-114.4055765,42.937733)
T,_th=uv_transform(ANG)

# Plain openings: single-quad dark glazing, simple trim frame, meeting rail
# only for sash; outward from segment order, never centroid-fan X/star.
def _pt(seg,t,along,h,off):
    a,b=seg; du,dv=b[0]-a[0],b[1]-a[1]; L=math.hypot(du,dv) or 1
    cu=a[0]+du*t+du/L*along+dv/L*off; cv=a[1]+dv*t+dv/L*along-du/L*off
    x,y=T(cu,cv); return [x,h,-y]
def _quad(s,seg,t,mat,a0,a1,h0,h1,off=0.07):
    s.B.g.quad(mat,_pt(seg,t,a0,h0,off),_pt(seg,t,a1,h0,off),_pt(seg,t,a1,h1,off),_pt(seg,t,a0,h1,off),u=1,v=1)
def _shape(s,seg,t,mat,outline,off=0.07):
    pts=[_pt(seg,t,a,h,off) for a,h in outline]
    for i in range(1,len(pts)-1): s.B.g.triangle(mat,pts[0],pts[i],pts[i+1])
def win(s,seg,t,w,h0,h1,kind='sash'):
    if kind in ('arch','gothic'):
        def out(ww,hh0,hh1):
            r=ww/2; sp=hh1-r if kind=='arch' else hh1-r*1.4
            o=[(-r,hh0),(r,hh0),(r,sp)]
            for i in range(1,8):
                ang=math.pi*i/8; o.append((r*math.cos(ang),sp+(r if kind=='arch' else r*1.4)*math.sin(ang)))
            o.append((-r,sp)); return o
        _shape(s,seg,t,'trim',out(w+0.28,h0-0.06,h1+0.14),0.055)
        _shape(s,seg,t,'accent',out(w,h0,h1),0.075)
        _quad(s,seg,t,'trim',-w/2,w/2,(h0+h1)/2-0.035,(h0+h1)/2+0.035,0.09)
        _quad(s,seg,t,'trim',-w/2-0.14,w/2+0.14,h0-0.16,h0-0.03,0.09); return
    _quad(s,seg,t,'trim',-w/2-0.09,w/2+0.09,h0-0.08,h1+0.08,0.055)
    _quad(s,seg,t,'accent',-w/2,w/2,h0,h1,0.075)
    if kind=='sash': _quad(s,seg,t,'trim',-w/2,w/2,(h0+h1)/2-0.04,(h0+h1)/2+0.04,0.09)
    elif kind=='shop':
        n=max(1,int(w/1.15))
        for i in range(1,n): _quad(s,seg,t,'trim',-w/2+w*i/n-0.035,-w/2+w*i/n+0.035,h0,h1,0.09)
        _quad(s,seg,t,'trim',-w/2,w/2,h1-0.55,h1-0.47,0.09)
    elif kind=='door':
        _quad(s,seg,t,'trim',-w*0.30,w*0.30,h1-0.85,h1-0.18,0.09)
        if w>1.3: _quad(s,seg,t,'trim',-0.04,0.04,h0,h1,0.095)
def panel(s,seg,t,w,h0,h1,mat='trim',off=0.05): _quad(s,seg,t,mat,-w/2,w/2,h0,h1,off)
def band(s,u0,u1,v0,v1,h0,h1,mat='trim',off=0.06):
    for seg in (((u0,v0),(u1,v0)),((u1,v1),(u0,v1)),((u1,v1),(u1,v0)),((u0,v0),(u0,v1))):
        L=math.hypot(seg[1][0]-seg[0][0],seg[1][1]-seg[0][1]); _quad(s,seg,0.5,mat,-L/2,L/2,h0,h1,off)
def steps(s,seg,t,w=2.0,top=0.6,n=3):
    a,b=seg; du,dv=b[0]-a[0],b[1]-a[1]; L=math.hypot(du,dv) or 1
    pa,pb=T(*a),T(*b); yaw=math.atan2(-(pb[1]-pa[1])/L,(pb[0]-pa[0])/L)
    for i in range(n):
        hh=top*(n-i)/n; off=0.26+i*0.32
        cu=a[0]+du*t+dv/L*off; cv=a[1]+dv*t-du/L*off; x,y=T(cu,cv)
        s.B.g.box('trim',[x,hh/2,-y],[w,hh,0.36],yaw=yaw)
def frustum(s,u0,u1,v0,v1,h0,h1,inset,mat='roof',over=0.25):
    a=[(u0-over,v0-over),(u1+over,v0-over),(u1+over,v1+over),(u0-over,v1+over)]
    b=[(u0+inset,v0+inset),(u1-inset,v0+inset),(u1-inset,v1-inset),(u0+inset,v1-inset)]
    for k in range(4):
        p=[a[k],a[(k+1)%4],b[(k+1)%4],b[k]]; hs=[h0,h0,h1,h1]; pts=[]
        for (u,v),h in zip(p,hs):
            x,y=T(u,v); pts.append([x,h,-y])
        s.B.g.quad(mat,*pts,u=3,v=2)
    s.box(b[0][0],b[2][0],b[0][1],b[2][1],h1-0.06,h1,mat=mat)
def dormer(s,u,v,face,h_base,w=1.1,h=1.3,depth=1.2):
    if face in 'SN':
        v1=v+depth if face=='S' else v-depth
        s.walls(u-w/2,u+w/2,min(v,v1),max(v,v1),h_base,h_base+h,mat='trim',sides='EW'+face)  # shiplap dormer
        s.roof_gable(u-w/2,u+w/2,min(v,v1),max(v,v1),h_base+h,h_base+h+w*0.5,axis='v',over=0.12,gable='trim')
        seg=((u-w/2,v),(u+w/2,v)) if face=='S' else ((u+w/2,v),(u-w/2,v))
    else:
        u1=u+depth if face=='W' else u-depth
        s.walls(min(u,u1),max(u,u1),v-w/2,v+w/2,h_base,h_base+h,sides='NS'+face)
        s.roof_gable(min(u,u1),max(u,u1),v-w/2,v+w/2,h_base+h,h_base+h+w*0.5,axis='u',over=0.12)
        seg=((u,v+w/2),(u,v-w/2)) if face=='W' else ((u,v-w/2),(u,v+w/2))
    if w>1.4:  # documented pair of sash per dormer
        win(s,seg,0.28,w*0.34,h_base+0.2,h_base+h-0.15); win(s,seg,0.72,w*0.34,h_base+0.2,h_base+h-0.15)
    else: win(s,seg,0.5,w*0.6,h_base+0.2,h_base+h-0.15)
# face segments, exterior on the right of a->b: S v=v0, N v=v1, E u=u1, W u=u0
def FS(u0,u1,v): return ((u0,v),(u1,v))
def FN(u0,u1,v): return ((u1,v),(u0,v))
def FE(u,v0,v1): return ((u,v1),(u,v0))
def FW(u,v0,v1): return ((u,v0),(u,v1))


def massing(s):
    s.walls(-7.5,9.5,-4.7,4.7,0,EAVE)  # shifted east inside irregular outline
    s.roof_gable(-7.5,9.5,-4.7,4.7,EAVE,TOTAL,axis='u',over=0.4,gable='trim')  # shiplap gables, documented rectangle
def openings(s):
    F=FE(9.5,-4.7,4.7); win(s,F,0.5,1.25,0.55,3.3,'door')
    win(s,F,0.17,2.1,0.9,3.7,'shop'); win(s,F,0.83,2.1,0.9,3.7,'shop')
    panel(s,F,0.17,2.1,3.05,3.18,'trim',0.09); panel(s,F,0.83,2.1,3.05,3.18,'trim',0.09)  # mezzanine pane band
    win(s,F,0.32,0.9,5.1,6.7); win(s,F,0.68,0.9,5.1,6.7)  # gable sash pair
    N=FN(-7.5,9.5,4.7)
    for t in (0.14,0.32,0.5,0.68,0.86): win(s,N,t,0.95,0.9,2.9,'arch')  # five north windows
    Bk=FW(-7.5,-4.7,4.7); win(s,Bk,0.5,1.0,0.3,2.7,'door')
    win(s,Bk,0.2,0.9,1.1,2.9); win(s,Bk,0.8,0.9,1.1,2.9)
    win(s,Bk,0.35,0.85,5.1,6.6); win(s,Bk,0.65,0.85,5.1,6.6)
def refinement(s):
    for u in (-4.2,1.0,6.2): dormer(s,u,-3.75,'S',4.35,w=1.7,h=1.25,depth=1.4)  # three smaller south dormers
    band(s,-7.5,9.5,-4.7,4.7,EAVE-0.28,EAVE,'trim',0.08)  # shiplap/stone junction band
    for v in (-3.35,-1.15,1.15,3.35): s.box(9.35,9.68,v-0.26,v+0.26,0,4.1,mat='wall')  # shopfront stone piers
    s.box(9.5,10.05,-1.05,1.05,3.35,3.7,mat='wall')  # recessed entry head
    for h in (1.5,3.0): band(s,-7.5,9.5,-4.7,4.7,h,h+0.12,'roof',0.05)  # stone course bands
    band(s,-7.5,9.5,-4.7,4.7,4.3,4.6,'roof',0.07)
    for u,v in ((-7.5,-4.7),(9.5,-4.7),(9.5,4.7),(-7.5,4.7)): s.box(u-0.26,u+0.26,v-0.26,v+0.26,0,EAVE,mat='wall')  # corner quoins
    s.chimney(-5.5,0,6.0,8.05,0.7,mat='wall')  # seated on ridge slope
    steps(s,FE(9.5,-4.7,4.7),0.5,w=1.9,top=0.55,n=3)

def build():
    s=UVSculptor(PTS,T,_th); s.B.c=tuple(T(0,0)); massing(s); openings(s); refinement(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.6 m/total 8.3 m from nomination stories/dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF / Idaho SHPO")
def main():
    # stage=3 + wall_color_from_stage: wall baseColorFactor reads as the
    # documented wall colour, not the beige plain texture.
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=3,texture_from_stage=3,wall_color_from_stage=3))
if __name__=="__main__":
    main()
