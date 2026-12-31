#!/usr/bin/env python3
"""Oughton, Jack, House (83002383), 123 N. Beverly St., Shoshone, Idaho.
Evidence read/viewed: NPS nomination Section 7/description + Photos PDF in cache-tranche2-14. One-story approx 28x48 ft with basement, shingled hipped roof close eaves exposed rafters, central stone chimney, full inset porch ~8 ft wide on narrow front, battered corner piers and half piers flanking centred entrance with square concrete caps, white square wooden columns, centred front door, single/paired 1/1 sash, white concrete lintels/sills, rear inset porch enclosed in cinder block with red-brick columns. Photo from east viewed.
MATCH: Top candidate 82 m2 fragment (7.5x10.9 m) rejected as too-small; chosen 99ed0aa9 13.7x9.4 m/128 m2 at 6.6 m, score 33.4, converging with documented 14.6x8.5 m. Assumptive reassignment, unsure-match. Chosen GERS `99ed0aa9-c411-4a78-8dfb-fbae97eaea2a` v2, score 33.4, dist 6.6 m, area 128.5 m2, Overture release 2026-12-16.0. Anchor = footprint ring vertex-mean (-114.403122500, 42.936664000), never the NRHP point (-114.40314042299997, 42.936785678000035).
Footprint problem: unsure-match. Gaps: Front at east end taken as u-; rear enclosure simplified. Mapillary not used.
No procedural generator; hand-sculpted explicit dimensions below. Clean final
script: no arguments, no stage parameter; rounds/stage-1..3.gltf are the
massing / openings / refinement saves; stage-5.gltf is this judge-fix build."""
import math, sys
from pathlib import Path
REF="83002383"; NAME='Oughton, Jack, House'; GERS="99ed0aa9-c411-4a78-8dfb-fbae97eaea2a"
ANG=90.0; EAVE=3.5; TOTAL=6.8; W=13.7; D=9.4
WALL=[0.17, 0.15, 0.14, 1]; ROOF=[0.44, 0.3, 0.23, 1]; ACCENT=[0.08, 0.11, 0.14, 1]; TEXTURE="stone"
ANCHOR=(-114.4031225,42.936664)
FOOTPRINTS=[
 {'gersId': '99ed0aa9-c411-4a78-8dfb-fbae97eaea2a', 'version': 2, 'outline': [[-114.40318, 42.936726], [-114.40318, 42.936602], [-114.403065, 42.936602], [-114.403065, 42.936726], [-114.40318, 42.936726]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000005000000af997cb3cd995cc00da837a3e6774540af997cb3cd995cc021af0793e2774540624a24d1cb995cc021af0793e2774540624a24d1cb995cc00da837a3e6774540af997cb3cd995cc00da837a3e6774540",-114.4031225,42.936664)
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
    s.walls(-4.41,W2,-D2,D2,0,EAVE)  # enclosed house; front wall recessed 8 ft = inset porch depth
    s.seg((-W2,-D2),(-4.41,-D2),0,EAVE); s.seg((-4.41,D2),(-W2,D2),0,EAVE)  # porch side walls
    s.roof_hip(-W2,W2,-D2,D2,EAVE,TOTAL,4.2,over=0.42)  # steep hip to photo pitch, exposed-rafter eaves

def openings(s):
    F=((-4.41,D2),(-4.41,-D2)); win(s,F,0.5,1.05,0.3,2.65,'door')  # centred door on recessed porch back wall
    win(s,F,0.18,0.8,1.05,2.8); win(s,F,0.3,0.8,1.05,2.8); win(s,F,0.7,0.8,1.05,2.8); win(s,F,0.82,0.8,1.05,2.8)
    for seg in (((-4.41,-D2),(W2,-D2)),((W2,D2),(-4.41,D2))):
        for t in (0.3,0.55,0.8): win(s,seg,t,0.85,1.05,2.8)
    Bk=((W2,-D2),(W2,D2)); win(s,Bk,0.5,1.0,0.3,2.5,'door'); win(s,Bk,0.2,1.1,1.0,2.6,'plain'); win(s,Bk,0.8,1.1,1.0,2.6,'plain')

def refinement(s):
    s.box(-W2,-4.41,-D2,D2,0,0.5,mat='wall')  # inset porch floor, 8 ft deep
    s.box(-7.12,-6.28,-4.75,4.75,3.14,3.5,mat='wall')  # porch beam under main eave
    for v in (-4.28,4.28):  # battered corner piers, square concrete caps, white square columns seated to beam
        s.box(-7.18,-6.42,v-0.44,v+0.44,0.5,1.05,mat='wall'); s.box(-7.1,-6.5,v-0.36,v+0.36,1.05,1.5,mat='wall')
        s.box(-7.2,-6.4,v-0.48,v+0.48,1.5,1.68,mat='trim'); s.box(-6.93,-6.67,v-0.13,v+0.13,1.68,3.14,mat='trim')
    for v in (-1.45,1.45):  # half piers flanking centred entrance
        s.box(-7.12,-6.48,v-0.34,v+0.34,0.5,1.5,mat='wall'); s.box(-7.2,-6.4,v-0.42,v+0.42,1.5,1.68,mat='trim')
        s.box(-6.93,-6.67,v-0.13,v+0.13,1.68,3.14,mat='trim')
    s.box(-7.0,-6.7,-3.85,-1.85,0.5,0.98,mat='wall'); s.box(-7.0,-6.7,1.85,3.85,0.5,0.98,mat='wall')  # low parapets
    s.box(-0.46,0.46,-0.46,0.46,5.7,7.58,mat='wall'); s.box(-0.55,0.55,-0.55,0.55,7.58,7.74,mat='trim')  # tall CENTRAL stone chimney
    steps(s,((-W2,D2),(-W2,-D2)),0.5,w=1.9,top=0.5,n=3)
    panel(s,((W2,-D2),(W2,D2)),0.5,9.1,0.1,2.92,'roof',0.04)  # rear inset porch enclosed in cinder block
    s.box(6.35,7.3,-4.75,4.75,2.92,3.14,mat='roof')  # rear porch roof slab
    for v in (-4.25,4.25): s.box(6.62,7.18,v-0.28,v+0.28,0,2.92,mat='roof')  # red-brick rear columns, seated

def build():
    s=UVSculptor(PTS,T,_th); s.B.c=tuple(T(0,0)); massing(s); openings(s); refinement(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 3.5 m/total 6.8 m one-story hip from photo.',photo_credit="NRHP nomination Photos PDF")
def main():
    # stage=3 + wall_color_from_stage: wall baseColorFactor reads as the
    # documented lava/brick colour, not the beige plain texture.
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=3,texture_from_stage=3,wall_color_from_stage=3))
if __name__=="__main__":
    main()
