#!/usr/bin/env python3
"""Hoge, Walter, House (82000274), Center and N. 1st, East, Paris, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF. Complex much-revised mansard house T-plan I-proportions: narrow end rectangular main block front left, ell equal height right, main entrance intersection through later outset porch round-arched portals long swept eave, second such porch forward right side ell, elevated concrete deck connecting, brick covered stucco, right-rear hip-roofed square-cabin section connected shed-roofed, smaller hipped 1-story left rear, bracketed/coffered Italianate bay front main block, balcony door double round-arched lights from mansard scroll millwork steep hip-and-ridge cap, gable-headed dormers ell, 2/2 sash downstairs, mansard double eaves paired curvilinear brackets. Photos 3 views.
MATCH: Point-in-footprint score 90.0 dist 0.0m area 117.7m2 11.7x10.1m; main+ell+rear sections inset inside envelope.
Anchor = footprint ring vertex-mean (-111.3984690, 42.2271705), never NRHP point (-111.39840083699994, 42.22712616100006).
Footprint problem: none. Gaps: Front north; rear cabin sections compressed inside footprint, flagged in README.
No procedural generator; hand-sculpted explicit dimensions below. Clean final
script: no arguments, no stage parameter; rounds/stage-1..3.gltf are the
massing / openings / refinement saves of this same build."""
REF="82000274"; NAME='Hoge, Walter, House'; GERS="32dc8297-f109-45a9-ae35-f595c955cf85"
ANG=0; EAVE=3.8; TOTAL=6.8; CX=0.000; CY=0.000  # bbox centre rel. ring-mean anchor
WALL=[0.8, 0.74, 0.64, 1]; ROOF=[0.32, 0.3, 0.3, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="stucco"  # dark plain sash
TRIM=[0.92, 0.88, 0.8, 1]  # second documented tone
ANCHOR=(-111.3984690,42.2271705)
FOOTPRINTS=[
 {'gersId': '32dc8297-f109-45a9-ae35-f595c955cf85', 'version': 2, 'outline': [[-111.39854, 42.227216], [-111.39854, 42.227125], [-111.398398, 42.227125], [-111.398398, 42.227216], [-111.39854, 42.227216]]},
]
WKB="010300000001000000050000007689eaad81d95bc06090f469151d45407689eaad81d95bc0508d976e121d4540ad32535a7fd95bc0508d976e121d4540ad32535a7fd95bc06090f469151d45407689eaad81d95bc06090f469151d4540"
HEIGHT_NOTE="Eave 3.8m/total 6.8m from nomination stories/dimensions and photo proportion; footprint 11.7x10.1m."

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
    pwalls(s,-5.6,-0.6,-0.8,5.0,0,EAVE); mansard(s,-5.6,-0.6,-0.8,5.0,EAVE,6.8,1.35)  # main mansard
    pwalls(s,-0.6,5.6,0.6,5.0,0,EAVE); mansard(s,-0.6,5.6,0.6,5.0,EAVE,6.8,1.3)  # ell mansard
    pwalls(s,1.2,5.4,-5.0,-0.4,0,2.9); s.roof_hip(1.2,5.4,-5.0,-0.4,2.9,5.0,1.7,over=0.35)
    pwalls(s,-5.4,-2.2,-5.0,-1.6,0,2.7,mat='trim'); s.roof_hip(-5.4,-2.2,-5.0,-1.6,2.7,4.5,1.2,over=0.3)
    pwalls(s,-2.2,1.2,-2.4,0.6,0,2.6,sides='EW'); s.roof_shed_v(-2.2,1.2,-2.4,0.6,2.45,2.95,over=0.2)
    pwalls(s,-4.7,-1.5,5.0,5.75,0.55,3.45,mat='trim')  # bracketed Italianate bay, front main
    s.roof_hip(-4.85,-1.35,4.9,5.9,3.45,4.05,0.75,over=0.14)
def openings(s):
    for du in (-1.02,0,1.02):  # bay: three documented 2/2 sash, not one sheet
        win(s,FN(-4.7,-1.5,5.75),0.5+du/3.2,0.74,1.12,2.92)
        panel(s,FN(-4.7,-1.5,5.75),0.5+du/3.2,0.8,0.62,1.02,'wall',0.06)  # coffered apron
    for du in (-1.45,-0.5,0.5,1.45):  # bay brackets under the cap
        s.box(-3.1+du-0.09,-3.1+du+0.09,5.55,5.85,3.02,3.45,mat='trim')
    win(s,FN(-0.6,5.6,5.0),0.3,1.15,0.15,2.9,'arch')  # entrance portal
    for tt in (0.62,0.88): win(s,FN(-0.6,5.6,5.0),tt,0.95,0.9,2.9)
    for seg in (FW(-5.6,-0.8,5.0),FE(5.6,0.6,5.0)):
        for tt in (0.35,0.7): win(s,seg,tt,0.95,0.9,2.9)
    for tt in (0.3,0.7):
        win(s,FS(1.2,5.4,-5.0),tt,0.9,0.9,2.4); win(s,FS(-5.4,-2.2,-5.0),tt,0.85,0.9,2.3)
def refinement(s):
    dormer(s,-3.1,4.95,'N',3.65,w=1.55,h=1.95,depth=1.35)  # balcony-door dormer, steep cap
    for u in (1.7,4.3): dormer(s,u,4.95,'N',3.65,w=1.25,h=1.6,depth=1.2)  # gable-headed ell dormers
    # two round-arched outset porches with swept eaves, elevated deck
    s.box(-1.7,5.5,5.0,6.45,0.35,0.6,mat='trim')
    for (u0,u1) in ((-1.6,1.1),(3.3,5.5)):
        s.roof_hip(u0-0.15,u1+0.15,4.95,6.6,3.3,4.15,0.85,over=0.2)
        pwalls(s,u0,u1,6.3,6.45,0.6,3.3,sides='N')
        win(s,FN(u0,u1,6.45),0.5,1.45,0.7,3.15,'arch')  # round-arched portal
        s.column(u0+0.18,6.3,0.6,3.3,0.14); s.column(u1-0.18,6.3,0.6,3.3,0.14)
    band(s,-5.6,5.6,-0.8,5.0,3.45,3.8,'trim',0.1)  # mansard double eave
    # stucco-over-brick articulation: string course, quoins, paired brackets
    band(s,-5.6,5.6,-0.8,5.0,0.55,0.78,'trim',0.07)  # water table
    band(s,-5.6,-0.6,-0.8,5.0,1.95,2.08,'trim',0.05)  # floor string, main
    band(s,-0.6,5.6,0.6,5.0,1.95,2.08,'trim',0.05)  # floor string, ell
    for (u,v) in ((-5.6,5.0),(-0.6,5.0),(5.6,5.0),(-5.6,-0.8),(5.6,0.6)):
        for h in (0.9,1.5,2.3,2.9):  # alternating quoin blocks
            s.box(u-0.17,u+0.17,v-0.17,v+0.17,h,h+0.34,mat='trim')
    for u in [x*0.8 for x in range(-6,7)]:  # paired curvilinear brackets, front eave
        s.box(u-0.16,u-0.05,4.92,5.14,3.08,3.45,mat='trim')
        s.box(u+0.05,u+0.16,4.92,5.14,3.08,3.45,mat='trim')
    for v in (0.2,1.4,2.6,3.8):  # bracket pairs on both end walls
        for u in (-5.68,5.68):
            s.box(u-0.11,u+0.11,v-0.2,v-0.06,3.08,3.45,mat='trim')
            s.box(u-0.11,u+0.11,v+0.06,v+0.2,3.08,3.45,mat='trim')
    for seg in (FW(-5.6,-0.8,5.0),FE(5.6,0.6,5.0)):  # end-wall sash heads/sills read
        for tt in (0.35,0.7): panel(s,seg,tt,1.25,2.92,3.08,'trim',0.09)
    s.chimney(2.6,2.6,5.6,7.1,0.68,mat='wall')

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
