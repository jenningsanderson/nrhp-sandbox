#!/usr/bin/env python3
"""American Legion Hall (83002355), 107 W. A St., Shoshone, Idaho.
Evidence read/viewed: Section 7 + photo from north viewed: tall one-story lava-rock American Legion Hall approx 44x36 ft, basement, gable roof wide exposed eaves, dark green diamond shingles, decorative gable shingles, gabled overdoor over centered porch entrance with small round symbol (plain disc, no star), approx 8 ft inset porch wrapping right corner as outset porch across two-thirds of right wall, battered stone porch columns/piers with tapered square wood columns, sandstone quoins/coping, front door with sidelights, window left of door with sandstone lintel/sill.
MATCH: Chosen GERS 787dcafd-b2c2-411c-af57-02b2687700e0 v2, score 90.0, dist 0.0 m, area 479.2 m2, Overture 2026-12-16.0. Point-in-footprint score 90 but 479 m2 merged outline is too-big vs documented 147 m2 hall; hall modelled at documented size in north portion of outline.
Anchor = footprint ring vertex-mean (-114.407921125, 42.9344095), never the NRHP point (-114.40789871199996, 42.93437232500003).
Footprint problem: too-big. Gaps: Merged neighbour portion not modelled; symbol as plain disc only.
No procedural generator; hand-sculpted explicit dimensions below. Clean final
script: no arguments, no stage parameter; rounds/stage-1..3.gltf are the
massing / openings / refinement saves of this same build."""
import math, sys
from pathlib import Path
REF="83002355"; NAME='American Legion Hall'; GERS="787dcafd-b2c2-411c-af57-02b2687700e0"
ANG=0; EAVE=4.3; TOTAL=6.9
WALL=[0.25, 0.21, 0.18, 1]; ROOF=[0.22, 0.3, 0.24, 1]; ACCENT=[0.08, 0.11, 0.14, 1]; TEXTURE="stone"
ANCHOR=(-114.407921125, 42.9344095)
FOOTPRINTS=[
 {'gersId': '787dcafd-b2c2-411c-af57-02b2687700e0', 'version': 2, 'outline': [[-114.407875, 42.934559], [-114.40796, 42.934398], [-114.40809, 42.934435], [-114.408124, 42.934372], [-114.407949, 42.934322], [-114.407926, 42.934366], [-114.40777, 42.934322], [-114.407675, 42.934502], [-114.407875, 42.934559]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000009000000c976be9f1a9a5cc05b971aa19f774540e08442041c9a5cc052b9895a9a774540c7f484251e9a5cc06f9eea909b7745409d2d20b41e9a5cc029266f8099774540e65b1fd61b9a5cc077f700dd977745400a4ca7751b9a5cc0463f1a4e997745408e9257e7189a5cc077f700dd977745406519e258179a5cc0f705f4c29d774540c976be9f1a9a5cc05b971aa19f774540",-114.407921125,42.9344095)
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
    _quad(s,seg,t,'trim',-w/2-0.09,w/2+0.09,h0-0.08,h1+0.08,0.055)
    _quad(s,seg,t,'accent',-w/2,w/2,h0,h1,0.075)
    if kind=='sash': _quad(s,seg,t,'trim',-w/2,w/2,(h0+h1)/2-0.04,(h0+h1)/2+0.04,0.09)
    elif kind=='shop':
        n=max(1,int(w/1.15))
        for i in range(1,n): _quad(s,seg,t,'trim',-w/2+w*i/n-0.035,-w/2+w*i/n+0.035,h0,h1,0.09)
        _quad(s,seg,t,'trim',-w/2,w/2,h1-0.55,h1-0.47,0.09)
    elif kind=='door':
        _quad(s,seg,t,'trim',-w*0.30,w*0.30,h1-0.85,h1-0.18,0.09)
        if w>1.3: _quad(s,seg,t,'trim',-0.04,0.04,h0,h1,0.095)
def panel(s,seg,t,w,h0,h1,mat='trim',off=0.05): _quad(s,seg,t,mat,-w/2,w/2,h0,h1,off)
def band(s,u0,u1,v0,v1,h0,h1,mat='trim',off=0.06):
    for seg in (((u0,v0),(u1,v0)),((u1,v1),(u0,v1)),((u1,v1),(u1,v0)),((u0,v0),(u0,v1))):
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
        s.walls(u-w/2,u+w/2,min(v,v1),max(v,v1),h_base,h_base+h,sides='EW'+face)
        s.roof_gable(u-w/2,u+w/2,min(v,v1),max(v,v1),h_base+h,h_base+h+w*0.5,axis='v',over=0.12)
        seg=((u-w/2,v),(u+w/2,v)) if face=='S' else ((u+w/2,v),(u-w/2,v))
    else:
        u1=u+depth if face=='W' else u-depth
        s.walls(min(u,u1),max(u,u1),v-w/2,v+w/2,h_base,h_base+h,sides='NS'+face)
        s.roof_gable(min(u,u1),max(u,u1),v-w/2,v+w/2,h_base+h,h_base+h+w*0.5,axis='u',over=0.12)
        seg=((u,v+w/2),(u,v-w/2)) if face=='W' else ((u,v-w/2),(u,v+w/2))
    win(s,seg,0.5,w*0.6,h_base+0.2,h_base+h-0.15)
# face segments, exterior on the right of a->b: S v=v0, N v=v1, E u=u1, W u=u0
def FS(u0,u1,v): return ((u0,v),(u1,v))
def FN(u0,u1,v): return ((u1,v),(u0,v))
def FE(u,v0,v1): return ((u,v1),(u,v0))
def FW(u,v0,v1): return ((u,v0),(u,v1))


def massing(s):
    s.walls(-6.7,6.7,-3,5.5,0,EAVE)  # documented 13.4 x 11 m hall incl porch zone
    s.roof_gable(-6.7,6.7,-3,8,EAVE,TOTAL,axis='u',over=0.45,gable='trim')  # decorative light gable shingles
    s.box(-6.7,6.7,5.5,8,0,1.05,mat='wall')  # high stone porch wall, north
    s.box(6.7,8.6,-1,8,0,1.05,mat='wall')  # wrap porch east
    s.roof_gable(5.2,8.9,-1,8,4.0,5.5,axis='v',over=0.3)  # side porch gable
def openings(s):
    F=FN(-6.7,6.7,5.5); win(s,F,0.5,1.5,0.35,3.1,'door'); win(s,F,0.20,1.1,1.3,3.3)
    for t in (0.3,0.62): win(s,FE(6.7,-3,5.5),t,1.0,1.3,3.3)
    for t in (0.3,0.62): win(s,FW(-6.7,-3,5.5),t,1.0,1.3,3.3)
    for t in (0.25,0.55,0.82): win(s,FS(-6.7,6.7,-3),t,1.0,1.3,3.3)
def refinement(s):
    for u in (-6.2,-1.7,1.7,6.2):  # pale tapered porch columns on stone piers (photo)
        s.box(u-0.46,u+0.46,7.3,8.2,0,1.4,mat='wall'); s.box(u-0.21,u+0.21,7.52,7.98,1.4,4.3,mat='trim')
        s.box(u-0.3,u+0.3,7.45,8.05,4.05,4.32,mat='trim')  # capital
    for v in (0.5,3.5,6.5):  # wraparound porch columns, east side
        s.box(8.05,8.85,v-0.42,v+0.42,0,1.35,mat='wall'); s.box(8.25,8.65,v-0.18,v+0.18,1.35,4.05,mat='trim')
    s.box(-6.7,6.7,7.72,8.02,4.18,4.45,mat='trim')  # porch beam under main eave
    s.roof_gable(-2.3,2.3,5.2,8.5,4.3,5.85,axis='v',over=0.28,gable='trim')  # pedimented gabled overdoor
    _shape(s,FN(-2.3,2.3,8.5),0.5,'accent',[(0.3*math.cos(a),5.02+0.3*math.sin(a)) for a in [i*math.pi/4 for i in range(8)]],0.10)  # plain disc, no star
    for u in [x*0.9-6.3 for x in range(15)]: s.box(u-0.07,u+0.07,7.85,8.35,4.28,4.45,mat='trim')  # exposed rafter tails
    for u,v in ((-6.7,5.5),(6.7,5.5),(-6.7,-3),(6.7,-3)): s.box(u-0.26,u+0.26,v-0.26,v+0.26,0,EAVE,mat='trim')  # sandstone quoins
    band(s,-6.7,6.7,5.5,8,1.05,1.22,'trim',0.07)
    steps(s,FN(-6.7,6.7,8),0.5,w=2.2,top=0.5,n=3)

def build():
    s=UVSculptor(PTS,T,_th); s.B.c=tuple(T(0,0)); massing(s); openings(s); refinement(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.3 m/total 6.9 m from nomination stories/dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF / Idaho SHPO")
def main():
    # stage=3 + wall_color_from_stage: wall baseColorFactor reads as the
    # documented wall colour, not the beige plain texture.
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=3,texture_from_stage=3,wall_color_from_stage=3))
if __name__=="__main__":
    main()
