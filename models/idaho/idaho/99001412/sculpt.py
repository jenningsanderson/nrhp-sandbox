#!/usr/bin/env python3
"""Blue Fox Theatre (99001412), 116 W. Main St., Grangeville, Idaho.
Evidence read/viewed: Section 7 + photos from north viewed: two-story Spanish Colonial Revival theatre, brick with applied stucco, flat-topped hipped red-tile roof, decorative parapet over entry, triangular marquee and vertical tower (lettering not modelled), recessed ticket booth center with double doors each side, retail spaces flanking with glazed display areas, double arch outlined in brick above entry with four narrow arched windows, recessed double-arched window over each retail space, east elevation two sets of double-arched second-story windows, rear two exit doors.
MATCH: Chosen GERS b574a334-1206-4c79-8bd9-814ec9a1c234 v3, score 90.0, dist 0.0 m, area 420.0 m2, Overture 2026-12-16.0. Point-in-footprint score 90; 420 m2 rectangle 31.8x13.2 m converging with theatre block; footprint problem none.
Anchor = footprint ring vertex-mean (-116.12025105000001, 45.92557375), never the NRHP point (-116.12025017899998, 45.925482043000045).
Footprint problem: none. Gaps: Neon/marquee lettering omitted; west elevation abuts neighbour, plain.
No procedural generator; hand-sculpted explicit dimensions below. Clean final
script: no arguments, no stage parameter; rounds/stage-1..3.gltf are the
massing / openings / refinement saves of this same build."""
import math, sys
from pathlib import Path
REF="99001412"; NAME='Blue Fox Theatre'; GERS="b574a334-1206-4c79-8bd9-814ec9a1c234"
ANG=72; EAVE=7.6; TOTAL=11.95
WALL=[0.82, 0.78, 0.7, 1]; ROOF=[0.48, 0.24, 0.16, 1]; ACCENT=[0.08, 0.11, 0.14, 1]; TEXTURE="stucco"
ANCHOR=(-116.12025105000001, 45.92557375)
FOOTPRINTS=[
 {'gersId': 'b574a334-1206-4c79-8bd9-814ec9a1c234', 'version': 3, 'outline': [[-116.1202338, 45.9254187], [-116.120106, 45.9256921], [-116.1202683, 45.9257288], [-116.1203961, 45.9254554], [-116.1202338, 45.9254187]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000005000000ecb71be9b1075dc0adcdb51e74f646406b8313d1af075dc031d527147df64640b7cfcf79b2075dc0907b04487ef646403804d891b4075dc00b74925275f64640ecb71be9b1075dc0adcdb51e74f64640",-116.12025105000001,45.92557375)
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
        s.walls(u-w/2,u+w/2,min(v,v1),max(v,v1),h_base,h_base+h,sides='EW'+face)
        s.roof_gable(u-w/2,u+w/2,min(v,v1),max(v,v1),h_base+h,h_base+h+w*0.5,axis='v',over=0.12)
        seg=((u-w/2,v),(u+w/2,v)) if face=='S' else ((u+w/2,v),(u-w/2,v))
    else:
        u1=u+depth if face=='W' else u-depth
        s.walls(min(u,u1),max(u,u1),v-w/2,v+w/2,h_base,h_base+h,sides='NS'+face)
        s.roof_gable(min(u,u1),max(u,u1),v-w/2,v+w/2,h_base+h,h_base+h+w*0.5,axis='u',over=0.12)
        seg=((u,v+w/2),(u,v-w/2)) if face=='W' else ((u,v-w/2),(u,v+w/2))
    win(s,seg,0.5,w*0.6,h_base+0.2,h_base+h-0.15)
# face segments, exterior on the right of a->b: S v=v0, N v=v1, E u=u1, W u=u0
def FS(u0,u1,v): return ((u0,v),(u1,v))
def FN(u0,u1,v): return ((u1,v),(u0,v))
def FE(u,v0,v1): return ((u,v1),(u,v0))
def FW(u,v0,v1): return ((u,v0),(u,v1))


def massing(s):
    s.walls(-15.9,15.9,-6.6,6.6,0,EAVE)
    frustum(s,-15.9,15.9,-6.6,6.6,EAVE,TOTAL,4.2,mat='roof',over=0.3)  # flat-topped hip, red tile
    s.box(15.9,16.35,-4.6,4.6,EAVE-0.4,TOTAL-0.5,mat='wall')  # decorative front parapet
def openings(s):
    F=FE(15.9,-6.6,6.6)
    win(s,F,0.5,1.5,0.15,3.1,'door')  # ticket booth recess (plain)
    win(s,F,0.36,1.7,0.15,3.1,'door'); win(s,F,0.64,1.7,0.15,3.1,'door')
    win(s,F,0.13,3.0,0.7,3.4,'shop'); win(s,F,0.87,3.0,0.7,3.4,'shop')  # retail display
    for t in (0.40,0.47,0.53,0.60): win(s,F,t,0.62,4.9,7.0,'arch')  # four narrow arched
    for t in (0.13,0.87): win(s,F,t,1.5,4.9,6.9,'arch')  # double-arched over retail (plain pair read)
    for t in (0.82,0.92): win(s,FS(-15.9,15.9,-6.6),t,1.4,4.9,6.9,'arch')  # east side sets
    win(s,FW(-15.9,-6.6,6.6),0.18,1.0,0.15,2.5,'door'); win(s,FW(-15.9,-6.6,6.6),0.82,1.0,0.15,2.5,'door')
def refinement(s):
    # triangular marquee on grounded posts + plain vertical sign tower (no lettering)
    s.prism([(15.9,-3.4),(15.9,3.4),(19.2,0)],3.55,4.15,mat='trim',cap='roof')
    for v in (-2.9,2.9): s.column(16.6,v,0,3.55,0.09)
    s.box(16.15,16.75,-0.42,0.42,4.1,11.6,mat='accent')
    s.box(16.05,16.85,-0.55,0.55,11.6,11.95,mat='trim')
    band(s,-15.9,15.9,-6.6,6.6,3.85,4.25,'trim',0.09)
    # double-arch outline over entry: two arch panels
    panel(s,FE(15.9,-6.6,6.6),0.44,2.5,4.55,7.35,'roof',0.045)
    panel(s,FE(15.9,-6.6,6.6),0.56,2.5,4.55,7.35,'roof',0.045)

def build():
    s=UVSculptor(PTS,T,_th); s.B.c=tuple(T(0,0)); massing(s); openings(s); refinement(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.6 m/total 11.95 m from nomination stories/dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF / Idaho SHPO")
def main():
    # stage=3 + wall_color_from_stage: wall baseColorFactor reads as the
    # documented wall colour, not the beige plain texture.
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=3,texture_from_stage=3,wall_color_from_stage=3))
if __name__=="__main__":
    main()
