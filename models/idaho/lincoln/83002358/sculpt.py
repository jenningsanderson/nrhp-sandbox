#!/usr/bin/env python3
"""Bate, S. A., Barn and Chicken House (83002358), SE of Dietrich, Dietrich, Idaho.
Evidence read/viewed: Section 7 + barn photo viewed: property is lava-rock barn (approx 63x43 ft, high gambrel roof, shiplap gables over 8 ft stone walls, ventilators) AND chicken house (approx 28x64 ft, half-monitor shingled roof, frame clerestory front with openings for eighteen windows, ten window openings in lower front stone wall, both banks facing south, hinged door beneath each lower window, plain sliding double doors in end walls - bracing not modelled, no rear openings). Modelled building is the chicken house.
MATCH: Chosen GERS ac516975-6c58-4147-b60a-4ce0d214bd39 v4, score 36.8, dist 3.2 m, area 142.0 m2, Overture 2026-12-16.0. Score 36.8, dist 3.2 m; long narrow 22.6x6.3 m / 142 m2 outline converges with chicken house (19.5x8.5 m) not the barn; second candidate 861d4f0a (142 m2, 12x13.3 m, dist 18.6 m) rejected as too small/square for 63x43 ft barn. One-of-several: barn has no defensible footprint and is not modelled.
Anchor = footprint ring vertex-mean (-114.2547895, 42.88468425), never the NRHP point (-114.25477434499999, 42.88474185300004).
Footprint problem: one-of-several. Gaps: Chicken-house identity by long-narrow convergence; clerestory modelled as 9 plain pairs = 18 openings.
No procedural generator; hand-sculpted explicit dimensions below. Clean final
script: no arguments, no stage parameter; rounds/stage-1..3.gltf are the
massing / openings / refinement saves of this same build."""
import json, math, sys
from pathlib import Path
REF="83002358"; NAME='Bate, S. A., Barn and Chicken House'; GERS="ac516975-6c58-4147-b60a-4ce0d214bd39"
ANG=0; EAVE=3.1; TOTAL=5.2
WALL=[0.28, 0.24, 0.2, 1]; ROOF=[0.4, 0.36, 0.31, 1]; ACCENT=[0.10,0.14,0.18,1]; TEXTURE="stone"  # dark glazing
TRIM=[0.55,0.48,0.40,1]  # weathered frame clerestory / sliding doors
ANCHOR=(-114.2547895, 42.88468425)
FOOTPRINTS=[
 {'gersId': 'ac516975-6c58-4147-b60a-4ce0d214bd39', 'version': 4, 'outline': [[-114.2549269, 42.8847146], [-114.2549283, 42.8846576], [-114.2546521, 42.8846539], [-114.2546507, 42.8847109], [-114.2549269, 42.8847146]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000005000000b997eab850905cc099a5f8533e714540cbd4c9be50905cc03414d2753c714540e55652384c905cc0b263c8563c714540d31973324c905cc016f5ee343e714540b997eab850905cc099a5f8533e714540",-114.2547895,42.88468425)
T,_th=uv_transform(ANG)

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
    if kind in ('arch','gothic'):
        def out(ww,hh0,hh1):
            r=ww/2; sp=hh1-r if kind=='arch' else hh1-r*1.4
            o=[(-r,hh0),(r,hh0),(r,sp)]
            for i in range(1,8):
                ang=math.pi*i/8; o.append((r*math.cos(ang),sp+(r if kind=='arch' else r*1.4)*math.sin(ang)))
            o.append((-r,sp)); return o
        _shape(s,seg,t,'trim',out(w+0.28,h0-0.06,h1+0.14),0.055)
        _shape(s,seg,t,'accent',out(w,h0,h1),0.075)
        _quad(s,seg,t,'trim',-w/2,w/2,(h0+h1)/2-0.035,(h0+h1)/2+0.035,0.09)
        _quad(s,seg,t,'trim',-w/2-0.14,w/2+0.14,h0-0.16,h0-0.03,0.09); return
    _quad(s,seg,t,'trim',-w/2-0.13,w/2+0.13,h0-0.10,h1+0.10,0.10)
    _quad(s,seg,t,'accent',-w/2,w/2,h0,h1,0.16)
    if kind=='sash': _quad(s,seg,t,'trim',-w/2,w/2,(h0+h1)/2-0.04,(h0+h1)/2+0.04,0.20)
    elif kind=='shop':
        n=max(1,int(w/1.15))
        for i in range(1,n): _quad(s,seg,t,'trim',-w/2+w*i/n-0.035,-w/2+w*i/n+0.035,h0,h1,0.09)
        _quad(s,seg,t,'trim',-w/2,w/2,h1-0.55,h1-0.47,0.09)
    elif kind=='door':
        _quad(s,seg,t,'trim',-w*0.30,w*0.30,h1-0.85,h1-0.18,0.20)
        if w>1.3: _quad(s,seg,t,'trim',-0.04,0.04,h0,h1,0.205)
def panel(s,seg,t,w,h0,h1,mat='trim',off=0.05): _quad(s,seg,t,mat,-w/2,w/2,h0,h1,off)
def band(s,u0,u1,v0,v1,h0,h1,mat='trim',off=0.06):
    for seg in (((u0,v0),(u1,v0)),((u1,v1),(u0,v1)),((u1,v0),(u1,v1)),((u0,v1),(u0,v0))):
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
    s.box(b[0][0],b[2][0],b[0][1],b[2][1],h1-0.06,h1,mat=mat)
def dormer(s,u,v,face,h_base,w=1.1,h=1.3,depth=1.2):
    if face in 'SN':
        v1=v+depth if face=='S' else v-depth
        pwalls(s,u-w/2,u+w/2,min(v,v1),max(v,v1),h_base,h_base+h,mat='trim',sides='EW'+face)
        s.roof_gable(u-w/2,u+w/2,min(v,v1),max(v,v1),h_base+h,h_base+h+w*0.45,axis='v',over=0.14,gable='trim')
        seg=((u-w/2,v),(u+w/2,v)) if face=='S' else ((u+w/2,v),(u-w/2,v))
    else:
        u1=u+depth if face=='W' else u-depth
        s.walls(min(u,u1),max(u,u1),v-w/2,v+w/2,h_base,h_base+h,sides='NS'+face)
        s.roof_gable(min(u,u1),max(u,u1),v-w/2,v+w/2,h_base+h,h_base+h+w*0.5,axis='u',over=0.12)
        seg=((u,v+w/2),(u,v-w/2)) if face=='W' else ((u,v-w/2),(u,v+w/2))
    win(s,seg,0.5,w*0.6,h_base+0.2,h_base+h-0.15)
# face segments, exterior on the RIGHT of a->b (offset outward): S/N/E/W

def pwalls(s,u0,u1,v0,v1,h0,h1,mat='wall',sides='NESW'):
    # panelized walls (~1.6 m panels) so painter/z-buffer renders sort correctly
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



def end_profile(s,u,sgn):
    # closed half-monitor end profile (v,h), proud of end wall: no open gaps/fins
    prof=[(-4.2,3.05),(4.2,3.05),(4.2,3.42),(0.8,5.2),(-4.2,4.38)]
    seg=((u,-4.2),(u,4.2)) if sgn>0 else ((u,4.2),(u,-4.2))
    pts=[_pt(seg,0.5,v,h,0.03) for v,h in prof]
    for i in range(1,len(pts)-1): s.B.g.triangle('wall',pts[0],pts[i],pts[i+1])
def shed_plane(s,u0,u1,v0,v1,h0,h1,over=0.18):
    n=max(1,int(abs(u1-u0)/1.8))
    for i in range(n):
        a=u0+(u1-u0)*i/n; b=u0+(u1-u0)*(i+1)/n
        s.B.roof_quad('roof',(s.T(a-over,v0-over),h0),(s.T(b+over,v0-over),h0),
                      (s.T(b+over,v1+over),h1),(s.T(a-over,v1+over),h1))
def massing(s):
    pwalls(s,-9.8,9.8,-4.2,4.2,0,EAVE)  # documented 64 x 28 ft chicken house, stone
    pwalls(s,-9.8,9.8,-4.2,0.8,EAVE,4.35,mat='trim')  # frame clerestory, south half
    end_profile(s,9.8,1); end_profile(s,-9.8,-1)
    shed_plane(s,-9.8,9.8,-4.2,0.8,4.35,5.2)  # half-monitor front slope
    shed_plane(s,-9.8,9.8,0.8,4.2,5.2,3.4)  # rear slope, no end fins
def openings(s):
    F=FS(-9.8,9.8,-4.2)
    for i in range(10): win(s,F,(i+0.5)/10,1.15,1.15,3.0)  # ten lower openings, plain sash
    for i in range(9):  # eighteen clerestory openings as plain pairs
        win(s,F,(i+0.32)/9,0.72,3.45,4.25,'plain'); win(s,F,(i+0.68)/9,0.72,3.45,4.25,'plain')
    for seg in (FE(9.8,-4.2,4.2),FW(-9.8,-4.2,4.2)):  # plain sliding double doors, end walls
        win(s,seg,0.5,2.6,0.1,2.95,'plain'); panel(s,seg,0.5,0.09,0.1,2.95,'trim',0.20)  # centre stile
        panel(s,seg,0.5,3.1,3.0,3.18,'trim',0.14)  # sliding-door rail
    # rear: no openings documented -- none modelled
def refinement(s):
    band(s,-9.8,9.8,-4.2,4.2,2.95,3.18,'trim',0.09)
    for i in range(11): s.box(-9.8+i*1.96-0.09,-9.8+i*1.96+0.09,-4.34,-4.12,0,4.35,mat='wall')
    for i in range(10): panel(s,FS(-9.8,9.8,-4.2),(i+0.5)/10,0.85,0.22,1.05,'trim',0.10)  # hinged door under each window
    for h in (0.8,1.6,2.4): panel(s,FN(-9.8,9.8,4.2),0.5,19.4,h,h+0.09,'roof',0.08)  # rear stone courses

def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.8,shed_v_step=1.8); s.B.c=tuple(T(0,0)); massing(s); openings(s); refinement(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.1 m/total 5.2 m from nomination stories/dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF / Idaho SHPO")
def main():
    # stage=3 + wall_color_from_stage: wall baseColorFactor reads as the
    # documented wall colour, not the beige plain texture.
    res=write_model(SPEC,build().B.g,HERE,"candidate",stage=3,texture_from_stage=3,wall_color_from_stage=3)
    p=HERE/"candidate.gltf"; d=json.loads(p.read_text())
    for m in d["materials"]:  # two-tone split: trim carries second documented colour
        m["pbrMetallicRoughness"]["baseColorFactor"]={'wall':WALL,'roof':ROOF,'trim':TRIM,'accent':ACCENT}[m["name"]]
    p.write_text(json.dumps(d,separators=(',',':'))); print(REF,res)
if __name__=="__main__":
    main()
