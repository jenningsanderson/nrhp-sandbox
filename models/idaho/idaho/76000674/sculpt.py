#!/usr/bin/env python3
"""First Presbyterian Church (76000674), SE of Kamiah on U.S. 12, Kamiah, Idaho.
Evidence read/viewed: Section 7 + photo (east and south facades) viewed: 1874 clapboard church, Greek Revival gable with return/pediment impression, Gothicized 1890 - lengthened windows with triangular transoms, centered double doorway with transom flanked by sash windows, four double-hung windows each side, three at rear, taller belfry on posts with pointed-arch openings and tall peak replacing portico, rear addition same style, basement entrance south side.
MATCH: Chosen GERS 10a85593-e2c3-4db1-8020-123b5e1559d0 v2, score 22.2, dist 17.8 m, area 196.9 m2, Overture 2026-12-16.0. Nearest footprint 17.8 m (assumptive <=25 m), score 22.2; 21.4x9.2 m rectangle converging with church + rear addition; no other candidate within 400 m. Flagged unsure-match (assumptive).
Anchor = footprint ring vertex-mean (-116.006605025, 46.204242825), never the NRHP point (-116.00659462699997, 46.204470453000056).
Footprint problem: unsure-match. Gaps: Belfry/spire height from photo proportion, not overscaled; rear addition modelled lower at west end.
No procedural generator; hand-sculpted explicit dimensions below. Clean final
script: no arguments, no stage parameter; rounds/stage-1..3.gltf are the
massing / openings / refinement saves of this same build."""
import math, sys
from pathlib import Path
REF="76000674"; NAME='First Presbyterian Church'; GERS="10a85593-e2c3-4db1-8020-123b5e1559d0"
ANG=-29; EAVE=4.8; TOTAL=12.6
WALL=[0.86, 0.84, 0.78, 1]; ROOF=[0.3, 0.28, 0.26, 1]; ACCENT=[0.09, 0.12, 0.16, 1]; TEXTURE="clapboard"
ANCHOR=(-116.006605025, 46.204242825)
FOOTPRINTS=[
 {'gersId': '10a85593-e2c3-4db1-8020-123b5e1559d0', 'version': 2, 'outline': [[-116.0064543, 46.2042323], [-116.0066973, 46.204326], [-116.0067557, 46.2042533], [-116.0065128, 46.2041597], [-116.0064543, 46.2042323]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000005000000cada4bbf69005dc0b8a4b448241a47402d1e83ba6d005dc07bdcb75a271a4740f1a375af6e005dc0cfccddf8241a474058c0a9b46a005dc0a154b1e7211a4740cada4bbf69005dc0b8a4b448241a4740",-116.006605025,46.204242825)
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
    s.walls(-7,10.7,-4.6,4.6,0,EAVE)
    s.roof_gable(-7,10.7,-4.6,4.6,EAVE,7.7,axis='u',over=0.35)  # ridge 7.7; TOTAL is spire tip
    s.walls(-10.7,-7,-3.8,3.8,0,4.4)  # rear addition, raised
    s.roof_gable(-10.7,-7,-3.8,3.8,4.4,6.0,axis='u',over=0.3)
    s.box(9.6,12.6,-2.4,2.4,0,0.5,mat='trim')  # porch/belfry platform, forward of front wall
    s.walls(-1.2,0.8,-6.3,-4.6,0,2.5)  # south basement entrance
    s.roof_gable(-1.2,0.8,-6.3,-4.6,2.5,3.35,axis='v',over=0.22)
def openings(s):
    F=FE(10.7,-4.6,4.6); win(s,F,0.5,1.6,0.5,3.4,'door')
    panel(s,F,0.5,1.4,3.5,4.05,'accent',0.08)  # transom
    win(s,F,0.18,0.95,1.2,4.2,'gothic'); win(s,F,0.82,0.95,1.2,4.2,'gothic')
    for t in (0.16,0.38,0.60,0.82):
        win(s,FS(-7,10.7,-4.6),t,0.95,1.3,4.3,'gothic')
        win(s,FN(-7,10.7,4.6),t,0.95,1.3,4.3,'gothic')
    for t in (0.25,0.5,0.75): win(s,FW(-10.7,-3.8,3.8),t,0.9,1.2,3.9,'gothic')
    win(s,FS(-1.2,0.8,-6.3),0.5,0.95,0.15,2.3,'door')
def refinement(s):
    # belfry on posts FORWARD of the gable: grounded posts, porch roof, two stages, spire
    for u,v in ((9.9,-2.05),(9.9,2.05),(12.3,-2.05),(12.3,2.05)): s.column(u,v,0.5,4.55,0.14)
    s.box(9.5,12.7,-2.55,2.55,4.55,4.92,mat='trim')  # porch/belfry cap
    s.walls(9.95,12.25,-1.95,1.95,4.92,7.7)  # enlarged lower belfry stage
    s.roof_hip(9.95,12.25,-1.95,1.95,7.7,8.18,0.6,over=0.36)
    s.walls(10.3,11.9,-1.38,1.38,8.12,9.85)  # upper stage
    s.box(10.12,12.08,-1.56,1.56,9.78,10.02,mat='trim')  # spire eave band
    s.pyramid(11.1,0,1.02,1.58,10.0,12.55,mat='roof')  # tall steep spire
    s.cyl(11.1,0,0.05,12.45,13.2,mat='trim',seg=6)
    win(s,FE(12.25,-1.95,1.95),0.5,1.0,5.45,7.35,'gothic')
    win(s,FS(9.95,12.25,-1.95),0.5,1.0,5.45,7.35,'gothic')
    win(s,FN(9.95,12.25,1.95),0.5,1.0,5.45,7.35,'gothic')
    win(s,FE(11.9,-1.38,1.38),0.5,0.82,8.5,9.65,'gothic')
    win(s,FS(10.3,11.9,-1.38),0.5,0.82,8.5,9.65,'gothic')
    win(s,FN(10.3,11.9,1.38),0.5,0.82,8.5,9.65,'gothic')
    band(s,-7,10.7,-4.6,4.6,4.45,4.8,'trim',0.07)
    steps(s,FE(12.6,-2.4,2.4),0.5,w=2.6,top=0.5,n=3)

def build():
    s=UVSculptor(PTS,T,_th); s.B.c=tuple(T(0,0)); massing(s); openings(s); refinement(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.8 m/total 12.6 m from nomination stories/dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF / Idaho SHPO")
def main():
    # stage=3 + wall_color_from_stage: wall baseColorFactor reads as the
    # documented wall colour, not the beige plain texture.
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=3,texture_from_stage=3,wall_color_from_stage=3))
if __name__=="__main__":
    main()
