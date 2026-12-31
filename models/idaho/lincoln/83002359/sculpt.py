#!/usr/bin/env python3
"""Baugh, W. H., House (83002359), E of Shoshone, Shoshone, Idaho.
Evidence read/viewed: Section 7 + photo from southeast viewed: rectangular lava-rock house, shallow shingled gable roof close eaves exposed rafters, shiplap gables above one-story stone walls, small horizontal casement high in each gable peak, two small gable dormers each roof side, centered door flanked by 1-over-1 sash on gable facade, flush boxed wooden lintels, irregularly coursed rubble with white beaded mortar, full stone rear porch enclosed with asbestos siding.
MATCH: Chosen GERS a315ecac-03a8-42ea-9588-dc7e9cfa2c42 v4, score 39.5, dist 0.5 m, area 166.3 m2, Overture 2026-12-16.0. Score 39.5, dist 0.5 m; 16.6x10.2 m rectangle, 166 m2; footprint problem none (Overture height 11.9 m rejected as bogus for 1.5-story house).
Anchor = footprint ring vertex-mean (-114.311044575, 42.96055855), never the NRHP point (-114.31098602999998, 42.96058938300007).
Footprint problem: none. Gaps: Dormer windows plain; rear enclosed porch as lower rear block.
No procedural generator; hand-sculpted explicit dimensions below. Clean final
script: no arguments, no stage parameter; rounds/stage-1..3.gltf are the
massing / openings / refinement saves of this same build."""
import json, math, sys
from pathlib import Path
REF="83002359"; NAME='Baugh, W. H., House'; GERS="a315ecac-03a8-42ea-9588-dc7e9cfa2c42"
ANG=-35; EAVE=3.3; TOTAL=6.1
WALL=[0.35, 0.30, 0.25, 1]; ROOF=[0.27, 0.24, 0.21, 1]; ACCENT=[0.10,0.14,0.18,1]; TEXTURE="stone"  # dark glazing
TRIM=[0.92,0.88,0.78,1]  # shiplap gables/dormers, asbestos porch
ANCHOR=(-114.311044575, 42.96055855)
FOOTPRINTS=[
 {'gersId': 'a315ecac-03a8-42ea-9588-dc7e9cfa2c42', 'version': 4, 'outline': [[-114.3111632, 42.9605642], [-114.3109981, 42.9604785], [-114.310926, 42.9605529], [-114.311091, 42.9606386], [-114.3111632, 42.9605642]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000005000000ffed0d19ea935cc0ad5a88c4f37a454090279364e7935cc06d01a1f5f07a4540785e2a36e6935cc0fbc9bd65f37a45401ec539eae8935cc03b23a534f67a4540ffed0d19ea935cc0ad5a88c4f37a4540",-114.311044575,42.96055855)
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
        pwalls(s,u-w/2,u+w/2,min(v,v1),max(v,v1),h_base,h_base+h,mat='trim',sides='EW'+face)  # shiplap dormer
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



def massing(s):
    pwalls(s,-8.3,8.3,-5.1,5.1,0,EAVE)  # lava-rock walls
    s.roof_gable(-8.3,8.3,-5.1,5.1,EAVE,TOTAL,axis='u',over=0.35,gable='trim')  # shiplap gables
    s.box(-10.1,-8.3,-4.0,4.0,0,1.0,mat='wall')  # stone rear-porch base
    pwalls(s,-10.1,-8.3,-4.0,4.0,1.0,2.9,mat='trim')  # asbestos-sided enclosed porch
    s.roof_shed_u(-10.1,-8.3,-4.0,4.0,2.75,3.25,over=0.18)
def openings(s):
    F=FE(8.3,-5.1,5.1)  # gable facade: centred door, flanking sash, peak casement
    win(s,F,0.5,1.1,0.15,2.7,'door')
    win(s,F,0.2,0.95,1.0,2.9); win(s,F,0.8,0.95,1.0,2.9)
    win(s,F,0.5,1.15,4.8,5.5,'plain')
    win(s,FW(-8.3,-5.1,5.1),0.5,1.15,4.8,5.5,'plain')  # rear gable-peak casement
    for seg in (FS(-8.3,8.3,-5.1),FN(-8.3,8.3,5.1)):
        for t in (0.22,0.5,0.78): win(s,seg,t,0.95,1.0,2.9)
    Bk=FW(-10.1,-4.0,4.0)  # rear porch: door + windows, not a blank slab
    win(s,Bk,0.5,1.0,0.15,2.55,'door')
    win(s,Bk,0.18,0.9,1.25,2.6); win(s,Bk,0.82,0.9,1.25,2.6)
    win(s,FS(-10.1,-8.3,-4.0),0.5,0.9,1.25,2.6); win(s,FN(-10.1,-8.3,4.0),0.5,0.9,1.25,2.6)
def dormer2(s,u,v,face):
    w,h,depth,base=1.4,1.5,1.8,3.3; sgn=1 if face=='S' else -1; v1=v+sgn*depth
    pwalls(s,u-w/2,u+w/2,min(v,v1),max(v,v1),base,base+h,mat='trim',sides='EW'+face)
    for sx in (-1,1):  # roof planes to ridge, seated into main slope
        s.B.roof_quad('roof',(s.T(u+sx*(w/2+0.14),v-sgn*0.14),base+h),(s.T(u+sx*(w/2+0.14),v1),base+h),
                      (s.T(u,v1),base+h+0.63),(s.T(u,v-sgn*0.14),base+h+0.63))
    seg=FS(u-w/2,u+w/2,v) if face=='S' else FN(u-w/2,u+w/2,v)
    pts=[_pt(seg,0.5,a,hh,0.02) for a,hh in ((-w/2,base+h),(w/2,base+h),(0,base+h+0.63))]
    s.B.g.triangle('trim',*pts)  # front shiplap gable only
    win(s,seg,0.5,0.85,base+0.25,base+h-0.15)
def refinement(s):
    for u in (-3.6,3.6):  # two gable dormers each side, fronts near eave, fully proud
        dormer2(s,u,-4.7,'S'); dormer2(s,u,4.7,'N')
    band(s,-8.3,8.3,-5.1,5.1,3.05,3.3,'trim',0.09)
    for seg in (FE(8.3,-5.1,5.1),FW(-8.3,-5.1,5.1)):  # shiplap siding lines
        for h,w in ((3.85,8.2),(4.45,6.1),(5.05,4.0),(5.6,2.0)): panel(s,seg,0.5,w,h,h+0.08,'roof',0.12)
    steps(s,FE(8.3,-5.1,5.1),0.5,w=1.8,top=0.3,n=2)

def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.8); s.B.c=tuple(T(0,0)); massing(s); openings(s); refinement(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.3 m/total 6.1 m from nomination stories/dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF / Idaho SHPO")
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
