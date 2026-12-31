#!/usr/bin/env python3
"""Bear Lake Market (82000262), N. Main St., Paris, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF. 1890s/1916 two-story Bear Lake Market + tall one-story north sibling under same ownership, facades aligned on Main St: smooth red-brick veneer trimmed grooved red brick (lighter smooth brick on 2-story), ruddy yellow structural brick sidewalls; 2-story section 3 bays, centered inset entrance between plate-glass display windows, stair door extreme right, ribbed/leaded mezzanine light banks above storefront, six upper sash windows, outset darker brick courses framing windows/cornice, outset brick pilasters, concrete coping; 1-story section same motifs smaller, central entry with two doors to two shops, leaded mezzanine lights. Photo from southeast.
MATCH: Point-in-footprint score 90.0 dist 0.0m but area 882.4m2 35.9x30.7m merged polygon incl. rear buildings: too-big. Both documented sections inset at documented frontage scale on east Main St frontage, demoted.
Anchor = footprint ring vertex-mean (-111.4014219, 42.2271332), never NRHP point (-111.40124879399997, 42.22716124500005).
Footprint problem: too-big. Gaps: Depth inset ~16m from east frontage; rear merged mass unmodelled; section split from photo.
No procedural generator; hand-sculpted explicit dimensions below. Clean final
script: no arguments, no stage parameter; rounds/stage-1..3.gltf are the
massing / openings / refinement saves of this same build."""
REF="82000262"; NAME='Bear Lake Market'; GERS="5cac8a04-4080-4acb-85a9-4383c0880b8f"
ANG=0; EAVE=7.6; TOTAL=8.4; CX=0.074; CY=1.747  # bbox centre rel. ring-mean anchor
WALL=[0.5, 0.24, 0.17, 1]; ROOF=[0.5, 0.46, 0.4, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="brick"  # roof/plinth ground tone
TRIM=[0.64, 0.36, 0.25, 1]  # second documented tone
ANCHOR=(-111.4014219,42.2271332)
FOOTPRINTS=[
 {'gersId': '5cac8a04-4080-4acb-85a9-4383c0880b8f', 'version': 2, 'outline': [[-111.401638, 42.227207], [-111.401639, 42.227084], [-111.401491, 42.227083], [-111.401492, 42.227011], [-111.401255, 42.22701], [-111.401254, 42.227078], [-111.401204, 42.227078], [-111.401203, 42.227287], [-111.401521, 42.227288], [-111.401522, 42.227206], [-111.401638, 42.227207]]},
]
WKB="0103000000010000000b0000002db5de6fb4d95bc00d36751e151d454015731074b4d95bc0f1b8a816111d4540daa84e07b2d95bc0213d450e111d4540c366800bb2d95bc0876a4ab20e1d4540d1967329aed95bc0b7eee6a90e1d4540e8d84125aed95bc00fd253e4101d454090c18a53add95bc00fd253e4101d4540a703594fadd95bc029e78bbd171d454010ea2285b2d95bc0fa62efc5171d4540f8a75489b2d95bc03dba1116151d45402db5de6fb4d95bc00d36751e151d4540"
HEIGHT_NOTE="Eave 7.6m/total 8.4m from nomination stories/dimensions and photo proportion; footprint 35.9x30.7m."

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
    pts=[(12.7+(u-12.7)*0.93,v*0.96) for u,v in pts]  # tightened to the block
    s.prism(pts,0,h,mat='roof',cap='roof')

def massing(s):
    plinth(s,0.12)  # merged rear outline demoted hard: low, ground tone, tight
    pwalls(s,7.6,17.8,-13.5,1.5,0,7.6)  # two-story market inset at documented depth
    s.box(7.8,17.6,-13.3,1.3,7.6,7.95,mat='roof')  # flat roof behind parapet
    pwalls(s,7.6,17.8,1.5,13.5,0,5.2)  # tall one-story north sibling, same depth
    s.box(7.8,17.6,1.7,13.3,5.2,5.5,mat='roof')
def openings(s):
    E=FE(17.8,-13.5,1.5)
    win(s,E,0.22,3.6,0.7,3.3,'shop'); win(s,E,0.72,3.6,0.7,3.3,'shop')
    win(s,E,0.47,1.5,0.1,3.1,'door'); win(s,E,0.94,1.0,0.1,2.9,'door')
    for tt in (0.18,0.38,0.58,0.78): win(s,E,tt,2.2,3.55,4.35,'shop')
    for i in range(6): win(s,E,0.10+i*0.16,1.05,5.0,6.9)
    N=FE(17.8,1.5,13.5)
    win(s,N,0.24,3.2,0.7,3.1,'shop'); win(s,N,0.76,3.2,0.7,3.1,'shop')
    win(s,N,0.44,1.1,0.1,2.9,'door'); win(s,N,0.57,1.1,0.1,2.9,'door')
    for tt in (0.25,0.5,0.75): win(s,N,tt,2.0,3.4,4.1,'shop')
    for tt in (0.25,0.55,0.85): win(s,FW(7.6,-13.5,13.5),tt,1.0,1.4,3.4)  # rear wall
    for tt in (0.3,0.6): win(s,FN(7.6,17.8,13.5),tt,1.0,1.2,3.2)
    for tt in (0.3,0.6): win(s,FS(7.6,17.8,-13.5),tt,1.0,5.0,6.9)
    for tt in (0.3,0.6): win(s,FS(7.6,17.8,-13.5),tt,1.1,0.9,3.4)  # south end lower sash
    for tt in (0.3,0.6): win(s,FN(7.6,17.8,13.5),tt,1.0,3.55,4.6)  # north end upper lights
def refinement(s):
    for v in (-13.3,-6.0,1.3,7.5,13.3): s.box(17.65,18.05,v-0.35,v+0.35,0,7.6 if v<2 else 5.2,mat='trim')
    band(s,7.6,17.8,-13.5,1.5,7.2,7.75,'trim',0.12)  # parapet + outset cornice
    band(s,7.6,17.8,1.5,13.5,4.9,5.35,'trim',0.12)
    band(s,7.6,17.8,-13.5,13.5,4.45,4.75,'trim',0.07)
    s.box(7.5,17.9,-13.6,13.6,0,0.22,mat='roof')  # quiet ground-tone base
    # ruddy side/end brickwork: coursing bands + outset end pilasters
    for h in (1.2,2.4,3.6,5.9,6.9):
        band(s,7.6,17.8,-13.5,1.5,h,h+0.1,'trim',0.05)
    for h in (1.2,2.4,3.6):
        band(s,7.6,17.8,1.5,13.5,h,h+0.1,'trim',0.05)
    for v in (-13.5,13.5):
        for u in (8.4,12.7,17.0):
            s.box(u-0.34,u+0.34,v-0.12,v+0.12,0.22,7.2 if v<0 else 4.9,mat='trim')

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
