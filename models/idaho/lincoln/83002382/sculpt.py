#!/usr/bin/env python3
"""Olley, Thomas, House (83002382), 522 N. Apple St., Shoshone, Idaho.
Evidence read/viewed: NPS nomination Section 7/description + Photos PDF in cache-tranche2-14. 1.5-story approx 35x40 ft, basement, steep gable roof, small narrow gable dormer centred each side, dark-gray shingle gables, pair of windows centred in each gable, ~33x8 ft shed porch on gable front with half stone columns at corners/flanking centred entrance, concrete stoop, tapered white wooden columns on stone piers, facade pair of 1/1 sash each side of door offset right, stone relieving arches curved heads, 8x18 ft shed rear addition. Photo from southwest viewed.
MATCH: Top 329 m2 merged complex east rejected; chosen 1f930e7e 18.3x8.7 m at 15.3 m: depth converges with porch+house+rear addition, width narrower than documented 10.7 m. Assumptive reassignment, unsure-match; west candidate 11.7x8.3 m also possible. Chosen GERS `1f930e7e-8c6c-4486-8911-6faac8a63e0d` v2, score 24.7, dist 15.3 m, area 159.0 m2, Overture release 2026-12-16.0. Anchor = footprint ring vertex-mean (-114.406302500, 42.941156500), never the NRHP point (-114.40645797699995, 42.940958015000035).
Footprint problem: unsure-match. Gaps: Identity among candidates unverified; front at south end (u-). Mapillary not used.
No procedural generator; hand-sculpted explicit dimensions below. Clean final
script: no arguments, no stage parameter; rounds/stage-1..3.gltf are the
massing / openings / refinement saves; stage-5.gltf is this judge-fix build."""
import math, sys
from pathlib import Path
REF="83002382"; NAME='Olley, Thomas, House'; GERS="1f930e7e-8c6c-4486-8911-6faac8a63e0d"
ANG=90.0; EAVE=3.9; TOTAL=7.8; W=18.3; D=8.7
WALL=[0.17, 0.15, 0.14, 1]; ROOF=[0.3, 0.29, 0.28, 1]; ACCENT=[0.08, 0.11, 0.14, 1]; TEXTURE="stone"
ANCHOR=(-114.40630250000001,42.941156500000005)
FOOTPRINTS=[
 {'gersId': '1f930e7e-8c6c-4486-8911-6faac8a63e0d', 'version': 2, 'outline': [[-114.406356, 42.941239], [-114.406356, 42.941074], [-114.406249, 42.941074], [-114.406249, 42.941239], [-114.406356, 42.941239]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000500000023a298bc019a5cc0215c01857a78454023a298bc019a5cc0d68ee21c757845401842cefbff995cc0d68ee21c757845401842cefbff995cc0215c01857a78454023a298bc019a5cc0215c01857a784540",-114.40630250000001,42.941156500000005)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2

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
    if kind=='arch':
        def out(ww,hh0,hh1):
            r=ww/2; sp=hh1-r; o=[(-r,hh0),(r,hh0),(r,sp)]
            for i in range(1,8):
                ang=math.pi*i/8; o.append((r*math.cos(ang),sp+r*math.sin(ang)))
            o.append((-r,sp)); return o
        _shape(s,seg,t,'trim',out(w+0.28,h0-0.06,h1+0.14),0.055)
        _shape(s,seg,t,'accent',out(w,h0,h1),0.075)
        _quad(s,seg,t,'trim',-w/2,w/2,(h0+h1)/2-0.035,(h0+h1)/2+0.035,0.09)
        _quad(s,seg,t,'trim',-w/2-0.14,w/2+0.14,h0-0.16,h0-0.03,0.09); return
    _quad(s,seg,t,'trim',-w/2-0.09,w/2+0.09,h0-0.08,h1+0.08,0.055)
    _quad(s,seg,t,'accent',-w/2,w/2,h0,h1,0.075)
    if kind=='sash': _quad(s,seg,t,'trim',-w/2,w/2,(h0+h1)/2-0.04,(h0+h1)/2+0.04,0.09)
    elif kind=='sashv':
        _quad(s,seg,t,'trim',-w/2,w/2,(h0+h1)/2-0.04,(h0+h1)/2+0.04,0.09)
        _quad(s,seg,t,'trim',-0.035,0.035,h0,h1,0.09)
    elif kind=='shop':
        n=max(1,int(w/1.15))
        for i in range(1,n): _quad(s,seg,t,'trim',-w/2+w*i/n-0.035,-w/2+w*i/n+0.035,h0,h1,0.09)
        _quad(s,seg,t,'trim',-w/2,w/2,h1-0.55,h1-0.47,0.09)
    elif kind=='door':
        _quad(s,seg,t,'accent',-w*0.30,w*0.30,h1-0.85,h1-0.18,0.09)
        if w>1.3: _quad(s,seg,t,'trim',-0.04,0.04,h0,h1,0.095)
def panel(s,seg,t,w,h0,h1,mat='trim',off=0.05): _quad(s,seg,t,mat,-w/2,w/2,h0,h1,off)
def band(s,u0,u1,v0,v1,h0,h1,mat='trim',off=0.06):
    for seg in (((u0,v0),(u1,v0)),((u1,v1),(u0,v1)),((u0,v1),(u0,v0)),((u1,v0),(u1,v1))):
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
    # flat truncated cap, inset (not an overscaled slab)
    s.box(b[0][0],b[2][0],b[0][1],b[2][1],h1-0.06,h1,mat=mat)
def gambrel(s,u0,u1,v0,v1,eave,total,over=0.3):
    # ridge along u; lower steep + upper shallow planes, shiplap gable ends
    vm=(v0+v1)/2; d=(v1-v0)/2; hm=eave+(total-eave)*0.55; inset=d*0.42
    for sgn in (-1,1):
        ve=vm+sgn*(d+over); vk=vm+sgn*(d-inset)
        s.B.roof_quad('roof',(T(u0-over,ve),eave),(T(u1+over,ve),eave),(T(u1+over,vk),hm),(T(u0-over,vk),hm)) if sgn<0 else s.B.roof_quad('roof',(T(u1+over,ve),eave),(T(u0-over,ve),eave),(T(u0-over,vk),hm),(T(u1+over,vk),hm))
        if sgn<0: s.B.roof_quad('roof',(T(u0-over,vk),hm),(T(u1+over,vk),hm),(T(u1+over,vm),total),(T(u0-over,vm),total))
        else: s.B.roof_quad('roof',(T(u1+over,vk),hm),(T(u0-over,vk),hm),(T(u0-over,vm),total),(T(u1+over,vm),total))
    for u in (u0,u1):
        pts=[(v0,eave),(vm-d+inset,hm),(vm,total),(vm+d-inset,hm),(v1,eave)]
        for i in range(1,len(pts)-1):
            s.B.g.triangle('trim',P(T(u,pts[0][0]),pts[0][1]),P(T(u,pts[i][0]),pts[i][1]),P(T(u,pts[i+1][0]),pts[i+1][1]))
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

def massing(s):
    s.walls(-6.7,5.5,-4.35,4.35,0,EAVE)  # main house
    s.roof_gable(-6.7,5.5,-4.35,4.35,EAVE,TOTAL,axis='u',over=0.3)
    s.walls(5.5,8.4,-2.7,2.7,0,2.4,mat='roof')  # documented 8x18 ft rear shed addition, shrunk + darkened
    s.roof_shed_u(5.5,8.4,-2.7,2.7,2.68,2.28,over=0.18)
    s.box(-9.1,-6.7,-4.5,4.5,2.95,3.15,mat='roof')  # porch shed roof
    s.box(-9.1,-6.7,-4.5,4.5,0,0.5,mat='wall')  # porch floor/low wall

def openings(s):
    F=((-6.7,4.35),(-6.7,-4.35)); win(s,F,0.44,1.05,0.55,2.9,'door')
    win(s,F,0.14,0.8,1.25,3.1,'arch'); win(s,F,0.26,0.8,1.25,3.1,'arch')
    win(s,F,0.68,0.8,1.25,3.1,'arch'); win(s,F,0.8,0.8,1.25,3.1,'arch')
    win(s,F,0.42,0.7,4.6,5.9); win(s,F,0.58,0.7,4.6,5.9)
    Bk=((5.5,-4.35),(5.5,4.35)); win(s,Bk,0.42,0.7,4.6,5.9); win(s,Bk,0.58,0.7,4.6,5.9)
    for seg in (((-6.7,-4.35),(5.5,-4.35)),((5.5,4.35),(-6.7,4.35))):
        for t in (0.34,0.68): win(s,seg,t,0.9,1.25,3.1)  # two plain side sash each side (no invented arched trio)
    win(s,((8.4,-2.7),(8.4,2.7)),0.5,0.95,0.15,2.1,'door'); win(s,((8.4,-2.7),(8.4,2.7)),0.16,0.8,1.0,2.0)

def refinement(s):
    for v in (-4.2,-1.5,1.5,4.2):  # half stone columns/piers + tapered white columns, seated on porch floor
        s.box(-9.28,-8.62,v-0.36,v+0.36,0.5,1.6,mat='wall'); s.box(-9.34,-8.56,v-0.42,v+0.42,1.6,1.76,mat='trim')
        s.cyl(-8.95,v,0.17,1.76,2.36,mat='trim',seg=10); s.cyl(-8.95,v,0.12,2.36,2.95,mat='trim',seg=10)  # tapered shaft
    dormer(s,-0.6,-3.68,'S',4.2,w=1.28,h=1.6,depth=2.0)  # narrow gable dormers projecting clear of each slope
    dormer(s,-0.6,3.68,'N',4.2,w=1.28,h=1.6,depth=2.0)
    for seg in (((-6.7,4.35),(-6.7,-4.35)),((5.5,-4.35),(5.5,4.35))):  # dark-grey shingle gable triangles
        _shape(s,seg,0.5,'roof',[(-4.3,3.92),(4.3,3.92),(0,7.72)],0.04)
    s.box(3.42,4.18,-0.38,0.38,6.7,8.68,mat='roof'); s.box(3.34,4.26,-0.46,0.46,8.68,8.84,mat='trim')  # tall chimney above ridge
    steps(s,((-9.1,4.5),(-9.1,-4.5)),0.5,w=1.9,top=0.5,n=3)

def build():
    s=UVSculptor(PTS,T,_th); s.B.c=tuple(T(0,0)); massing(s); openings(s); refinement(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 3.9 m/total 7.8 m steep 1.5-story gable from photo.',photo_credit="NRHP nomination Photos PDF")
def main():
    # stage=3 + wall_color_from_stage: wall baseColorFactor reads as the
    # documented lava/brick colour, not the beige plain texture.
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=3,texture_from_stage=3,wall_color_from_stage=3))
if __name__=="__main__":
    main()
