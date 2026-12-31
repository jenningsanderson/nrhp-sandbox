#!/usr/bin/env python3
"""Browning Block (82000265), Main and Center Sts., Paris, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF. 1905/1917 two-story ell-shaped brick Browning Block, lateral block ~95ft along Main St, ell ~70ft back along Center St, older segmentally-arched north elevation absorbed, parapet built continuous, composite corner bank section most prominent, lower-parapet south section row of shopfronts + 2nd-story offices; red-brown brick Main facade, galvanized iron cornice/frieze bars-and-discs below parapet, bank windows two pairs, ten evenly spaced windows over shopfronts, square heads triple/double outset header courses, end-set brick course under window line, broad brick band over shopfronts, leaded/stained transoms at stair/barbershop, small metal marquees, inset entries canted display windows; Center St older facade: wide bay 3 segmental-arch ground windows outset contrasting heads, 5 square upper windows, belt courses, narrow west bay 2 segmental-arch upper + early-millwork storefront. Photo from northeast.
MATCH: Point-in-footprint score 90.0 dist 0.0m area 626.6m2 L-shaped 20.9x35.7m = Main lateral + Center ell (95ft/70ft converge).
Anchor = footprint ring vertex-mean (-111.4013533, 42.2266090), never NRHP point (-111.40124480799994, 42.226530824000065).
Footprint problem: none. Gaps: Bank/shopfront bay split from text/photo; lettering not modelled.
No procedural generator; hand-sculpted explicit dimensions below. Clean final
script: no arguments, no stage parameter; rounds/stage-1..3.gltf are the
massing / openings / refinement saves of this same build."""
REF="82000265"; NAME='Browning Block'; GERS="8fbf19e8-27cd-4fc2-be27-297d16e71d62"
ANG=0; EAVE=7.4; TOTAL=8.2; CX=2.129; CY=-3.040  # bbox centre rel. ring-mean anchor
WALL=[0.52, 0.3, 0.22, 1]; ROOF=[0.36, 0.34, 0.32, 1]; ACCENT=[0.12, 0.16, 0.2, 1]; TEXTURE="brick"  # dark plain sash
TRIM=[0.78, 0.7, 0.6, 1]  # second documented tone
ANCHOR=(-111.4013533,42.2266090)
FOOTPRINTS=[
 {'gersId': '8fbf19e8-27cd-4fc2-be27-297d16e71d62', 'version': 2, 'outline': [[-111.401403, 42.226664], [-111.401405, 42.226421], [-111.401204, 42.22642], [-111.401201, 42.226742], [-111.401453, 42.226743], [-111.401454, 42.226664], [-111.401403, 42.226664]]},
]
WKB="010300000001000000070000000b613596b0d95bc01c977153031d4540dbdc989eb0d95bc05610035dfb1c454090c18a53add95bc085949f54fb1c4540d787f546add95bc09850c1e1051d45406478ec67b1d95bc068cc24ea051d45404c361e6cb1d95bc01c977153031d45400b613596b0d95bc01c977153031d4540"
HEIGHT_NOTE="Eave 7.4m/total 8.2m from nomination stories/dimensions and photo proportion; footprint 20.9x35.7m."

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
        n=max(1,int(L/1.8))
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
        p=[a[k],a[(k+1)%4],b[(k+1)%4],b[k]]; hs=[h0,h0,h1,h1]; pts=[]
        for (u,v),h in zip(p,hs):
            x,y=T(u,v); pts.append([x,h,-y])
        s.B.g.quad(mat,*pts,u=3,v=2)
    s.box(b[0][0],b[2][0],b[0][1],b[2][1],h1-0.06,h1,mat=mat)
def mansard(s,u0,u1,v0,v1,h0,h1,inset=1.3):
    # true two-slope mansard: steep lower frustum + shallow hip cap
    frustum(s,u0,u1,v0,v1,h0,h1-0.9,inset,over=0.3)
    s.roof_hip(u0+inset,u1-inset,v0+inset,v1-inset,h1-0.9,h1,1.2,over=0.05)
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
        n=max(1,int(abs(b-a)/1.6+0.5)); return [(a+(b-a)*i/n,a+(b-a)*(i+1)/n) for i in range(n)]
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

def massing(s):
    pwalls(s,2.0,10.4,-17.8,17.8,0,7.4)  # Main St lateral block, front east
    s.box(2.0,10.4,-17.8,17.8,7.4,7.8,mat='roof')
    pwalls(s,-10.4,2.0,8.6,17.8,0,7.0)  # Center St ell (older building), front north
    s.box(-10.4,2.0,8.6,17.8,7.0,7.4,mat='roof')
    pwalls(s,2.0,10.4,10.5,17.8,7.4,8.2,sides='NE')  # raised bank corner parapet
def openings(s):
    E=FE(10.4,-17.8,17.8)
    for i in range(5): win(s,E,0.09+i*0.145,3.4,0.7,3.4,'shop')  # shopfront row south
    win(s,E,0.86,2.2,0.1,3.4,'door'); win(s,E,0.96,1.6,0.7,3.4,'shop')  # bank entry/display NE
    for i in range(10): win(s,E,0.06+i*0.072,1.05,4.9,6.8)  # ten windows over shopfronts
    for t in (0.84,0.90,0.96): win(s,E,t,1.05,4.9,6.9)  # bank pairs approx.
    N=FN(-10.4,10.4,17.8)
    for t in (0.18,0.34,0.50): win(s,N,t,1.25,0.9,3.3,'arch')  # older wide-bay segmental arches
    win(s,N,0.72,3.0,0.7,3.3,'shop'); win(s,N,0.93,1.8,0.1,3.3,'door')
    for i in range(5): win(s,N,0.14+i*0.11,1.05,4.7,6.6)  # five square upper, older facade
    for t in (0.72,0.84): win(s,N,t,1.1,4.7,6.7,'arch')  # narrow west bay arches (east end of ell face)
    for t in (0.25,0.55,0.85): win(s,FS(2.0,10.4,-17.8),t,1.0,1.2,3.2)
def refinement(s):
    band(s,2.0,10.4,-17.8,17.8,6.95,7.4,'trim',0.10)  # galvanized cornice/frieze
    band(s,-10.4,2.0,8.6,17.8,6.6,7.0,'trim',0.09)
    band(s,2.0,10.4,-17.8,17.8,4.45,4.75,'trim',0.07)  # end-set brick course
    band(s,-10.4,10.4,8.6,17.8,3.7,4.0,'trim',0.07)  # contrasting belt course
    s.box(10.4,11.5,12.2,16.8,3.55,3.8,mat='trim')  # bank marquee, seated on facade
    s.box(10.4,11.2,8.6,10.6,3.55,3.75,mat='trim')  # stairwell marquee

def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.8); s.B.c=tuple(T(0,0))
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
