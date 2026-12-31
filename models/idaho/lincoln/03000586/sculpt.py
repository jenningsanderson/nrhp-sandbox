#!/usr/bin/env python3
"""Wood River Center Grange No. 87 (03000586), 375 W 4 Mile Rd., Shoshone, Idaho.
Evidence read/viewed: Section 7 + photos viewed: one-story white drop-siding grange hall facing north, front two-thirds 1914 on stone foundation, rear third c.1930 addition, 1946 concrete-block ell west at rear slightly lower, hipped asphalt roof, recessed north entry flanked by two 1-over-1 sash with hoods, sign above door (lettering omitted), concrete stoop, east elevation four sash in original portion plus door and smaller sash in addition, west originally four sash interrupted by ell, metal chimney pipe east roof plane.
MATCH: Chosen GERS af0f09fd-6772-454c-9ca0-60a58f7f2bc6 v4, score 90.0, dist 0.0 m, area 361.0 m2, Overture 2026-12-16.0. Point-in-footprint score 90; L-shaped 361 m2 outline matches main hall + west ell; footprint problem none.
Anchor = footprint ring vertex-mean (-114.47944324999999, 43.00326256666667), never the NRHP point (-114.47941438899994, 43.00318943100007).
Footprint problem: none. Gaps: Sign lettering omitted; ell windows from photo count.
No procedural generator; hand-sculpted explicit dimensions below. Clean final
script: no arguments, no stage parameter; rounds/stage-1..3.gltf are the
massing / openings / refinement saves of this same build."""
import math, sys
from pathlib import Path
REF="03000586"; NAME='Wood River Center Grange No. 87'; GERS="af0f09fd-6772-454c-9ca0-60a58f7f2bc6"
ANG=90; EAVE=4.1; TOTAL=6.4
WALL=[0.86, 0.84, 0.79, 1]; ROOF=[0.34, 0.32, 0.3, 1]; ACCENT=[0.08, 0.11, 0.14, 1]; TEXTURE="clapboard"
ANCHOR=(-114.47944324999999, 43.00326256666667)
FOOTPRINTS=[
 {'gersId': 'af0f09fd-6772-454c-9ca0-60a58f7f2bc6', 'version': 4, 'outline': [[-114.4793121, 43.0033846], [-114.4794398, 43.0033864], [-114.4794434, 43.0032432], [-114.4795721, 43.003245], [-114.4795742, 43.0031598], [-114.4793179, 43.0031564], [-114.4793121, 43.0033846]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000007000000ef84a80cad9e5cc0af2715e86e804540a6594524af9e5cc026a02ef76e8045401dd25e33af9e5cc09af7ee456a804540bd642d4fb19e5cc0117008556a8045405840fc57b19e5cc0b9d4528a67804540cb38fc24ad9e5cc0f562cd6d67804540ef84a80cad9e5cc0af2715e86e804540",-114.47944324999999,43.00326256666667)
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
    s.walls(-11.7,13.7,-10.2,0,0,EAVE)  # main hall, east block, front north (+u)
    s.roof_hip(-11.7,13.7,-10.2,0,EAVE,TOTAL,4.6,over=0.35)
    s.walls(-11.7,-2,0,10.5,0,3.6)  # 1946 west ell, lower
    s.roof_hip(-11.7,-2,0,10.5,3.6,5.6,3.8,over=0.3)
def openings(s):
    F=FE(13.7,-10.2,0); win(s,F,0.5,1.15,0.35,2.95,'door')
    win(s,F,0.18,0.95,1.25,3.15); win(s,F,0.82,0.95,1.25,3.15)
    E=FS(-11.7,13.7,-10.2)
    for t in (0.55,0.68,0.81,0.94): win(s,E,t,0.95,1.25,3.15)  # east original four
    win(s,E,0.28,0.95,0.35,2.7,'door'); win(s,E,0.12,0.85,1.45,3.0)
    W=FN(-2,13.7,0)
    for t in (0.25,0.5,0.75): win(s,W,t,0.95,1.25,3.15)
    for t in (0.25,0.5,0.75): win(s,FW(-11.7,0,10.5),t,0.9,1.2,2.9)
    win(s,FN(-11.7,-2,10.5),0.5,0.95,0.3,2.6,'door')
def refinement(s):
    band(s,-11.7,13.7,-10.2,0,3.8,4.1,'trim',0.07)
    panel(s,FE(13.7,-10.2,0),0.5,2.6,3.25,3.75,'trim',0.08)  # sign board, no lettering
    s.cyl(8.5,-6.5,0.11,5.2,7.0,mat='accent',seg=8)  # metal chimney pipe, seated in roof
    steps(s,FE(13.7,-10.2,0),0.5,w=2.0,top=0.35,n=2)

def build():
    s=UVSculptor(PTS,T,_th); s.B.c=tuple(T(0,0)); massing(s); openings(s); refinement(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.1 m/total 6.4 m from nomination stories/dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF / Idaho SHPO")
def main():
    # stage=3 + wall_color_from_stage: wall baseColorFactor reads as the
    # documented wall colour, not the beige plain texture.
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=3,texture_from_stage=3,wall_color_from_stage=3))
if __name__=="__main__":
    main()
