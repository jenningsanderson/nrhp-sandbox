#!/usr/bin/env python3
"""Davis, E. F., House (82000271), 10 W. 2nd, North, Paris, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF. One-story shiplap frame house NW corner W 2nd North/Main, built in increments: rectangular core gable-end facing street, gabled ells both sides (west deeper main entrance, east shallower secondary door), third ancillary section left rear, hip-roofed porches front intersections either side central section, rear ell screened porch tertiary door, three corbelled brick chimneys (main center, west ell outside wall, rear ell west wall), slender Tuscan porch columns, molded heads, corner framing, bed molding, metal gable knobs, large rectangular window centered main facade over covered panels, other 2/2 sash. Photo from south.
MATCH: Chosen score 36.7 dist 3.3m area 173.9m2 L-shaped 15.5x15.7m envelope = core+ells+rear section.
Anchor = footprint ring vertex-mean (-111.4016005, 42.2315207), never NRHP point (-111.40145818899998, 42.23152852000004).
Footprint problem: none. Gaps: Front south to street; ell split inside envelope from text/photo.
No procedural generator; hand-sculpted explicit dimensions below. Clean final
script: no arguments, no stage parameter; rounds/stage-1..3.gltf are the
massing / openings / refinement saves of this same build."""
REF="82000271"; NAME='Davis, E. F., House'; GERS="f7c40a91-1119-4f98-8f8e-7af6e3f8b408"
ANG=0; EAVE=3.4; TOTAL=6.1; CX=0.865; CY=-0.737  # bbox centre rel. ring-mean anchor
WALL=[0.84, 0.8, 0.72, 1]; ROOF=[0.4, 0.36, 0.32, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="clapboard"  # dark plain sash
TRIM=[0.94, 0.91, 0.85, 1]  # second documented tone
ANCHOR=(-111.4016005,42.2315207)
FOOTPRINTS=[
 {'gersId': 'f7c40a91-1119-4f98-8f8e-7af6e3f8b408', 'version': 2, 'outline': [[-111.401678, 42.231443], [-111.401496, 42.231447], [-111.401499, 42.231534], [-111.401622, 42.231531], [-111.401624, 42.231585], [-111.401684, 42.231584], [-111.401678, 42.231443]]},
]
WKB="010300000001000000070000007461a417b5d95bc0aef199ec9f1d4540635e471cb2d95bc0f0e0270ea01d45401c98dc28b2d95bc0bff4f6e7a21d4540aad6c22cb4d95bc04d81cccea21d45407a522635b4d95bc0419fc893a41d4540e5d4ce30b5d95bc07023658ba41d45407461a417b5d95bc0aef199ec9f1d4540"
HEIGHT_NOTE="Eave 3.4m/total 6.1m from nomination stories/dimensions and photo proportion; footprint 15.5x15.7m."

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
    pwalls(s,-2.2,2.2,-7.6,3.4,0,EAVE)  # core, gable-end south
    s.roof_gable(-2.2,2.2,-7.6,3.4,EAVE,6.1,axis='v',over=0.4)
    pwalls(s,-7.4,-2.2,-5.6,2.6,0,3.05)  # deeper west ell
    s.roof_gable(-7.4,-2.2,-5.6,2.6,3.05,4.78,axis='u',over=0.24)  # west ell, stepped down
    pwalls(s,2.2,7.2,-4.6,2.2,0,2.95)  # shallower east ell, lower ridge
    s.roof_gable(2.2,7.2,-4.6,2.2,2.95,4.42,axis='u',over=0.24)  # east ell, stepped down
    pwalls(s,-6.6,-1.8,2.6,7.4,0,2.85)  # ancillary rear section
    s.roof_gable(-6.6,-1.8,2.6,7.4,2.85,4.32,axis='v',over=0.24)  # rear section, lowest
def openings(s):
    win(s,FS(-2.2,2.2,-7.6),0.5,1.7,1.15,3.0)  # large central facade window
    for du in (-0.5,0.5):  # covered panels seated flush, framed (no float)
        panel(s,FS(-2.2,2.2,-7.6),0.5+du/4.4,0.86,0.38,1.02,'trim',0.035)
        panel(s,FS(-2.2,2.2,-7.6),0.5+du/4.4,0.68,0.5,0.9,'wall',0.05)
    win(s,FS(-2.2,2.2,-7.6),0.5,0.85,3.95,5.1)
    win(s,FS(-7.4,-2.2,-5.6),0.55,1.1,0.15,2.6,'door')
    win(s,FS(2.2,7.2,-4.6),0.45,1.05,0.15,2.6,'door')
    for seg in (FW(-7.4,-5.6,2.6),FE(7.2,-4.6,2.2)):
        for tt in (0.35,0.7): win(s,seg,tt,0.9,0.9,2.5)
    for tt in (0.3,0.7): win(s,FN(-6.6,-1.8,7.4),tt,0.9,0.9,2.4)  # rear wall only (was floating)
def refinement(s):
    s.box(-7.3,-2.3,-7.6,-5.45,0,0.3,mat='trim')  # west porch deck seats rails/columns
    s.box(2.3,7.1,-6.6,-4.45,0,0.3,mat='trim')  # east porch deck
    s.roof_hip(-7.25,-2.35,-7.55,-5.5,2.8,3.6,1.45,over=0.22)  # west hip porch
    s.roof_hip(2.35,7.05,-6.55,-4.5,2.8,3.6,1.45,over=0.22)  # east hip porch
    # valley flashing + eave fascias so core/ell junctions read as built joints
    for u in (-2.28,2.28): s.box(u-0.09,u+0.09,-5.6,2.6,3.02,3.22,mat='roof')
    band(s,-7.4,-2.2,-5.6,2.6,2.82,3.05,'trim',0.06)
    band(s,2.2,7.2,-4.6,2.2,2.72,2.95,'trim',0.06)
    band(s,-2.2,2.2,-7.6,3.4,3.16,3.4,'trim',0.06)  # core bed molding
    for (u,v) in ((-2.2,-7.6),(2.2,-7.6),(-7.4,-5.6),(7.2,-4.6)):  # corner framing
        s.box(u-0.11,u+0.11,v-0.11,v+0.11,0,3.05,mat='trim')
    for u,v in ((-6.95,-7.25),(-2.65,-7.25),(2.65,-6.25),(6.75,-6.25)):
        s.column(u,v,0,2.8,0.11)  # slender Tuscan columns
    s.rail(FS(-6.95,-2.65,-7.3),0.25,0.9,n=9); s.rail(FS(2.65,6.75,-6.3),0.25,0.9,n=9)
    for (u,v,h0,h1) in ((0,-1.5,5.2,6.45),(-7.15,-1.5,3.4,5.5),(-6.35,5.0,3.2,5.1)):
        s.chimney(u,v,h0,h1,0.55,mat='wall')  # three corbelled chimneys, slim
    s.box(-0.08,0.08,-7.78,-7.58,6.0,6.4,mat='trim')  # metal gable knob
    steps(s,FS(-7.4,-2.2,-7.6),0.55,w=1.7,top=0.3,n=2)
    steps(s,FS(2.2,7.2,-6.6),0.45,w=1.7,top=0.3,n=2)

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
