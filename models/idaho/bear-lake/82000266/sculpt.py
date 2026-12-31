#!/usr/bin/env python3
"""Budge Cottage (82000266), Center St., Paris, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF. Late-1880s simple rectangular shiplap frame cabin, gabled roof lateral ridge, hall-and-parlor openings entry centered long side flanked by windows, stone foundation, ornament elaborated: pedimentally-gabled outset porch on turned posts free+engaged with turned side balusters, molded window heads, undereave bed molding in gables, corner framing, one chimney at left end. Photo from southeast (derelict).
MATCH: Only candidate within 400m: score 29.0 dist 11.0m but area 194.7m2 rotated 16.8x18.7m polygon far larger than documented small cabin: too-big. Cabin inset at documented scale (~8.5x6m) centred in footprint, demoted.
Anchor = footprint ring vertex-mean (-111.4055150, 42.2271738), never NRHP point (-111.40561032199997, 42.22701078100005).
Footprint problem: too-big. Gaps: Inset scale/orientation from text/photo; footprint identity of site only.
No procedural generator; hand-sculpted explicit dimensions below. Clean final
script: no arguments, no stage parameter; rounds/stage-1..3.gltf are the
massing / openings / refinement saves of this same build."""
REF="82000266"; NAME='Budge Cottage'; GERS="fc402739-d45a-4d0e-bf2f-c268a90806d1"
ANG=-14; EAVE=3.1; TOTAL=5.6; CX=0.742; CY=0.193  # bbox centre rel. ring-mean anchor
WALL=[0.66, 0.58, 0.48, 1]; ROOF=[0.38, 0.34, 0.3, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="clapboard"  # dark plain sash
TRIM=[0.9, 0.86, 0.78, 1]  # second documented tone
ANCHOR=(-111.4055150,42.2271738)
FOOTPRINTS=[
 {'gersId': 'fc402739-d45a-4d0e-bf2f-c268a90806d1', 'version': 2, 'outline': [[-111.405608, 42.227113], [-111.405489, 42.227091], [-111.405404, 42.227231], [-111.405559, 42.22726], [-111.405608, 42.227113]]},
]
WKB="01030000000100000005000000bebf417bf5d95bc08cbfed09121d4540d1782288f3d95bc0a41b6151111d4540ba6a9e23f2d95bc096d1c8e7151d45404d66bcadf4d95bc030d80ddb161d4540bebf417bf5d95bc08cbfed09121d4540"
HEIGHT_NOTE="Eave 3.1m/total 5.6m from nomination stories/dimensions and photo proportion; footprint 16.8x18.7m."

import json, math, sys
from pathlib import Path
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb(WKB,ANCHOR[0],ANCHOR[1])
T0,_th=uv_transform(ANG)
def T(u,v):
    x,y=T0(u,v); return [x+CX,y+CY]
# Plain openings: single-quad dark glazing proud of wall (off 0.16), trim
# frame behind, meeting rail for sash; exterior on RIGHT of a->b.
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
        _shape(s,seg,t,'accent',out(w,h0,h1),0.16)
        _quad(s,seg,t,'trim',-w/2,w/2,(h0+h1)/2-0.035,(h0+h1)/2+0.035,0.20)
        _quad(s,seg,t,'trim',-w/2-0.14,w/2+0.14,h0-0.16,h0-0.03,0.09); return
    _quad(s,seg,t,'trim',-w/2-0.13,w/2+0.13,h0-0.10,h1+0.10,0.10)
    _quad(s,seg,t,'accent',-w/2,w/2,h0,h1,0.16)
    if kind=='sash': _quad(s,seg,t,'trim',-w/2,w/2,(h0+h1)/2-0.04,(h0+h1)/2+0.04,0.20)
    elif kind=='shop':
        n=max(1,int(w/1.15))
        for i in range(1,n): _quad(s,seg,t,'trim',-w/2+w*i/n-0.035,-w/2+w*i/n+0.035,h0,h1,0.20)
        _quad(s,seg,t,'trim',-w/2,w/2,h1-0.55,h1-0.47,0.20)
    elif kind=='door':
        _quad(s,seg,t,'trim',-w*0.30,w*0.30,h1-0.85,h1-0.18,0.20)
        if w>1.3: _quad(s,seg,t,'trim',-0.04,0.04,h0,h1,0.205)
def panel(s,seg,t,w,h0,h1,mat='trim',off=0.05): _quad(s,seg,t,mat,-w/2,w/2,h0,h1,off)
def band(s,u0,u1,v0,v1,h0,h1,mat='trim',off=0.06):
    for seg in (((u0,v0),(u1,v0)),((u1,v1),(u0,v1)),((u1,v0),(u1,v1)),((u0,v1),(u0,v0))):
        L=math.hypot(seg[1][0]-seg[0][0],seg[1][1]-seg[0][1])
        n=max(1,int(L/1.25))
        for i in range(n): _quad(s,seg,(i+0.5)/n,mat,-L/n/2,L/n/2,h0,h1,off)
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
        pa,pb,qa,qb=a[k],a[(k+1)%4],b[k],b[(k+1)%4]
        L=math.hypot(pb[0]-pa[0],pb[1]-pa[1]); n=max(1,int(L/1.25+0.5))
        for i in range(n):
            f0,f1=i/n,(i+1)/n
            p=[(pa[0]+(pb[0]-pa[0])*f0,pa[1]+(pb[1]-pa[1])*f0),
               (pa[0]+(pb[0]-pa[0])*f1,pa[1]+(pb[1]-pa[1])*f1),
               (qa[0]+(qb[0]-qa[0])*f1,qa[1]+(qb[1]-qa[1])*f1),
               (qa[0]+(qb[0]-qa[0])*f0,qa[1]+(qb[1]-qa[1])*f0)]
            pts=[]
            for (u,v),h in zip(p,[h0,h0,h1,h1]):
                x,y=T(u,v); pts.append([x,h,-y])
            s.B.g.quad(mat,*pts,u=1,v=1)
    s.box(b[0][0],b[2][0],b[0][1],b[2][1],h1-0.06,h1,mat=mat)
def mansard(s,u0,u1,v0,v1,h0,h1,inset=1.3):
    # true mansard profile: near-vertical flared lower slope (small inset,
    # most of the rise) breaking to a shallow hipped cap
    lo=inset*0.40; brk=h1-0.55
    frustum(s,u0,u1,v0,v1,h0,brk,lo,over=0.32)
    band(s,u0+lo,u1-lo,v0+lo,v1-lo,brk-0.14,brk,'trim',0.05)  # break course
    s.roof_hip(u0+lo,u1-lo,v0+lo,v1-lo,brk,h1,1.05,over=0.04)
def gambrel(s,u0,u1,v0,v1,eave,top,axis='v'):
    # true gambrel: steep lower + shallow upper slopes, gable ends
    mid=eave+(top-eave)*0.55
    if axis=='v':
        um=(u0+u1)/2; inset=(u1-u0)*0.22
        for sgn,ue in ((-1,u0),(1,u1)):
            ui=um+sgn*((u1-u0)/2-inset)
            for a,b,c,d,ha,hb in [((ue,v0),(ue,v1),(ui,v1),(ui,v0),eave,mid),
                                  ((ui,v0),(ui,v1),(um,v1),(um,v0),mid,top)]:
                pts=[]
                for (u,v),h in zip([a,b,c,d],[ha,ha,hb,hb]):
                    x,y=T(u,v); pts.append([x,h,-y])
                if sgn<0: pts=[pts[1],pts[0],pts[3],pts[2]]
                s.B.g.quad('roof',*pts,u=3,v=2)
        for v in (v0,v1):
            prof=[(u0,eave),(u0+inset,mid),(um,top),(u1-inset,mid),(u1,eave)]
            pts=[]
            for u,h in prof:
                x,y=T(u,v); pts.append([x,h,-y])
            for i in range(1,len(pts)-1): s.B.g.triangle('wall',pts[0],pts[i],pts[i+1])
    else:
        vm=(v0+v1)/2; inset=(v1-v0)*0.22
        for sgn,ve in ((-1,v0),(1,v1)):
            vi=vm+sgn*((v1-v0)/2-inset)
            for a,b,c,d,ha,hb in [((u0,ve),(u1,ve),(u1,vi),(u0,vi),eave,mid),
                                  ((u0,vi),(u1,vi),(u1,vm),(u0,vm),mid,top)]:
                pts=[]
                for (u,v),h in zip([a,b,c,d],[ha,ha,hb,hb]):
                    x,y=T(u,v); pts.append([x,h,-y])
                if sgn>0: pts=[pts[1],pts[0],pts[3],pts[2]]
                s.B.g.quad('roof',*pts,u=3,v=2)
        for u in (u0,u1):
            prof=[(v0,eave),(v0+inset,mid),(vm,top),(v1-inset,mid),(v1,eave)]
            pts=[]
            for v,h in prof:
                x,y=T(u,v); pts.append([x,h,-y])
            for i in range(1,len(pts)-1): s.B.g.triangle('wall',pts[0],pts[i],pts[i+1])
def dormer(s,u,v,face,h_base,w=1.1,h=1.3,depth=1.2):
    if face in 'SN':
        v1=v+depth if face=='S' else v-depth
        pwalls(s,u-w/2,u+w/2,min(v,v1),max(v,v1),h_base,h_base+h,mat='trim',sides='EW'+face)
        s.roof_gable(u-w/2,u+w/2,min(v,v1),max(v,v1),h_base+h,h_base+h+w*0.45,axis='v',over=0.14,gable='trim')
        seg=((u-w/2,v),(u+w/2,v)) if face=='S' else ((u+w/2,v),(u-w/2,v))
    else:
        u1=u+depth if face=='W' else u-depth
        pwalls(s,min(u,u1),max(u,u1),v-w/2,v+w/2,h_base,h_base+h,mat='trim',sides='NS'+face)
        s.roof_gable(min(u,u1),max(u,u1),v-w/2,v+w/2,h_base+h,h_base+h+w*0.45,axis='u',over=0.14,gable='trim')
        seg=((u,v+w/2),(u,v-w/2)) if face=='W' else ((u,v-w/2),(u,v+w/2))
    win(s,seg,0.5,w*0.6,h_base+0.2,h_base+h-0.15)
def pwalls(s,u0,u1,v0,v1,h0,h1,mat='wall',sides='NESW'):
    # panelized walls (~1.6 m panels) for painter/z-buffer sorting
    def split(a,b):
        n=max(1,int(abs(b-a)/1.25+0.5)); return [(a+(b-a)*i/n,a+(b-a)*(i+1)/n) for i in range(n)]
    if 'N' in sides:
        for a,b in split(u0,u1): s.seg((a,v1),(b,v1),h0,h1,mat)
    if 'S' in sides:
        for a,b in split(u0,u1): s.seg((b,v0),(a,v0),h0,h1,mat)
    if 'E' in sides:
        for a,b in split(v0,v1): s.seg((u1,a),(u1,b),h0,h1,mat)
    if 'W' in sides:
        for a,b in split(v0,v1): s.seg((u0,b),(u0,a),h0,h1,mat)
def FS(u0,u1,v): return ((u0,v),(u1,v))
def FN(u0,u1,v): return ((u1,v),(u0,v))
def FE(u,v0,v1): return ((u,v0),(u,v1))
def FW(u,v0,v1): return ((u,v1),(u,v0))

def plinth(s,h=0.4):
    # merged/oversize outline remainder demoted to a low muted plinth;
    # footprint ring (anchor coords) inverse-rotated into sculpt u/v
    c,sn=math.cos(_th),math.sin(_th)
    pts=[((x-CX)*c+(y-CY)*sn,-(x-CX)*sn+(y-CY)*c) for x,y in PTS]
    s.prism(pts,0,h,mat='roof',cap='roof')

def massing(s):
    plinth(s,0.4)  # oversize rotated outline remainder demoted
    pwalls(s,-4.25,4.25,-3.0,3.0,0,EAVE)  # documented small cabin inset, aligned to outline
    s.roof_gable(-4.25,4.25,-3.0,3.0,EAVE,TOTAL,axis='u',over=0.4)
def openings(s):
    F=FS(-4.25,4.25,-3.0); win(s,F,0.5,1.05,0.15,2.55,'door')
    win(s,F,0.2,0.95,0.9,2.5); win(s,F,0.8,0.95,0.9,2.5)
    for tt in (0.3,0.7): win(s,FN(-4.25,4.25,3.0),tt,0.9,0.9,2.5)
    win(s,FE(4.25,-3.0,3.0),0.5,0.85,1.0,2.4); win(s,FW(-4.25,-3.0,3.0),0.5,0.85,1.0,2.4)
def refinement(s):
    band(s,-4.25,4.25,-3.0,3.0,0,0.5,'roof',0.07)  # stone foundation
    band(s,-4.25,4.25,-3.0,3.0,2.85,3.1,'trim',0.08)  # undereave bed molding
    for u,v in ((-4.25,-3.0),(4.25,-3.0),(-4.25,3.0),(4.25,3.0)):
        s.box(u-0.13,u+0.13,v-0.13,v+0.13,0.5,EAVE,mat='trim')  # corner framing
    pwalls(s,-1.3,1.3,-4.3,-3.0,2.55,2.75,sides='EW')
    s.roof_gable(-1.3,1.3,-4.3,-3.0,2.75,3.6,axis='v',over=0.18,gable='trim')  # pedimented porch
    for u in (-1.15,1.15): s.column(u,-4.15,0,2.6,0.11)
    s.rail(FS(-1.25,-0.55,-4.2),0.25,0.9,n=4); s.rail(FS(0.55,1.25,-4.2),0.25,0.9,n=4)
    s.chimney(-4.0,0,3.4,5.9,0.68,mat='wall')
    steps(s,FS(-1.3,1.3,-4.3),0.5,w=1.6,top=0.3,n=2)

def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.25); s.B.c=tuple(T(0,0))
    massing(s); openings(s); refinement(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,HEIGHT_NOTE,photo_credit="NRHP nomination Photos PDF / Idaho SHPO")
def main():
    # white baseColorFactor on textured wall (texture carries WALL tint);
    # trim recoloured to second documented tone; roof/accent explicit.
    res=write_model(SPEC,build().B.g,HERE,"candidate",stage=3,wall_color_from_stage=3,wall_color=[1,1,1,1])
    p=HERE/"candidate.gltf"; d=json.loads(p.read_text())
    for m in d["materials"]:
        m["pbrMetallicRoughness"]["baseColorFactor"]={'wall':[1,1,1,1],'roof':ROOF,'trim':TRIM,'accent':ACCENT}[m["name"]]
    p.write_text(json.dumps(d,separators=(',',':'))); print(REF,res)
if __name__=="__main__":
    main()
