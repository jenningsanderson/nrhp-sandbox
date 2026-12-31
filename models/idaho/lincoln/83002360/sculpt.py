#!/usr/bin/env python3
"""Berriochoa, Ignacio, Farm (83002360), NW of Dietrich, Dietrich, Idaho.
Evidence read/viewed: Section 7 + house photo viewed: farm is lava-rock house approx 26x36 ft one-story hip-roofed, extended each end, approx 8 ft porch across front narrow dimension with shed roof below main eaves and stone porch walls enclosed above, full frame rear addition approx 9 ft wide making house almost 50 ft long, rubble walls sand mortar, double-hung windows with wood lintels; plus approx 30 ft square lava-rock barn with shallow gable roof and cupola (not modelled).
MATCH: Chosen GERS ac797e82-03b6-412e-9199-9ddaa449ed71 v4, score 34.3, dist 5.7 m, area 128.5 m2, Overture 2026-12-16.0. Score 34.3, dist 5.7 m; 14.5x9.3 m / 128 m2 outline converges with house incl porch/addition/extensions; second candidate 5487b02b (169 m2, dist 29.3 m) not defensible as 30 ft square barn. One-of-several: barn not modelled.
Anchor = footprint ring vertex-mean (-114.301556675, 42.91938645), never the NRHP point (-114.30169493899996, 42.919310074000066).
Footprint problem: one-of-several. Gaps: Hip roof is documented, coloured dark shingle not beige; porch enclosure plain.
No procedural generator; hand-sculpted explicit dimensions below. Clean final
script: no arguments, no stage parameter; rounds/stage-1..3.gltf are the
massing / openings / refinement saves of this same build."""
import json, math, sys
from pathlib import Path
REF="83002360"; NAME='Berriochoa, Ignacio, Farm'; GERS="ac797e82-03b6-412e-9199-9ddaa449ed71"
ANG=0; EAVE=3.4; TOTAL=5.4
WALL=[0.27, 0.23, 0.2, 1]; ROOF=[0.38, 0.34, 0.3, 1]; ACCENT=[0.10,0.14,0.18,1]; TEXTURE="stone"  # dark glazing
TRIM=[0.46,0.40,0.33,1]  # weathered dark siding, demoted porch/addition
ANCHOR=(-114.301556675, 42.91938645)
FOOTPRINTS=[
 {'gersId': 'ac797e82-03b6-412e-9199-9ddaa449ed71', 'version': 4, 'outline': [[-114.3014676, 42.9193473], [-114.3014702, 42.9194285], [-114.3016457, 42.9194256], [-114.3016432, 42.9193444], [-114.3014676, 42.9193473]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000050000006eb3c23e4b935cc03c951d2cad754540fd6daa494b935cc0534145d5af754540a81ec4294e935cc0768df1bcaf754540e4c3471f4e935cc060e1c913ad7545406eb3c23e4b935cc03c951d2cad754540",-114.301556675,42.91938645)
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



def shed_plane_u(s,u0,u1,v0,v1,h0,h1,over=0.2):
    n=max(1,int(abs(v1-v0)/1.8))
    for i in range(n):
        a=v0+(v1-v0)*i/n; b=v0+(v1-v0)*(i+1)/n
        s.B.roof_quad('roof',(s.T(u0-over,b+over),h0),(s.T(u0-over,a-over),h0),
                      (s.T(u1+over,a-over),h1),(s.T(u1+over,b+over),h1))
def massing(s):
    # length along u: porch 2.2 + main 9.8 + rear addition 2.5 = 14.5 m; width 7.9 m
    pwalls(s,-5.0,4.8,-3.95,3.95,0,EAVE)  # lava-rock main house, dominant
    s.roof_hip(-5.0,4.8,-3.95,3.95,EAVE,TOTAL,2.6,over=0.3)
    s.box(-7.2,-5.0,-3.95,3.95,0,1.0,mat='wall')  # stone porch walls, front narrow end
    pwalls(s,-7.2,-5.0,-3.95,3.95,1.0,2.7,mat='trim')  # enclosed porch above, dark weathered
    shed_plane_u(s,-7.2,-5.0,-3.95,3.95,2.68,3.22)
    pwalls(s,4.8,7.3,-3.4,3.4,0,2.6,mat='trim')  # rear frame addition, narrower/lower/darker
    shed_plane_u(s,4.8,7.3,-3.4,3.4,3.15,2.65)
def openings(s):
    F=FW(-7.2,-3.95,3.95)  # porch front: centred door, flanking enclosure windows
    win(s,F,0.5,1.1,0.2,2.6,'door')
    win(s,F,0.2,1.2,1.2,2.6); win(s,F,0.8,1.2,1.2,2.6)
    win(s,FS(-7.2,-5.0,-3.95),0.5,1.0,1.2,2.6); win(s,FN(-7.2,-5.0,3.95),0.5,1.0,1.2,2.6)
    for seg in (FS(-5.0,4.8,-3.95),FN(-5.0,4.8,3.95)):  # main-house sash, wood lintels
        for t in (0.22,0.5,0.78): win(s,seg,t,0.95,1.0,2.9)
    Bk=FE(7.3,-3.4,3.4); win(s,Bk,0.3,0.9,1.0,2.45); win(s,Bk,0.7,0.9,1.0,2.45)
    win(s,FS(4.8,7.3,-3.4),0.5,0.9,1.0,2.45); win(s,FN(4.8,7.3,3.4),0.5,0.9,1.0,2.45)
def refinement(s):
    band(s,-5.0,4.8,-3.95,3.95,3.15,3.4,'roof',0.09)  # eave band
    for seg in (FS(-5.0,4.8,-3.95),FN(-5.0,4.8,3.95)):
        for t in (0.22,0.5,0.78): panel(s,seg,t,1.25,2.92,3.08,'trim',0.14)  # wood lintels
    steps(s,FW(-7.2,-3.95,3.95),0.5,w=1.8,top=0.3,n=2)

def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.8,shed_v_step=1.8); s.B.c=tuple(T(0,0)); massing(s); openings(s); refinement(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.4 m/total 5.4 m from nomination stories/dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF / Idaho SHPO")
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
