#!/usr/bin/env python3
"""Murphy, W. H., House (83002379), 607 S. Greenwood St., Shoshone, Idaho.
Evidence read/viewed: NPS nomination Section 7/description + Photos PDF in cache-tranche2-14. Approx 28x48 ft one-story house, shingled hipped roof close eaves exposed rafters, curvilinear metal finials at roof points, full inset porch ~8 ft wide across narrow facade, battered stone corner piers, square piers flanking centred entrance with concrete caps, door offset right flanked by two windows, wide double-hung sash with 12-pane top sections, white concrete lintels/sills, enclosed rear porch + second enclosed porch extension. Photo from west viewed.
MATCH: Nearest 16.3 m assumptive, 18.2x10.2 m/187 m2 exceeds documented 14.6x8.5 m - includes enclosed rear porches/overshoot, too-big; modelled documented house + rear porch extension inset. Other candidates are garage/neighbours. Chosen GERS `3ca96b2d-b8c6-4528-a22d-f456f00630cf` v2, score 23.7, dist 16.3 m, area 186.6 m2, Overture release 2026-12-16.0. Anchor = footprint ring vertex-mean (-114.409082000, 42.931451500), never the NRHP point (-114.40925319599995, 42.93129643700007).
Footprint problem: too-big. Gaps: Front at west end (u-); finials simplified small. Mapillary not used.
No procedural generator; hand-sculpted explicit dimensions below. Clean final
script: no arguments, no stage parameter; rounds/stage-1..3.gltf are the
massing / openings / refinement saves; stage-5.gltf is this judge-fix build."""
import math, sys
from pathlib import Path
REF="83002379"; NAME='Murphy, W. H., House'; GERS="3ca96b2d-b8c6-4528-a22d-f456f00630cf"
ANG=-24.7; EAVE=3.5; TOTAL=5.8; W=18.2; D=10.2
WALL=[0.17, 0.15, 0.14, 1]; ROOF=[0.34, 0.3, 0.26, 1]; ACCENT=[0.08, 0.11, 0.14, 1]; TEXTURE="stone"
ANCHOR=(-114.409082,42.9314515)
FOOTPRINTS=[
 {'gersId': '3ca96b2d-b8c6-4528-a22d-f456f00630cf', 'version': 2, 'outline': [[-114.409157, 42.931528], [-114.40921, 42.931444], [-114.409007, 42.931375], [-114.408954, 42.931459], [-114.409157, 42.931528]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000050000007c7bd7a02f9a5cc076a73b4f3c7745408ecc237f309a5cc01807978e397745407235b22b2d9a5cc0f0a7c64b3777454060e4654d2c9a5cc04d486b0c3a7745407c7bd7a02f9a5cc076a73b4f3c774540",-114.409082,42.9314515)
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

def pane12(s,seg,t,w,h0,h1):  # 12-pane top section only: 2 verticals + 1 horizontal in upper sash
    for a in (-w/6,w/6): _quad(s,seg,t,'trim',a-0.022,a+0.022,(h0+h1)/2,h1,0.095)
    _quad(s,seg,t,'trim',-w/2,w/2,h0+0.75*(h1-h0)-0.022,h0+0.75*(h1-h0)+0.022,0.095)
def massing(s):
    s.walls(-6.66,5.5,-4.3,4.3,0,EAVE)  # enclosed house; front wall recessed 8 ft = inset porch depth
    s.seg((-9.1,-4.3),(-6.66,-4.3),0,EAVE); s.seg((-6.66,4.3),(-9.1,4.3),0,EAVE)  # porch side walls under main roof
    s.roof_hip(-9.1,5.5,-4.3,4.3,EAVE,TOTAL,3.6,over=0.38)
    s.walls(5.5,8.6,-3.6,3.6,0,2.7)  # enclosed rear porches in lava, demoted (was blank cream)
    s.roof_hip(5.5,8.6,-3.6,3.6,2.7,3.9,1.4,over=0.22)

def openings(s):
    F=((-6.66,4.3),(-6.66,-4.3)); win(s,F,0.42,1.05,0.25,2.6,'door')  # door on recessed porch back wall
    for t in (0.16,0.72): win(s,F,t,1.25,1.0,2.8); pane12(s,F,t,1.25,1.0,2.8)
    for seg in (((-6.66,-4.3),(5.5,-4.3)),((5.5,4.3),(-6.66,4.3))):
        for t in (0.22,0.5,0.78): win(s,seg,t,1.25,1.0,2.8); pane12(s,seg,t,1.25,1.0,2.8)
    Bk=((8.6,-3.6),(8.6,3.6)); win(s,Bk,0.5,1.0,0.2,2.35,'door'); win(s,Bk,0.18,1.0,0.95,2.3); win(s,Bk,0.82,1.0,0.95,2.3)

def refinement(s):
    s.box(-9.1,-6.66,-4.3,4.3,0,0.45,mat='wall')  # inset porch floor, 8 ft deep
    s.box(-9.32,-8.48,-4.35,4.35,3.12,3.5,mat='wall')  # porch beam/entablature under main eave
    for v in (-3.95,3.95):  # battered stone corner piers, seated on porch floor, caps carry columns to beam
        s.box(-9.28,-8.52,v-0.42,v+0.42,0.45,1.0,mat='wall'); s.box(-9.2,-8.6,v-0.34,v+0.34,1.0,1.55,mat='wall')
        s.box(-9.3,-8.5,v-0.46,v+0.46,1.55,1.72,mat='trim'); s.column(-8.9,v,1.72,3.12,0.13)
    for v in (-1.4,1.4):  # square piers flanking centred entrance
        s.box(-9.22,-8.58,v-0.32,v+0.32,0.45,1.55,mat='wall'); s.box(-9.3,-8.5,v-0.4,v+0.4,1.55,1.72,mat='trim')
        s.column(-8.9,v,1.72,3.12,0.12)
    s.box(-9.18,-8.82,-3.55,-1.78,0.45,0.95,mat='wall'); s.box(-9.18,-8.82,1.78,3.55,0.45,0.95,mat='wall')  # low porch parapets, entrance gap
    steps(s,((-9.1,4.3),(-9.1,-4.3)),0.5,w=1.9,top=0.45,n=3)
    for u in (-5.5,1.9):  # curvilinear finials at roof points: stem + tapered cone, seated on ridge
        s.cyl(u,0,0.07,TOTAL-0.25,TOTAL+0.18,mat='accent',seg=8); s.cone(u,0,0.17,TOTAL+0.1,TOTAL+0.55,mat='accent',seg=10)

def build():
    s=UVSculptor(PTS,T,_th); s.B.c=tuple(T(0,0)); massing(s); openings(s); refinement(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 3.5 m/total 5.8 m one-story hip from photo.',photo_credit="NRHP nomination Photos PDF")
def main():
    # stage=3 + wall_color_from_stage: wall baseColorFactor reads as the
    # documented lava/brick colour, not the beige plain texture.
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=3,texture_from_stage=3,wall_color_from_stage=3))
if __name__=="__main__":
    main()
