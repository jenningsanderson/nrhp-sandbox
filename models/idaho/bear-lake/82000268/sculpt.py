#!/usr/bin/env python3
"""Budge, Julia, House (82000268), 57 W. 1st, North, Paris, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF. 1890s one-story tee-shaped shiplap frame cottage, front-facing gabled main block, gabled ell emerging at left, hip-and-ridge porch filling intersection, hipped rear section, one-room-wide main sections, entrances from front porch into both wings, porch hipped toward intersection on single turned post left front corner (others lost), scalloped bargeboards small pendant finials front/side gables, shed window heads curvilinear brackets, sash windows doubled on right front wing, corner framing. Photo from northeast.
MATCH: Chosen score 39.6 dist 0.4m area 142.5m2 trapezoid 11.0x15.4m = cottage incl. rear section.
Anchor = footprint ring vertex-mean (-111.4024108, 42.2287155), never NRHP point (-111.40246999199996, 42.22864298200005).
Footprint problem: none. Gaps: Front north; T split/porch from photo.
No procedural generator; hand-sculpted explicit dimensions below. Clean final
script: no arguments, no stage parameter; rounds/stage-1..3.gltf are the
massing / openings / refinement saves of this same build."""
REF="82000268"; NAME='Budge, Julia, House'; GERS="0e7b479a-592e-40e3-8013-1f1a4d2c3858"
ANG=0; EAVE=3.2; TOTAL=5.8; CX=0.886; CY=0.000  # bbox centre rel. ring-mean anchor
WALL=[0.86, 0.82, 0.74, 1]; ROOF=[0.42, 0.38, 0.34, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="clapboard"  # dark plain sash
TRIM=[0.95, 0.92, 0.86, 1]  # second documented tone
ANCHOR=(-111.4024108,42.2287155)
FOOTPRINTS=[
 {'gersId': '0e7b479a-592e-40e3-8013-1f1a4d2c3858', 'version': 1, 'outline': [[-111.402467, 42.228785], [-111.402467, 42.228646], [-111.402333, 42.228646], [-111.402376, 42.228785], [-111.402467, 42.228785]]},
]
WKB="0103000000010000000500000008aef204c2d95bc05e68aed3481d454008aef204c2d95bc03c2eaa45441d45408046e9d2bfd95bc03c2eaa45441d4540802c4487c0d95bc05e68aed3481d454008aef204c2d95bc05e68aed3481d4540"
HEIGHT_NOTE="Eave 3.2m/total 5.8m from nomination stories/dimensions and photo proportion; footprint 11.0x15.4m."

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
    pwalls(s,0.6,5.0,-0.6,6.8,0,EAVE)  # front-facing gabled main block
    s.roof_gable(0.6,5.0,-0.6,6.8,EAVE,5.8,axis='v',over=0.4)
    pwalls(s,-4.6,0.6,2.2,6.0,0,3.0)  # gabled ell at left
    s.roof_gable(-4.6,0.6,2.2,6.0,3.0,5.0,axis='u',over=0.35)
    pwalls(s,-3.2,3.2,-6.8,-0.6,0,2.9)  # hipped rear section
    s.roof_hip(-3.2,3.2,-6.8,-0.6,2.9,4.9,1.8,over=0.35)
def openings(s):
    F=FN(0.6,5.0,6.8)
    win(s,F,0.36,0.85,0.9,2.6); win(s,F,0.6,0.85,0.9,2.6)  # doubled sash, right front wing
    win(s,F,0.48,0.8,3.7,4.85)
    win(s,FS(-4.6,0.6,2.2),0.4,1.1,0.15,2.6,'door')  # porch entrance to ell
    win(s,FW(0.6,-0.6,2.2),0.5,1.1,0.15,2.6,'door')  # porch entrance to main wing
    for tt in (0.3,0.7): win(s,FW(-4.6,2.2,6.0),tt,0.9,0.9,2.5)
    for tt in (0.3,0.7): win(s,FS(-3.2,3.2,-6.8),tt,0.9,0.9,2.4)
    win(s,FE(5.0,-0.6,6.8),0.4,0.95,0.9,2.6); win(s,FE(5.0,-0.6,6.8),0.68,0.95,0.9,2.6)
def refinement(s):
    # hip-and-ridge porch filling the tee intersection, documented scale
    s.box(-5.2,0.6,-1.7,2.2,0,0.32,mat='trim')  # large open porch deck, full intersection
    s.roof_hip(-5.35,0.75,-1.85,2.35,2.95,4.05,1.85,over=0.22)  # hip-and-ridge porch roof
    s.column(-4.9,-1.4,0.32,2.95,0.19)  # single turned post, left front corner
    s.box(-5.2,-4.6,-1.7,-1.1,0.32,0.85,mat='trim')  # post pedestal
    s.box(-5.18,-4.62,-1.68,-1.12,2.5,2.95,mat='trim')  # post capital
    s.box(-5.2,0.6,-1.72,-1.42,2.62,2.98,mat='trim')  # porch beam / fascia
    s.box(-5.22,-4.92,-1.7,2.2,2.62,2.98,mat='trim')  # side beam
    s.rail(FS(-4.6,0.45,-1.55),0.42,1.1,n=10); s.rail(FW(-5.05,-1.4,2.1),0.42,1.1,n=7)
    # scalloped bargeboards up both slopes of front + ell gables, with finials
    for (u0,u1,v,he,hr) in ((0.6,5.0,6.86,3.25,5.82),(-4.6,0.6,6.06,3.05,5.02)):
        um=(u0+u1)/2
        for sgn in (-1,1):
            a=(um+sgn*(um-u0),v); b=(um,v)
            pts=[]
            for (u,vv),h in [(a,he),(b,hr),(b,hr-0.34),(a,he-0.34)]:
                x,y=T(u,vv); pts.append([x,h,-y])
            if sgn<0: pts=[pts[1],pts[0],pts[3],pts[2]]
            s.B.g.quad('trim',*pts,u=1,v=1)
            for i in range(6):  # scallop drops along the slope
                f=i/5; u=a[0]+(b[0]-a[0])*f; h=he+(hr-he)*f
                s.box(u-0.07,u+0.07,v-0.06,v+0.06,h-0.52,h-0.3,mat='trim')
        s.cyl(um,v+0.05,0.09,hr-0.55,hr+0.28,mat='trim',seg=8)  # pendant finial
    for u in (2.15,3.35):  # shed window heads + curvilinear brackets, front wing
        s.box(u-0.62,u+0.62,6.78,7.02,2.62,2.8,mat='trim')
        s.box(u-0.55,u-0.38,6.8,6.98,2.3,2.62,mat='trim')
        s.box(u+0.38,u+0.55,6.8,6.98,2.3,2.62,mat='trim')
    s.chimney(2.8,2.4,4.5,6.1,0.65,mat='wall')
    steps(s,FS(-5.2,0.6,-1.7),0.5,w=2.2,top=0.32,n=2)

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
