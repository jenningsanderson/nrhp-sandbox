#!/usr/bin/env python3
"""LDS Seminary (82000279), Tabernacle Block, Paris, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF. LDS Seminary cross-planned hip-and-ridge orange-red grooved brick: lateral block plain forward surfaces either side outset gabled entry ell (corresponding rear ell) stylized sidelighted/transomed entry 4/4 sash either side, entry ell corner pilasters stylized eave returns, ends of lateral block between corner pilasters six tall 9/9 sashes separated strip pilasters on concrete bases, five such windows outset rear ell, one plain brick chimney cast cap approx. centered rear of ridge. Photo from southeast.
MATCH: Chosen score 32.4 dist 7.6m area 237.4m2 12.9x18.5m cross-plan envelope; rejected Paris Tabernacle 726m2 named candidate south.
Anchor = footprint ring vertex-mean (-111.3998360, 42.2260245), never NRHP point (-111.39966611299997, 42.22599597400006).
Footprint problem: none. Gaps: Entry east, lateral block N-S; end-window counts split per end from text.
No procedural generator; hand-sculpted explicit dimensions below. Clean final
script: no arguments, no stage parameter; rounds/stage-1..3.gltf are the
massing / openings / refinement saves of this same build."""
REF="82000279"; NAME='LDS Seminary'; GERS="8c71e628-1f76-4115-ba7b-cc0ee89166bc"
ANG=0; EAVE=4.6; TOTAL=7.6; CX=-0.000; CY=0.000  # bbox centre rel. ring-mean anchor
WALL=[0.62, 0.32, 0.22, 1]; ROOF=[0.36, 0.34, 0.32, 1]; ACCENT=[0.12, 0.16, 0.2, 1]; TEXTURE="brick"  # dark plain sash
TRIM=[0.84, 0.78, 0.68, 1]  # second documented tone
ANCHOR=(-111.3998360,42.2260245)
FOOTPRINTS=[
 {'gersId': '8c71e628-1f76-4115-ba7b-cc0ee89166bc', 'version': 1, 'outline': [[-111.399758, 42.225941], [-111.399758, 42.226108], [-111.399914, 42.226108], [-111.399914, 42.225941], [-111.399758, 42.225941]]},
]
WKB="010300000001000000050000001f1494a295d95bc0abe97aa2eb1c45401f1494a295d95bc097ae601bf11c45409acde33098d95bc097ae601bf11c45409acde33098d95bc0abe97aa2eb1c45401f1494a295d95bc0abe97aa2eb1c4540"
HEIGHT_NOTE="Eave 4.6m/total 7.6m from nomination stories/dimensions and photo proportion; footprint 12.9x18.5m."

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
    pwalls(s,-4.2,4.2,-9.2,9.2,0,EAVE)  # lateral block N-S
    s.roof_hip(-4.2,4.2,-9.2,9.2,EAVE,TOTAL,3.6,over=0.45)  # hip-and-ridge
    pwalls(s,4.2,6.45,-3.2,3.2,0,4.3)  # outset gabled entry ell east
    s.roof_gable(4.2,6.45,-3.2,3.2,4.3,6.1,axis='u',over=0.35)
    pwalls(s,-6.45,-4.2,-3.2,3.2,0,4.3)  # corresponding rear ell west
    s.roof_gable(-6.45,-4.2,-3.2,3.2,4.3,6.1,axis='u',over=0.35,gable='trim')
def openings(s):
    E=FE(6.45,-3.2,3.2); win(s,E,0.5,1.5,0.15,3.2,'door')  # sidelighted/transomed entry approx.
    win(s,E,0.18,1.0,1.1,3.1); win(s,E,0.82,1.0,1.1,3.1)  # 4/4 sash either side
    for v in (-7.6,-5.4,5.4,7.6):
        win(s,FE(4.2,-9.2,9.2),(v+9.2)/18.4,1.05,1.0,3.9)  # tall 9/9 east forward surfaces
        win(s,FW(-4.2,-9.2,9.2),(9.2-v)/18.4,1.05,1.0,3.9)
    for seg in (FN(-4.2,4.2,9.2),FS(-4.2,4.2,-9.2)):
        for t in (0.2,0.5,0.8): win(s,seg,t,1.05,1.0,3.9)  # six tall sashes across both ends
    W=FW(-6.45,-3.2,3.2)
    for t in (0.14,0.32,0.5,0.68,0.86): win(s,W,t,0.85,1.0,3.7)  # five rear-ell windows
def refinement(s):
    for v in (-9.0,-6.5,-4.0,4.0,6.5,9.0):
        s.box(4.1,4.38,v-0.28,v+0.28,0.35,4.6,mat='trim')  # strip pilasters east
        s.box(-4.38,-4.1,v-0.28,v+0.28,0.35,4.6,mat='trim')
    for u,v in ((6.3,-3.05),(6.3,3.05),(-6.3,-3.05),(-6.3,3.05)):
        s.box(u-0.28,u+0.28,v-0.28,v+0.28,0,4.3,mat='trim')  # corner pilasters
    band(s,-4.2,4.2,-9.2,9.2,0,0.4,'trim',0.07)  # concrete pilaster bases/foundation
    band(s,-4.2,4.2,-9.2,9.2,4.25,4.6,'trim',0.08)  # eave course
    s.chimney(-1.2,0,6.2,8.1,0.85,mat='wall')  # plain brick chimney rear of ridge
    steps(s,FE(6.45,-3.2,3.2),0.5,w=2.2,top=0.4,n=2)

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
