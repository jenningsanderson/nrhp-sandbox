#!/usr/bin/env python3
"""J.C. Penney Company Building (83002372), 104 S. Rail St., Shoshone, Idaho.
Evidence read/viewed: NPS nomination Section 7/description + Photos PDF in cache-tranche2-14. One-story commercial approx 42x92.5 ft, white-painted brick front facing railroad, recessed centred door flanked by display windows, mezzanine window row above, low false front, three stepdowns on side walls hiding flat roof, lava side/rear walls, rear wide centred double door with I-beam lintel and two rows of eight square-paned windows above, party wall with neighbouring store. Photos from north and southwest viewed; painted signage not lettered in model.
MATCH: Score 115/dist 0 but 808 m2 merged party-wall block vs documented 361 m2 building - too-big. Modelled documented 28.2x12.8 m building inset toward front of merged footprint; neighbouring candidates are parts of same block/other buildings, rejected as separate GERS. Chosen GERS `be4d6630-a2e6-4e5a-b300-d04095a0aa6a` v2, score 115.0, dist 0.0 m, area 808.1 m2, Overture release 2026-12-16.0. Anchor = footprint ring vertex-mean (-114.406642160, 42.935126400), never the NRHP point (-114.40670728599997, 42.935020663000046).
Footprint problem: too-big. Gaps: Exact inset within merged block unverified; signage/mural lettering not modelled. Mapillary not used.
No procedural generator; hand-sculpted explicit dimensions below. Clean final
script: no arguments, no stage parameter; rounds/stage-1..3.gltf are the
massing / openings / refinement saves; stage-5.gltf is this judge-fix build."""
import math, sys
from pathlib import Path
REF="83002372"; NAME='J.C. Penney Company Building'; GERS="be4d6630-a2e6-4e5a-b300-d04095a0aa6a"
ANG=64.3; EAVE=4.6; TOTAL=5.5; W=30.3; D=26.8
WALL=[0.82, 0.8, 0.76, 1]; ROOF=[0.23, 0.2, 0.18, 1]; ACCENT=[0.08, 0.11, 0.14, 1]; TEXTURE="brick"
ANCHOR=(-114.40664216,42.9351264)
FOOTPRINTS=[
 {'gersId': 'be4d6630-a2e6-4e5a-b300-d04095a0aa6a', 'version': 2, 'outline': [[-114.4063956, 42.9351684], [-114.406693, 42.9352724], [-114.406713, 42.9352416], [-114.4068533, 42.9350268], [-114.4065559, 42.9349228], [-114.4063956, 42.9351684]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000600000040cfb062029a5cc057201f99b3774540c7a01342079a5cc0fc6c8901b7774540ea76f695079a5cc0eaed2affb577454042716ce2099a5cc018714bf5ae774540bc9f0903059a5cc07324e18cab77454040cfb062029a5cc057201f99b3774540",-114.40664216,42.9351264)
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
    s.walls(-15.1,13.1,-2.4,10.4,0,EAVE)  # documented 92.5x42 ft inset in merged block
    s.box(-14.3,12.3,-1.6,9.6,EAVE-0.25,EAVE+0.05,mat='roof')  # inset flat roof, no slab over neighbours
    panel(s,((13.1,-2.4),(13.1,10.4)),0.5,12.8,EAVE,5.55,'wall',0.09)  # low false front, white brick
    for u0,u1,h in ((6.0,13.1,5.45),(-2.0,6.0,5.18),(-9.0,-2.0,4.92),(-15.1,-9.0,4.72)):  # three side step-downs hiding flat roof
        s.box(u0,u1,-2.58,-2.28,EAVE,h,mat='roof'); s.box(u0,u1,10.28,10.58,EAVE,h,mat='roof')

def openings(s):
    F=((13.1,-2.4),(13.1,10.4))  # storefront end
    win(s,F,0.5,1.8,0.1,3.3,'door'); win(s,F,0.18,3.6,0.5,3.3,'shop'); win(s,F,0.82,3.6,0.5,3.3,'shop')
    for t in (0.14,0.30,0.46,0.62,0.78,0.92): win(s,F,t,1.15,3.55,4.35,'plain')
    Bk=((-15.1,10.4),(-15.1,-2.4)); win(s,Bk,0.5,2.6,0.1,3.2,'door')
    panel(s,Bk,0.5,3.1,3.22,3.42,'accent',0.1)  # I-beam lintel over rear double door
    for row in (3.52,4.08):
        for i in range(8): win(s,Bk,0.075+i*0.121,0.62,row,row+0.44,'plain')  # rear: two rows of eight, clear of parapet
    win(s,((-15.1,-2.4),(13.1,-2.4)),0.92,2.8,0.6,3.2,'shop')  # west display near front

def refinement(s):
    panel(s,((13.1,-2.4),(13.1,10.4)),0.5,9.5,4.82,5.38,'accent',0.13)  # painted sign band, no lettering
    panel(s,((-15.1,-2.4),(13.1,-2.4)),0.5,28.0,0.1,4.62,'roof',0.035)  # lava side wall (south)
    panel(s,((13.1,10.4),(-15.1,10.4)),0.5,28.0,0.1,4.62,'roof',0.035)  # lava side wall (north, was white)
    panel(s,((-15.1,10.4),(-15.1,-2.4)),0.5,12.6,0.1,4.62,'roof',0.035)  # lava rear wall
    panel(s,((-15.1,-2.4),(13.1,-2.4)),0.955,3.4,0.1,4.62,'wall',0.05)  # white brick wraps ~5 ft onto west side at display

def build():
    s=UVSculptor(PTS,T,_th); s.B.c=tuple(T(0,0)); massing(s); openings(s); refinement(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.6 m/false front 5.5 m; ~12 ft ceiling documented.',photo_credit="NRHP nomination Photos PDF")
def main():
    # stage=3 + wall_color_from_stage: wall baseColorFactor reads as the
    # documented lava/brick colour, not the beige plain texture.
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=3,texture_from_stage=3,wall_color_from_stage=3))
if __name__=="__main__":
    main()
