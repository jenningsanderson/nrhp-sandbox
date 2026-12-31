#!/usr/bin/env python3
"""Beck Barns and Automobile Storage (82000263), Center St., Paris, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF. 1880-1930 Beck group along alley west of Main, elongated N-S: north automobile-storage complex (boxy gable-front frame facing east, gabled wing south wall, both painted red; attached unpainted gable-front board-and-batten section; shiplap false front, centered double doors, two 6-light loft windows above, two 12-light north windows in corrugated-metal wall, 6/6 rear loft sash), separate 1-story gabled clapboard garage (large double doors east gable, door+window south), two Paris-type barns south connected by gabled board-and-batten walkway (north barn square-notched hewn log, shingled gable; south barn board-and-batten full-length shingles; hay loft openings, pulley+pointed hay hood south barn; ~45deg roofs), corral/loading chute east. Photos from southeast and northeast.
MATCH: Chosen top candidate score 30.2 dist 9.8m area 184.1m2 7.5x24.5m N-S strip on alley = storage+garage row; barns are west candidate 246m2, not in chosen footprint. Group modelled individually within strip, barns flagged unmodelled: one-of-several.
Anchor = footprint ring vertex-mean (-111.4019785, 42.2265310), never NRHP point (-111.40209190199994, 42.226347728000064).
Footprint problem: one-of-several. Gaps: Storage/wing/garage split along strip from text; log/board barns west unmodelled.
No procedural generator; hand-sculpted explicit dimensions below. Clean final
script: no arguments, no stage parameter; rounds/stage-1..3.gltf are the
massing / openings / refinement saves of this same build."""
REF="82000263"; NAME='Beck Barns and Automobile Storage'; GERS="e4399f3d-321f-45fc-b974-392d4c4a4f6d"
ANG=0; EAVE=4.2; TOTAL=7.0; CX=0.000; CY=0.000  # bbox centre rel. ring-mean anchor
WALL=[0.52, 0.22, 0.16, 1]; ROOF=[0.4, 0.37, 0.34, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="clapboard"  # red paint / shingle grey
TRIM=[0.58, 0.5, 0.42, 1]  # weathered unpainted board/log  # second documented tone
ANCHOR=(-111.4019785,42.2265310)
FOOTPRINTS=[
 {'gersId': 'e4399f3d-321f-45fc-b974-392d4c4a4f6d', 'version': 1, 'outline': [[-111.401933, 42.22642], [-111.401933, 42.226642], [-111.402024, 42.226642], [-111.402024, 42.22642], [-111.401933, 42.22642]]},
]
WKB="01030000000100000005000000b98b3045b9d95bc085949f54fb1c4540b98b3045b9d95bc034f3e49a021d4540410ddfc2bad95bc034f3e49a021d4540410ddfc2bad95bc085949f54fb1c4540b98b3045b9d95bc085949f54fb1c4540"
HEIGHT_NOTE="Eave 4.2m/total 7.0m from nomination stories/dimensions and photo proportion; footprint 7.5x24.5m."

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
    pwalls(s,-3.6,3.6,6.4,12.2,0,4.2)  # automobile storage, gable-front east
    s.roof_gable(-3.6,3.6,6.4,12.2,4.2,6.9,axis='u',over=0.35)
    pwalls(s,-3.6,2.6,3.7,6.4,0,3.4,mat='trim')  # unpainted board-and-batten section
    s.roof_gable(-3.6,2.6,3.7,6.4,3.4,5.4,axis='u',over=0.3,gable='trim')
    pwalls(s,-3.15,3.15,0.35,3.45,0,3.2,mat='trim')  # separate garage, inset = gap
    s.roof_gable(-3.15,3.15,0.35,3.45,3.2,5.6,axis='u',over=0.3)
    pwalls(s,-3.7,3.3,-5.3,-0.1,0,3.1,mat='trim')  # north barn, hewn log (unpainted)
    s.roof_gable(-3.7,3.3,-5.3,-0.1,3.1,6.3,axis='u',over=0.35,gable='trim')  # ~45deg roof
    pwalls(s,-3.3,3.7,-11.9,-6.3,0,3.1,mat='roof')  # south barn, full-length shingles
    s.roof_gable(-3.3,3.7,-11.9,-6.3,3.1,6.3,axis='u',over=0.35,gable='trim')
    pwalls(s,-1.8,1.8,-6.3,-5.3,0,2.6,mat='trim')  # narrow gabled walkway
    s.roof_gable(-1.8,1.8,-6.3,-5.3,2.6,3.9,axis='u',over=0.2,gable='trim')
def openings(s):
    E=FE(3.72,6.4,12.2); win(s,E,0.5,2.6,0.1,3.1,'door')  # centered double doors
    for tt in (0.32,0.68): win(s,E,tt,0.85,4.7,5.75)  # loft windows in false front
    for tt in (0.3,0.7): win(s,FN(-3.6,3.6,12.2),tt,1.3,1.1,2.7,'shop')
    win(s,FW(-3.6,6.4,12.2),0.5,0.9,4.5,5.7)
    win(s,FE(3.15,0.35,3.45),0.5,2.8,0.1,2.9,'door')  # garage double doors east
    win(s,FS(-3.15,3.15,0.35),0.3,1.0,0.1,2.4,'door'); win(s,FS(-3.15,3.15,0.35),0.7,0.9,1.0,2.4)
    win(s,FE(2.6,3.7,6.4),0.5,1.6,0.1,2.6,'door')
    for vc,xe in ((-2.7,3.35),(-9.1,3.75)):  # barn hay openings, staggered east gables
        panel(s,FE(xe,vc-2.6,vc+2.6),0.5,1.9,3.6,5.5,'accent',0.09)
        panel(s,FE(xe,vc-2.6,vc+2.6),0.5,2.2,5.5,5.68,'trim',0.08)
        win(s,FE(xe-0.05,vc-2.6,vc+2.6),0.5,2.2,0.1,2.7,'door')
    win(s,FS(-3.3,3.7,-11.9),0.32,1.1,0.1,2.4,'door'); win(s,FS(-3.3,3.7,-11.9),0.72,0.9,1.1,2.4)
    panel(s,FN(-3.6,3.6,12.2),0.5,6.4,0.5,3.9,'roof',0.04)  # corrugated-metal north wall
def refinement(s):
    panel(s,FE(3.66,6.4,12.2),0.5,5.9,3.1,6.25,'wall',0.05)  # shiplap false front
    panel(s,FE(3.7,6.4,12.2),0.5,6.1,6.25,6.5,'trim',0.07)  # false-front cornice
    for h in (0.6,1.2,1.8,2.4): band(s,-3.7,3.3,-5.3,-0.1,h,h+0.13,'roof',0.05)  # log courses
    for h in (0.55,1.1,1.65,2.2,2.75): band(s,-3.3,3.7,-11.9,-6.3,h,h+0.09,'trim',0.04)  # shingle courses
    for i in range(13):  # board-and-batten strips, unpainted section east face
        v=3.85+i*0.2; s.box(2.6,2.68,v-0.035,v+0.035,0,3.4,mat='roof')
    s.box(3.7,4.5,-9.28,-8.92,5.75,6.0,mat='trim')  # hay pulley beam, south barn
    s.roof_gable(3.65,4.5,-10.0,-8.2,5.55,6.25,axis='u',over=0.1,gable='trim')  # pointed hay hood
    # corral fence east of the barns
    for v in (-11.6,-9.4,-7.2,-5.0,-2.8,-0.6): s.box(3.82,3.98,v-0.08,v+0.08,0,1.25,mat='trim')
    s.rail(FE(3.9,-11.6,-0.6),0.55,1.15,n=10)
    band(s,-3.6,3.6,6.4,12.2,0,0.4,'trim',0.06)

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
