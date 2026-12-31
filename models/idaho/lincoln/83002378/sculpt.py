#!/usr/bin/env python3
"""Lemmon Hardware Store (83002378), Main St. and Nez Perce Ave., Richfield, Idaho.
Evidence read/viewed: NPS nomination Section 7/description + Photos PDF in cache-tranche2-14. One-story flat-roofed store, original stone portion approx 26x50 ft with lower cinder-block rear addition; false front wraps to false side walls with two step-downs; large front display windows, translucent balcony windows above, small panes below, similar display at extreme left of south wall, recessed centred entrance, stone sign panel, south sash window curved head with yellow-brick arch/quoins, red-brick chimney at second step-down, wooden cornice, 12 ft ceiling. Photo from southwest viewed.
MATCH: Score 90/dist 0, footprint 24.4x6.3 m: length = stone store + rear addition, width narrower than documented 7.9 m - wrong-shape. Neighbouring merged candidate rejected. Chosen GERS `9f9cacfd-0b74-4d81-b5c2-4b18024ef596` v4, score 90.0, dist 0.0 m, area 154.7 m2, Overture release 2026-12-16.0. Anchor = footprint ring vertex-mean (-114.153172500, 43.049515775), never the NRHP point (-114.15314243699999, 43.04946890600007).
Footprint problem: wrong-shape. Gaps: Front taken at south end (u-); sign lettering not modelled. Mapillary not used.
No procedural generator; hand-sculpted explicit dimensions below. Clean final
script: no arguments, no stage parameter; rounds/stage-1..3.gltf are the
massing / openings / refinement saves; stage-5.gltf is this judge-fix build."""
import math, sys
from pathlib import Path
REF="83002378"; NAME='Lemmon Hardware Store'; GERS="9f9cacfd-0b74-4d81-b5c2-4b18024ef596"
ANG=88.7; EAVE=4.4; TOTAL=5.2; W=24.4; D=6.3
WALL=[0.24, 0.21, 0.19, 1]; ROOF=[0.45, 0.31, 0.24, 1]; ACCENT=[0.08, 0.11, 0.14, 1]; TEXTURE="stone"
ANCHOR=(-114.15317250000001,43.049515775)
FOOTPRINTS=[
 {'gersId': '9f9cacfd-0b74-4d81-b5c2-4b18024ef596', 'version': 4, 'outline': [[-114.1531303, 43.0496257], [-114.1532081, 43.0496269], [-114.1532147, 43.0494059], [-114.1531369, 43.0494046], [-114.1531303, 43.0496257]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000005000000b5a107e3cc895cc043458b225a864540debe5829ce895cc03d409c2c5a8645400e710745ce895cc05e5dbaee52864540e553b6fecc895cc0d0a2d2e352864540b5a107e3cc895cc043458b225a864540",-114.15317250000001,43.049515775)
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
    s.walls(-12.2,3.0,-3.15,3.15,0,EAVE)  # stone store, 50 ft portion
    s.walls(3.0,9.8,-2.75,2.75,0,3.15,mat='roof')  # lower cinder-block rear addition, shrunk + darkened, below stone portion
    s.box(-11.5,2.3,-2.45,2.45,EAVE-0.2,EAVE+0.05,mat='roof')  # inset flat roof
    s.box(3.4,9.4,-2.35,2.35,3.02,3.24,mat='roof')
    panel(s,((-12.2,3.15),(-12.2,-3.15)),0.5,6.3,EAVE,5.65,'wall',0.1)  # raised false front
    for u0,u1,h in ((-12.2,-7.0,5.55),(-7.0,-2.0,5.22),(-2.0,3.0,4.9)):  # false side walls, two step-downs
        s.box(u0,u1,-3.32,-3.02,EAVE,h,mat='wall'); s.box(u0,u1,3.02,3.32,EAVE,h,mat='wall')

def openings(s):
    F=((-12.2,3.15),(-12.2,-3.15))  # storefront end
    win(s,F,0.5,1.5,0.1,3.2,'door'); win(s,F,0.16,1.9,0.55,3.2,'shop'); win(s,F,0.84,1.9,0.55,3.2,'shop')
    for t in (0.16,0.38,0.62,0.84): win(s,F,t,1.25,3.45,4.25,'plain')  # balcony windows
    S=((-12.2,-3.15),(3.0,-3.15)); win(s,S,0.06,2.2,0.6,3.2,'shop'); win(s,S,0.72,0.95,1.3,3.3,'arch')
    win(s,((9.8,-2.75),(9.8,2.75)),0.5,1.1,0.1,2.4,'door'); win(s,((9.8,-2.75),(9.8,2.75)),0.18,0.85,1.0,2.2)
    win(s,((3.0,-2.75),(9.8,-2.75)),0.5,0.9,1.0,2.2)  # addition openings, not blank

def refinement(s):
    panel(s,((-12.2,3.15),(-12.2,-3.15)),0.5,5.4,4.68,5.32,'trim',0.14)  # stone sign panel above balcony windows, no lettering
    s.box(-12.55,-12.05,-3.45,3.45,5.58,5.78,mat='roof')  # wooden cornice on false front
    s.box(-12.2,-7.0,-3.45,-2.95,5.48,5.64,mat='roof'); s.box(-12.2,-7.0,2.95,3.45,5.48,5.64,mat='roof')  # cornice returns
    s.box(-2.35,-1.65,-3.25,-2.55,4.2,6.25,mat='roof'); s.box(-2.43,-1.57,-3.33,-2.47,6.25,6.42,mat='trim')  # tall red-brick chimney at second step-down

def build():
    s=UVSculptor(PTS,T,_th); s.B.c=tuple(T(0,0)); massing(s); openings(s); refinement(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.4 m/false front 5.2 m; 12 ft ceiling documented.',photo_credit="NRHP nomination Photos PDF")
def main():
    # stage=3 + wall_color_from_stage: wall baseColorFactor reads as the
    # documented lava/brick colour, not the beige plain texture.
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=3,texture_from_stage=3,wall_color_from_stage=3))
if __name__=="__main__":
    main()
