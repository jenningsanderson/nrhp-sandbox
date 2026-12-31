#!/usr/bin/env python3
"""Foster, Blacky, House (92000307), Along Salmon R. W of Shoup, Bitterroot NF, Shoup, Idaho.
Evidence read/viewed: Section 7 + photos (south and north sides) viewed: single-room log house, gable roof, three tiers of large round horizontal logs with corner-notching, vertical pole walls above, vertical half-log gables, peeled logs, stone foundation, asphalt roof; south gable front with door right and multi-pane window left, north side plain vertical poles.
MATCH: Chosen GERS cc9ef13d-2736-4d94-91b8-a989dbb9c33c v4, score 22.8, dist 17.2 m, area 88.4 m2, Overture 2026-12-16.0. Nearest footprint 17.2 m (assumptive <=25 m), score 22.8; 88 m2 outline too large for single-room cabin, cabin modelled at photo scale inside extents; flagged unsure-match. No other candidate within 32 m.
Anchor = footprint ring vertex-mean (-114.97583781666667, 45.48594935), never the NRHP point (-114.97555783499996, 45.48592414600006).
Footprint problem: unsure-match. Gaps: Remote wilderness site, identity assumptive; exact plan dimensions not in nomination.
No procedural generator; hand-sculpted explicit dimensions below. Clean final
script: no arguments, no stage parameter; rounds/stage-1..3.gltf are the
massing / openings / refinement saves of this same build."""
import math, sys
from pathlib import Path
REF="92000307"; NAME='Foster, Blacky, House'; GERS="cc9ef13d-2736-4d94-91b8-a989dbb9c33c"
ANG=90; EAVE=2.55; TOTAL=3.95  # single-room cabin at photo scale
WALL=[0.28, 0.2, 0.13, 1]; ROOF=[0.26, 0.25, 0.24, 1]; ACCENT=[0.08, 0.1, 0.12, 1]; TEXTURE="clapboard"
ANCHOR=(-114.97583781666667, 45.48594935)
FOOTPRINTS=[
 {'gersId': 'cc9ef13d-2736-4d94-91b8-a989dbb9c33c', 'version': 4, 'outline': [[-114.975768, 45.4859859], [-114.9759275, 45.4860012], [-114.9759397, 45.4859384], [-114.9758054, 45.4859256], [-114.9758057, 45.4859237], [-114.9757806, 45.4859213], [-114.975768, 45.4859859]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000007000000ef1ea0fb72be5cc0986835c934be464017f19d9875be5cc08be88d4935be46408e97c9cb75be5cc06fefbf3a33be4640a7107e9873be5cc0042560cf32be46400630c09973be5cc0f8ec6fbf32be46408f44793073be5cc004f74dab32be4640ef1ea0fb72be5cc0986835c934be4640",-114.97583781666667,45.48594935)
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
    s.box(-2.6,3.4,-2.4,2.4,0,0.45,mat='wall')  # flat-stone foundation, dark
    s.walls(-2.6,3.4,-2.4,2.4,0.45,EAVE)  # 6.0 x 4.8 m, inside oversized footprint
    s.roof_gable(-2.6,3.4,-2.4,2.4,EAVE,TOTAL,axis='u',over=0.35)
def openings(s):
    F=FW(-2.6,-2.4,2.4); win(s,F,0.72,0.9,0.45,2.35,'door')
    win(s,F,0.30,0.95,1.25,2.25)  # multi-pane window, plain grid
    panel(s,F,0.30,0.06,1.25,2.25,'trim',0.09)
    _quad(s,F,0.30,'trim',-0.48,0.48,1.72,1.79,0.095)
    win(s,FS(-2.6,3.4,-2.4),0.5,0.75,1.25,2.1)
def refinement(s):
    for h in (0.8,1.18,1.56): band(s,-2.6,3.4,-2.4,2.4,h,h+0.14,'roof',0.05)  # three log tiers
    # vertical pole upper walls: thin dark strips above the log tiers
    u=-2.35
    while u<3.3:
        s.box(u,u+0.15,-2.48,-2.4,1.7,EAVE,mat='roof'); s.box(u,u+0.15,2.4,2.48,1.7,EAVE,mat='roof'); u+=0.5
    v=-2.15
    while v<2.3:
        s.box(-2.68,-2.6,v,v+0.15,1.7,EAVE,mat='roof'); s.box(3.4,3.48,v,v+0.15,1.7,EAVE,mat='roof'); v+=0.5
    # vertical half-log gables: strips following roof slope, both ends
    for uu in (-2.68,3.4):
        v=-2.1
        while v<2.2:
            top=TOTAL-(TOTAL-EAVE)*abs(v)/2.4
            if top>EAVE+0.15: s.box(uu,uu+0.08,v,v+0.18,EAVE,top-0.05,mat='roof')
            v+=0.52
    for u,v in ((-2.6,-2.4),(3.4,-2.4),(3.4,2.4),(-2.6,2.4)): s.cyl(u,v,0.17,0.45,EAVE,mat='wall',seg=8)  # corner log ends
    steps(s,FW(-2.6,-2.4,2.4),0.72,w=1.3,top=0.45,n=2)

def build():
    s=UVSculptor(PTS,T,_th); s.B.c=tuple(T(0,0)); massing(s); openings(s); refinement(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 2.55 m/total 3.95 m from nomination stories/dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF / Idaho SHPO")
def main():
    # stage=3 + wall_color_from_stage: wall baseColorFactor reads as the
    # documented wall colour, not the beige plain texture.
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=3,texture_from_stage=3,wall_color_from_stage=3))
if __name__=="__main__":
    main()
