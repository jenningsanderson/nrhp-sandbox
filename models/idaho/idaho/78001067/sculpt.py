#!/usr/bin/env python3
"""State Bank of Kooskia (78001067), 1 S. Main St., Kooskia, Idaho.
Evidence read/viewed: Section 7 + photo from northwest viewed: 1912 one-story 25x50 ft brick bank, inset corner entry with stone column supporting round-arched corner porch, brick pilasters, round arches with brick keystones, corbelled brick band capped by stone band, brick parapet with stone capstones, windows with stone sills/lintels and three square transoms, later one-story brick rear addition making L plan (not in nomination).
MATCH: Chosen GERS 7542e04a-1ea4-4fbe-9e57-abe675a3c443 v2, score 90.0, dist 0.0 m, area 278.8 m2, Overture 2026-12-16.0. Point-in-footprint score 90 but 279 m2 / 18.2x16.1 m outline is too-big vs documented 116 m2 bank - merged with addition/neighbour; bank modelled at NW portion at documented size, lower addition to east.
Anchor = footprint ring vertex-mean (-115.9785804, 46.140009825), never the NRHP point (-115.97862576999995, 46.14000575600005).
Footprint problem: too-big. Gaps: Exact split between bank and merged neighbour inferred; BANK lettering/sign not modelled.
No procedural generator; hand-sculpted explicit dimensions below. Clean final
script: no arguments, no stage parameter; rounds/stage-1..3.gltf are the
massing / openings / refinement saves of this same build."""
import math, sys
from pathlib import Path
REF="78001067"; NAME='State Bank of Kooskia'; GERS="7542e04a-1ea4-4fbe-9e57-abe675a3c443"
ANG=0; EAVE=5.2; TOTAL=6.1
WALL=[0.45, 0.24, 0.18, 1]; ROOF=[0.35, 0.32, 0.3, 1]; ACCENT=[0.08, 0.11, 0.14, 1]; TEXTURE="brick"
ANCHOR=(-115.9785804, 46.140009825)
FOOTPRINTS=[
 {'gersId': '7542e04a-1ea4-4fbe-9e57-abe675a3c443', 'version': 2, 'outline': [[-115.978468, 46.1400829], [-115.9786982, 46.1400787], [-115.9786928, 46.1399368], [-115.9784626, 46.1399409], [-115.978468, 46.1400829]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000005000000af0b3f389ffe5cc04b1d893cee114740dc69c6fda2fe5cc0dfae4d19ee1147402a3520e7a2fe5cc0e2c0f572e9114740fcd698219ffe5cc0b86f5a95e9114740af0b3f389ffe5cc04b1d893cee114740",-115.9785804,46.140009825)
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
    s.walls(-9,-1.4,-8,8,0,EAVE)  # documented 7.6 x 16 m bank, NW portion
    s.box(-9,-1.4,-8,8,EAVE,TOTAL,mat='wall')  # brick parapet block
    s.box(-8.6,-1.8,-7.6,7.6,TOTAL-0.08,TOTAL,mat='roof')  # inset roof cap
    s.walls(-1.4,7.5,-8,2,0,3.8)  # later rear/east addition, lower
    s.box(-1.4,7.5,-8,2,3.8,4.15,mat='wall')
def openings(s):
    W=FW(-9,-8,8)
    for t in (0.18,0.5,0.82): win(s,W,t,1.9,1.0,4.3,'arch')  # west arched bays
    N=FN(-9,-1.4,8); win(s,N,0.62,2.0,1.0,4.3,'arch')
    # Inset NW corner entry: recessed diagonal entry wall + round arches
    # on both street facades flanking the corner column (photo).
    D=((-7.1,8),(-9,6.1))
    panel(s,D,0.5,2.55,0.25,4.55,'trim',0.05)
    win(s,D,0.5,1.25,0.35,3.55,'door')
    panel(s,D,0.5,1.35,3.68,4.35,'accent',0.09)  # arched transom field
    win(s,W,0.93,1.55,0.9,4.45,'arch'); win(s,N,0.07,1.55,0.9,4.45,'arch')
    for t in (0.3,0.65): win(s,FS(-9,-1.4,-8),t,1.4,1.2,3.8,'arch')
    win(s,FN(-1.4,7.5,2),0.5,1.6,1.0,3.2,'shop')
def refinement(s):
    s.cyl(-8.88,7.88,0.37,0.72,4.5,mat='trim',seg=16)  # pale stone corner column
    s.box(-9.28,-8.48,7.48,8.28,0,0.72,mat='wall')  # brick plinth
    s.box(-9.3,-8.46,7.46,8.3,4.42,4.78,mat='trim')  # column capital/abacus
    band(s,-9,-1.4,-8,8,4.55,5.2,'trim',0.09)  # corbelled/stone band below parapet
    band(s,-9,-1.4,-8,8,5.72,5.95,'trim',0.10)  # stone parapet cap band
    for u in (-8.2,-6.4,-4.6,-2.8): s.box(u-0.32,u+0.32,7.82,8.22,5.95,6.28,mat='wall')  # parapet piers N
    for v in (-6.8,-4.2,-1.6,1.0,3.6,6.2): s.box(-9.22,-8.82,v-0.32,v+0.32,5.95,6.28,mat='wall')  # parapet piers W
    for v in (-5.12,0,5.12): s.box(-9.24,-8.8,v-0.17,v+0.17,4.28,4.72,mat='trim')  # arch keystones W
    band(s,-9,-1.4,-8,8,0.0,0.55,'trim',0.06)
    for u in (-9,-5.2,-1.4): s.box(u-0.24,u+0.24,7.75,8.18,0,EAVE,mat='wall')  # pilasters N
    for v in (-8,-2.7,2.7,8): s.box(-9.18,-8.75,v-0.24,v+0.24,0,EAVE,mat='wall')  # pilasters W
    steps(s,FN(-9,-1.4,8),0.16,w=1.8,top=0.35,n=2)

def build():
    s=UVSculptor(PTS,T,_th); s.B.c=tuple(T(0,0)); massing(s); openings(s); refinement(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.2 m/total 6.1 m from nomination stories/dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF / Idaho SHPO")
def main():
    # stage=3 + wall_color_from_stage: wall baseColorFactor reads as the
    # documented wall colour, not the beige plain texture.
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=3,texture_from_stage=3,wall_color_from_stage=3))
if __name__=="__main__":
    main()
