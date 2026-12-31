#!/usr/bin/env python3
"""Allred, Ezra, Cottage (82000259), 159 Main St., Paris, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF. 1890s squarish hip-and-ridge shiplap frame cottage, Queen Anne detail: square shed-roofed outset porch at left front on milled posts (2 free,2 engaged) with angular spindlework under eaves, transomed entrance, large window right of porch with stained-glass upper light and molded head, large gable above it with octagonal shingles, perforated bargeboards, sunburst/coffer apron, one corbelled brick interior chimney. Granary (square flat-laid 2x4 tiers, batten east door, 45deg N-S gable, corrugated metal, rear lean-to) is a second contributing building not in chosen footprint. Photos: cottage from northeast, granary from northeast.
MATCH: Chosen top candidate score 37.8 dist 2.2m area 72.8m2 10.1x7.2m = cottage; rejected 155m2 merged block south. Granary footprint not matched, flagged one-of-several, cottage modelled only.
Anchor = footprint ring vertex-mean (-111.4014235, 42.2303495), never NRHP point (-111.40151137499998, 42.23035752700008).
Footprint problem: one-of-several. Gaps: Front taken east to Main St, porch north-left, gable south-right per photo; granary unmodelled.
No procedural generator; hand-sculpted explicit dimensions below. Clean final
script: no arguments, no stage parameter; rounds/stage-1..3.gltf are the
massing / openings / refinement saves of this same build."""
REF="82000259"; NAME='Allred, Ezra, Cottage'; GERS="2e31a4a6-8f00-4ccf-b679-72f6743f78dc"
ANG=0; EAVE=3.3; TOTAL=6.2; CX=-0.000; CY=-0.000  # bbox centre rel. ring-mean anchor
WALL=[0.84, 0.8, 0.7, 1]; ROOF=[0.4, 0.36, 0.32, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="clapboard"  # dark plain sash
TRIM=[0.94, 0.92, 0.86, 1]  # second documented tone
ANCHOR=(-111.4014235,42.2303495)
FOOTPRINTS=[
 {'gersId': '2e31a4a6-8f00-4ccf-b679-72f6743f78dc', 'version': 2, 'outline': [[-111.401485, 42.230317], [-111.401362, 42.230317], [-111.401362, 42.230382], [-111.401485, 42.230382], [-111.401485, 42.230317]]},
]
WKB="01030000000100000005000000693524eeb1d95bc03e5b07077b1d4540dcf63deaafd95bc03e5b07077b1d4540dcf63deaafd95bc025cb49287d1d4540693524eeb1d95bc025cb49287d1d4540693524eeb1d95bc03e5b07077b1d4540"
HEIGHT_NOTE="Eave 3.3m/total 6.2m from nomination stories/dimensions and photo proportion; footprint 10.1x7.2m."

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
    pwalls(s,-5.0,3.4,-3.6,3.6,0,EAVE)  # squarish cottage inset, front east
    s.roof_hip(-5.0,3.4,-3.6,3.6,EAVE,TOTAL,2.4,over=0.4)  # hip-and-ridge
    # large shingled front gable above the stained-glass window
    pwalls(s,2.4,3.45,-3.8,-0.2,EAVE-0.15,EAVE+1.75,sides='ENS')
    s.roof_gable(2.2,3.65,-3.8,-0.2,EAVE+1.75,6.65,axis='u',over=0.28,gable='trim')
def openings(s):
    E=FE(3.4,-3.6,3.6); win(s,E,0.22,1.65,0.8,2.9)  # large stained-glass-head window
    panel(s,E,0.22,1.65,2.45,2.9,'trim',0.19)  # stained-glass upper light band
    win(s,E,0.74,1.15,0.15,2.75,'door')  # transomed entrance under porch
    win(s,FE(3.45,-3.8,-0.2),0.5,0.95,3.85,4.95)  # gable window
    for seg in (FN(-5.0,3.4,3.6),FS(-5.0,3.4,-3.6)):
        for tt in (0.3,0.65): win(s,seg,tt,0.95,0.9,2.7)
    win(s,FW(-5.0,-3.6,3.6),0.5,0.95,0.9,2.7)
def refinement(s):
    # square outset porch, documented depth, milled posts + spindlework
    s.box(3.4,5.15,0.55,3.65,0,0.28,mat='trim')  # porch deck
    s.roof_hip(3.3,5.25,0.45,3.75,3.05,3.75,1.0,over=0.16)  # porch hip roof
    for v in (0.85,3.35):
        s.column(4.95,v,0.28,3.05,0.13)
        s.box(4.78,5.12,v-0.17,v+0.17,2.62,2.82,mat='trim')  # post capital
    s.rail(FE(4.95,0.85,3.35),2.45,2.95,n=8)  # angular spindlework frieze
    s.rail(FS(3.5,4.95,0.7),0.35,0.95,n=5); s.rail(FN(3.5,4.95,3.5),0.35,0.95,n=5)
    band(s,3.25,3.6,-3.8,-0.2,3.15,3.6,'trim',0.08)  # sunburst/coffer apron
    panel(s,FE(3.52,-3.8,-0.2),0.5,1.5,3.25,3.55,'trim',0.1)
    s.chimney(-1.2,0.6,4.8,6.5,0.72,mat='wall')
    steps(s,FE(5.15,0.55,3.65),0.5,w=1.7,top=0.3,n=2)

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
