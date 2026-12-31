#!/usr/bin/env python3
"""Johnson, Louis, Barn (83002373), SW of Richfield, Richfield, Idaho.
Evidence read/viewed: NPS nomination Section 7/description + Photos PDF in cache-tranche2-14. Barn approx 39x100 ft, shingled gambrel roof flared enclosed eaves, stone walls ~10 ft with frame extension ~6 ft above, nine symmetrically-spaced square four-pane windows on side walls at top of stone wall, shiplap gables, two square windows at gable peak flanking sliding hay door below pointed hay hood, loft door right of gable with outside staircase. Photo from northeast viewed.
MATCH: Score 90/dist 0, footprint 30.9x11.4 m vs documented 30.5x11.9 m - strong; outline irregular (312 vs 363 m2) hence wrong-shape. Next candidate is a separate building. Chosen GERS `36e71eac-3a44-479a-90df-dca2b5e60aaf` v4, score 90.0, dist 0.0 m, area 312.2 m2, Overture release 2026-12-16.0. Anchor = footprint ring vertex-mean (-114.229911075, 43.026603388), never the NRHP point (-114.22992549499997, 43.02659305700007).
Footprint problem: wrong-shape. Gaps: Gable front taken at south end (u+); cow opening in side wall not modelled. Mapillary not used.
No procedural generator; hand-sculpted explicit dimensions below. Clean final
script: no arguments, no stage parameter; rounds/stage-1..3.gltf are the
massing / openings / refinement saves; stage-5.gltf is this judge-fix build."""
import math, sys
from pathlib import Path
REF="83002373"; NAME='Johnson, Louis, Barn'; GERS="36e71eac-3a44-479a-90df-dca2b5e60aaf"
ANG=-89.2; EAVE=4.9; TOTAL=8.6; W=30.9; D=11.4
WALL=[0.24, 0.21, 0.19, 1]; ROOF=[0.3, 0.26, 0.22, 1]; ACCENT=[0.08, 0.11, 0.14, 1]; TEXTURE="stone"
ANCHOR=(-114.229911075,43.0266033875)
FOOTPRINTS=[
 {'gersId': '36e71eac-3a44-479a-90df-dca2b5e60aaf', 'version': 4, 'outline': [[-114.2299365, 43.0265602], [-114.2299352, 43.0264955], [-114.229836, 43.0264966], [-114.2298414, 43.0267759], [-114.229982, 43.0267745], [-114.2299783, 43.0265814], [-114.2298898, 43.0265823], [-114.2298894, 43.0265607], [-114.2299365, 43.0265602]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000900000007ea9447b78e5cc007301b5366834540c00c2142b78e5cc0dffe5c346483454062dc0da2b58e5cc0443a973d648345401411b4b8b58e5cc0156987646d834540cc2a6c06b88e5cc0f2eec8586d8345408a52e7f6b78e5cc048d7f10467834540c62bb583b68e5cc084937e0c678345409dac0782b68e5cc0efed4c576683454007ea9447b78e5cc007301b5366834540",-114.229911075,43.0266033875)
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
    vm=(v0+v1)/2; d=(v1-v0)/2; hm=eave+(total-eave)*0.60; inset=d*0.22  # steep lower / shallow upper gambrel
    for sgn in (-1,1):
        ve=vm+sgn*(d+over); vk=vm+sgn*(d-inset)
        s.B.roof_quad('roof',(T(u0-over,ve),eave),(T(u1+over,ve),eave),(T(u1+over,vk),hm),(T(u0-over,vk),hm)) if sgn<0 else s.B.roof_quad('roof',(T(u1+over,ve),eave),(T(u0-over,ve),eave),(T(u0-over,vk),hm),(T(u1+over,vk),hm))
        if sgn<0: s.B.roof_quad('roof',(T(u0-over,vk),hm),(T(u1+over,vk),hm),(T(u1+over,vm),total),(T(u0-over,vm),total))
        else: s.B.roof_quad('roof',(T(u1+over,vk),hm),(T(u0-over,vk),hm),(T(u0-over,vm),total),(T(u1+over,vm),total))
    for u in (u0,u1):
        pts=[(v0,eave),(vm-d+inset,hm),(vm,total),(vm+d-inset,hm),(v1,eave)]
        for i in range(1,len(pts)-1):
            s.B.g.triangle('roof',P(T(u,pts[0][0]),pts[0][1]),P(T(u,pts[i][0]),pts[i][1]),P(T(u,pts[i+1][0]),pts[i+1][1]))  # dark shiplap gable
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
    s.walls(-W2,W2,-D2,D2,0,3.0)  # stone walls ~10 ft
    s.walls(-W2,W2,-D2,D2,3.0,EAVE,mat='roof')  # dark shiplap frame extension above stone (was cream)
    gambrel(s,-W2,W2,-D2,D2,EAVE,TOTAL,over=0.48)  # true gambrel, flared enclosed eaves

def openings(s):
    for seg in (((-W2,-D2),(W2,-D2)),((W2,D2),(-W2,D2))):
        for i in range(9): win(s,seg,0.07+i*0.1075,1.0,2.05,3.05,'sashv')  # nine square four-pane side windows at top of stone wall
    F=((W2,-D2),(W2,D2)); win(s,F,0.5,2.2,4.9,6.9,'door')  # hay door
    win(s,F,0.32,0.8,6.6,7.4,'plain'); win(s,F,0.68,0.8,6.6,7.4,'plain')
    win(s,F,0.82,1.0,3.1,4.7,'door'); win(s,F,0.5,2.6,0.1,3.0,'door')
    Bk=((-W2,D2),(-W2,-D2)); win(s,Bk,0.5,2.4,0.1,3.2,'door')  # rear ground door only; undocumented rear gable pair removed

def refinement(s):
    band(s,-W2,W2,-D2,D2,2.95,3.14,'roof',0.07)  # stone/frame junction, dark
    s.box(W2-0.1,W2+0.95,-0.95,0.95,6.95,7.18,mat='roof')  # pointed hay hood over hay door
    for i in range(8):  # open-riser outside stair to loft door (treads + posts, not a solid ramp)
        u=W2+0.32+i*0.3; h=3.0-i*0.37; s.box(u-0.16,u+0.16,3.15,4.25,h-0.07,h,mat='roof')
    s.box(W2+2.28,W2+2.42,3.2,3.34,0,0.62,mat='roof'); s.box(W2+1.05,W2+1.19,4.06,4.2,0,1.95,mat='roof')

def build():
    s=UVSculptor(PTS,T,_th); s.B.c=tuple(T(0,0)); massing(s); openings(s); refinement(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Stone 3.0 m + frame to eave 4.9 m, gambrel total 8.6 m from photo.',photo_credit="NRHP nomination Photos PDF")
def main():
    # stage=3 + wall_color_from_stage: wall baseColorFactor reads as the
    # documented lava/brick colour, not the beige plain texture.
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=3,texture_from_stage=3,wall_color_from_stage=3))
if __name__=="__main__":
    main()
