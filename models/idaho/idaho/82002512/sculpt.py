#!/usr/bin/env python3
"""Aitken Barn (82002512), SW of Riggins on US 95, Riggins, Idaho.
Evidence read/viewed: Section 7 + photo from southwest viewed: rectangular balloon-frame barn on basilica plan, one-story lean-tos either side of two-story central section elongated and hip-roofed at rear, clerestory hayloft wall with three small square windows, lean-to stall walls unfenestrated with solid secondary doors, boxed hay hood over shed-roofed wagon porch at main entrance, rectangular cupola with front-facing gables and slatted sides centered on ridge.
MATCH: Chosen GERS b62b45cb-828a-4600-955b-98d8edcf10db v4, score 37.5, dist 2.5 m, area 278.8 m2, Overture 2026-12-16.0. Score 37.5, dist 2.5 m; 279 m2 irregular 17-vertex outline is wrong-shape (merged/notched) vs rectangular basilica plan; central block + lean-tos placed inside extents.
Anchor = footprint ring vertex-mean (-116.3298060117647, 45.40787280000001), never the NRHP point (-116.32983730699999, 45.40795844400003).
Footprint problem: wrong-shape. Gaps: Weathered wood colour from photo; rear hip approximated; sign lettering not modelled.
No procedural generator; hand-sculpted explicit dimensions below. Clean final
script: no arguments, no stage parameter; rounds/stage-1..3.gltf are the
massing / openings / refinement saves of this same build."""
import math, sys
from pathlib import Path
REF="82002512"; NAME='Aitken Barn'; GERS="b62b45cb-828a-4600-955b-98d8edcf10db"
ANG=-21; EAVE=6.8; TOTAL=11.5
WALL=[0.83, 0.81, 0.75, 1]; ROOF=[0.30, 0.28, 0.26, 1]; ACCENT=[0.07, 0.09, 0.11, 1]; TEXTURE="clapboard"
ANCHOR=(-116.3298060117647, 45.40787280000001)
FOOTPRINTS=[
 {'gersId': 'b62b45cb-828a-4600-955b-98d8edcf10db', 'version': 4, 'outline': [[-116.3298645, 45.4079699], [-116.3299555, 45.4079968], [-116.3300343, 45.4078658], [-116.3298203, 45.4078024], [-116.3297097, 45.4077696], [-116.3296338, 45.4078959], [-116.3296634, 45.4079047], [-116.3296994, 45.4078447], [-116.3297281, 45.4078532], [-116.329718, 45.40787], [-116.3297681, 45.4078848], [-116.3297998, 45.4078321], [-116.3298407, 45.4078442], [-116.329834, 45.4078554], [-116.3298682, 45.4078655], [-116.3298572, 45.4078839], [-116.3299072, 45.4078987], [-116.3298645, 45.4079699]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000001200000021e7fd7f1c155dc04e20915b38b44640a968acfd1d155dc0b36f383d39b44640ba432f481f155dc0151450f234b44640a4839ac61b155dc07b9d79de32b4464022abb6f619155dc0c92654cb31b44640ffa95db818155dc01456cfee35b446400b6c843419155dc03e31a13836b44640b12083cb19155dc0682c504134b446409f84e3431a155dc0d3c89d8834b44640c3b986191a155dc080828b1535b44640e630a9eb1a155dc08b44b29135b446408dce9e701b155dc027e19dd733b44640f2d82a1c1c155dc0806e1e3d34b44640f8c610001c155dc09e3f129b34b4464063bf828f1c155dc056d5cbef34b4464069965f611c155dc05088258a35b44640c1ad16331d155dc05b4a4c0636b4464021e7fd7f1c155dc04e20915b38b44640",-116.3298060117647,45.40787280000001)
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
    s.walls(-13,9.5,-3.2,3.2,0,EAVE)  # two-story central section, inside outline
    s.roof_gable(-13,7.4,-3.2,3.2,EAVE,TOTAL,axis='u',over=0.35)
    s.roof_hip(4.8,9.9,-3.2,3.2,EAVE,TOTAL,2.6,over=0.35)  # rear hip, ridge aligned with gable
    s.walls(-13,9.5,-7.6,-3.2,0,3.4); s.walls(-13,9.5,3.2,7.6,0,3.4)  # lean-tos
    s.roof_shed_v(-13,9.5,-7.6,-3.2,3.3,4.85,over=0.15)
    s.roof_shed_v(-13,9.5,3.2,7.6,4.85,3.3,over=0.15)
def openings(s):
    for seg in (FS(-13,9.5,-3.2),FN(-13,9.5,3.2)):  # clerestory both sides, basilica plan
        for t in (0.3,0.5,0.7): win(s,seg,t,0.85,5.55,6.4,'plain')
    F=FW(-13,-7.6,7.6); win(s,F,0.5,2.6,0.15,3.3,'door')  # main wagon entrance, west
    win(s,F,0.5,1.1,4.6,6.4,'plain')  # hayloft opening
    win(s,FS(-13,9.5,-7.6),0.14,1.0,0.15,2.5,'door'); win(s,FN(-13,9.5,7.6),0.14,1.0,0.15,2.5,'door')
def refinement(s):
    s.box(-14.7,-13,-2.2,2.2,3.6,5.0,mat='wall')  # boxed hay hood, tied to gable wall
    s.box(-14.7,-13,-2.45,-2.2,3.45,5.0,mat='wall'); s.box(-14.7,-13,2.2,2.45,3.45,5.0,mat='wall')  # hood cheeks
    s.roof_shed_u(-14.9,-12.9,-2.6,2.6,3.45,3.85,over=0.15)  # wagon porch shed roof
    s.box(-14.75,-14.45,-2.6,2.6,3.25,3.5,mat='wall')  # porch beam
    for v in (-2.4,2.4): s.cyl(-14.6,v,0.17,0,3.35,mat='wall',seg=8)  # thick grounded posts
    # rectangular slatted cupola centred on ridge, weathered wood, seated
    s.box(-3.7,-0.3,-1.25,1.25,9.05,10.65,mat='wall')  # larger centred cupola, seated on ridge
    s.roof_gable(-3.7,-0.3,-1.25,1.25,10.65,11.5,axis='u',over=0.22)
    for seg in (FS(-3.7,-0.3,-1.25),FN(-3.7,-0.3,1.25)):
        for t in (0.25,0.5,0.75): panel(s,seg,t,0.6,9.5,10.35,'accent',0.06)  # slatted sides
    band(s,-13,9.5,-7.6,7.6,3.15,3.4,'roof',0.06)

def build():
    s=UVSculptor(PTS,T,_th); s.B.c=tuple(T(0,0)); massing(s); openings(s); refinement(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.8 m/total 11.5 m from nomination stories/dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF / Idaho SHPO")
def main():
    # stage=3 + wall_color_from_stage: wall baseColorFactor reads as the
    # documented wall colour, not the beige plain texture.
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=3,texture_from_stage=3,wall_color_from_stage=3))
if __name__=="__main__":
    main()
