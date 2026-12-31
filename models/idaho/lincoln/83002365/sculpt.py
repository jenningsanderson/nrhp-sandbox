#!/usr/bin/env python3
"""Darrah House and Water Tank House (83002365), NE of Shoshone, Shoshone, Idaho.
Evidence read/viewed: NPS nomination Section 7/description + Photos PDF in cache-tranche2-14. House one-and-half story approx 29 ft square, shingled truncated pyramidal roof, close enclosed eaves, narrow rear dormer with hipped roof; coursed-rubble walls; doors centred front/rear flanked by symmetrically-set windows, side walls two windows toward corners, double-hung sash, railroad-tie lintels. Water tank house 15 ft diameter/20 ft tall about 100 yards east - separate structure, not in this footprint. Photos of house and tank viewed.
MATCH: Nearest 8.2 m, 9.5x9.2 m vs documented 8.8 m square - defensible assumptive; distant candidates rejected. Tank house not modelled (one-of-several). Chosen GERS `8985bc1a-809d-44f3-a246-d5635f0bd527` v4, score 31.8, dist 8.2 m, area 87.4 m2, Overture release 2026-12-16.0. Anchor = footprint ring vertex-mean (-114.359808700, 42.981917425), never the NRHP point (-114.35972143999999, 42.98202985700004).
Footprint problem: one-of-several. Gaps: Dormer placed on rear slope; tank house/windmill not modelled. Mapillary not used.
No procedural generator; hand-sculpted explicit dimensions below. Clean final
script: no arguments, no stage parameter; rounds/stage-1..3.gltf are the
massing / openings / refinement saves; stage-5.gltf is this judge-fix build."""
import math, sys
from pathlib import Path
REF="83002365"; NAME='Darrah House and Water Tank House'; GERS="8985bc1a-809d-44f3-a246-d5635f0bd527"
ANG=87.6; EAVE=3.6; TOTAL=6.2; W=9.5; D=9.2
WALL=[0.24, 0.21, 0.19, 1]; ROOF=[0.34, 0.3, 0.26, 1]; ACCENT=[0.08, 0.11, 0.14, 1]; TEXTURE="stone"
ANCHOR=(-114.3598087,42.981917425)
FOOTPRINTS=[
 {'gersId': '8985bc1a-809d-44f3-a246-d5635f0bd527', 'version': 4, 'outline': [[-114.3598625, 42.9819622], [-114.3598674, 42.9818761], [-114.3597549, 42.9818726], [-114.35975, 42.9819588], [-114.3598625, 42.9819622]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000005000000a323b9fc07975cc04074f7efb07d45406179461108975cc0ad1cb51dae7d4540d9846a3906975cc054eb5800ae7d45401b2fdd2406975cc07c0272d3b07d4540a323b9fc07975cc04074f7efb07d4540",-114.3598087,42.981917425)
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
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    frustum(s,-W2,W2,-D2,D2,EAVE,TOTAL,3.35,over=0.18)  # truncated pyramid, small square cap

def openings(s):
    F=((W2,D2),(-W2,D2)); win(s,F,0.5,1.0,0.2,2.5,'door'); win(s,F,0.2,0.9,1.0,2.7); win(s,F,0.8,0.9,1.0,2.7)
    Bk=((-W2,-D2),(W2,-D2)); win(s,Bk,0.5,1.0,0.2,2.5,'door'); win(s,Bk,0.2,0.9,1.0,2.7); win(s,Bk,0.8,0.9,1.0,2.7)
    for seg in (((W2,-D2),(W2,D2)),((-W2,D2),(-W2,-D2))):
        win(s,seg,0.25,0.9,1.0,2.7); win(s,seg,0.75,0.9,1.0,2.7)

def refinement(s):
    band(s,-W2,W2,-D2,D2,3.38,3.6,'roof',0.07)  # enclosed eave toned down
    for seg,ts in ((((W2,D2),(-W2,D2)),(0.2,0.5,0.8)),(((-W2,-D2),(W2,-D2)),(0.2,0.5,0.8)),
                   (((W2,-D2),(W2,D2)),(0.25,0.75)),(((-W2,D2),(-W2,-D2)),(0.25,0.75))):
        for t in ts: panel(s,seg,t,1.18,2.74,2.92,'roof',0.09)  # dark railroad-tie lintels
    s.walls(-0.72,0.72,-3.95,-2.15,3.8,5.28,sides='EWS')  # narrow rear dormer projecting clear of rear slope
    frustum(s,-0.72,0.72,-3.95,-2.15,5.28,5.85,0.42,over=0.16)  # hipped dormer cap
    win(s,((-0.72,-3.95),(0.72,-3.95)),0.5,0.78,4.02,5.08)
    steps(s,((W2,D2),(-W2,D2)),0.5,w=1.6,top=0.3,n=2)

def build():
    s=UVSculptor(PTS,T,_th); s.B.c=tuple(T(0,0)); massing(s); openings(s); refinement(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 3.6 m/total 6.2 m, 1.5-story pyramidal form from photo; 29 ft square documented.',photo_credit="NRHP nomination Photos PDF")
def main():
    # stage=3 + wall_color_from_stage: wall baseColorFactor reads as the
    # documented lava/brick colour, not the beige plain texture.
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=3,texture_from_stage=3,wall_color_from_stage=3))
if __name__=="__main__":
    main()
