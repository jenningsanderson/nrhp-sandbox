#!/usr/bin/env python3
"""Burgdorf (72000441), About 15 mi. W of Warrens, Warrens, Idaho.
Evidence read/viewed: Section 7 + Photos viewed: Burgdorf hot-springs resort, log buildings from 1851, main two-story lodge 20+ rooms with large fireplace, bath house, two log-enclosed pools, separate log resort cabins scattered around site. Photo 1 looking NE shows two-story log lodge with gable roof and front porch; photo 2 cabins/pool buildings.
MATCH: Chosen GERS a6679bf2-0a43-40fd-8045-2c4e4066f1ee v2, score 39.6, dist 30.4 m, area 148.5 m2, Overture 2026-12-16.0. REJECTED top candidate 42659273 (48 m2, 5.8x8.9 m cabin, score 54.2) and f49bd6b0 (51 m2 cabin) as wrong-building for the main lodge; chose a6679bf2 score 39.6 (>=34), 148 m2, polygon-overlap 1.00, size converging with 20-room two-story lodge. Complex is one-of-several: cabins, bath house and pools not modelled.
Anchor = footprint ring vertex-mean (-115.9133829, 45.27693233333333), never the NRHP point (-115.91291040711378, 45.27711561690642).
Footprint problem: one-of-several. Gaps: Which surviving footprint is the lodge is inferred by size only; lodge window count from photo proportion, plain sash; Mapillary not used.
No procedural generator; hand-sculpted explicit dimensions below. Clean final
script: no arguments, no stage parameter; rounds/stage-1..3.gltf are the
massing / openings / refinement saves of this same build."""
import json, math, sys
from pathlib import Path
REF="72000441"; NAME='Burgdorf'; GERS="a6679bf2-0a43-40fd-8045-2c4e4066f1ee"
ANG=15; EAVE=5.4; TOTAL=8.0
WALL=[0.37, 0.27, 0.18, 1]; ROOF=[0.29, 0.25, 0.21, 1]; ACCENT=[0.10,0.14,0.18,1]; TEXTURE="clapboard"  # dark glazing
TRIM=[0.78,0.70,0.58,1]  # muted log-building trim
ANCHOR=(-115.9133829, 45.27693233333333)
FOOTPRINTS=[
 {'gersId': 'a6679bf2-0a43-40fd-8045-2c4e4066f1ee', 'version': 2, 'outline': [[-115.9132639, 45.2770004], [-115.9134141, 45.2769589], [-115.9133932, 45.2769373], [-115.913516, 45.2768985], [-115.9134919, 45.2768551], [-115.9132183, 45.2769438], [-115.9132639, 45.2770004]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000700000084c76dea72fa5cc04d7dc5bf74a3464023cd696075fa5cc006eba46373a34640e298c00875fa5cc0724573ae72a34640db17d00b77fa5cc0dee7f86871a346404ceabaa676fa5cc08b1de8fc6fa34640f5262b2b72fa5cc03ceaf9e472a3464084c76dea72fa5cc04d7dc5bf74a34640",-115.9133829,45.27693233333333)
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



def massing(s):
    pwalls(s,-7,9,-4.5,4.5,0,EAVE)  # two-story log lodge
    s.roof_gable(-7,9,-4.5,4.5,EAVE,TOTAL,axis='u',over=0.4)
    s.box(-7,9,-6.5,-4.5,0,0.35,mat='wall')  # porch deck
    s.box(-7,9,-6.5,-4.5,2.95,3.15,mat='wall')  # upper gallery deck (photo 1)
    s.roof_shed_v(-7,9,-6.5,-4.5,5.5,6.05,over=0.25)  # gallery roof below eave
def openings(s):
    F=FS(-7,9,-4.5)
    win(s,F,0.5,1.15,0.35,2.55,'door')
    for t in (0.14,0.30,0.70,0.86): win(s,F,t,0.9,1.1,2.65)
    win(s,F,0.5,1.05,3.15,5.05,'door')  # gallery door
    for t in (0.14,0.30,0.70,0.86): win(s,F,t,0.9,3.7,5.0)
    E=FE(9,-4.5,4.5)  # photo-visible gable end: 3 lower + 3 upper + peak window
    for t in (0.24,0.5,0.76): win(s,E,t,0.95,1.1,2.65); win(s,E,t,0.95,3.7,5.0)
    win(s,E,0.5,0.8,6.15,6.85,'plain')
    # rear + west gable end: not documented/photo-visible -- no invented fenestration
def refinement(s):
    for u in (-6.6,-3.6,-0.6,2.4,5.4,8.6): s.cyl(u,-6.3,0.16,0.35,5.55,mat='wall',seg=8)  # gallery posts, both levels
    s.box(-7,9,-6.42,-6.18,1.05,1.22,mat='wall'); s.box(-7,9,-6.42,-6.18,3.95,4.12,mat='wall')  # rails
    s.box(-7.15,9.15,-6.55,-6.28,5.32,5.58,mat='wall')  # continuous gallery beam
    for h in (0.55,1.15,1.75,2.35,3.55,4.15,4.75): band(s,-7,9,-4.5,4.5,h,h+0.13,'roof',0.09)  # log courses, all elevations
    for u,v in ((-7,-4.5),(9,-4.5),(9,4.5),(-7,4.5)): s.cyl(u,v,0.19,0,EAVE,mat='wall',seg=8)
    steps(s,FS(-7,9,-6.5),0.5,w=2.0,top=0.35,n=2)

def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.8,shed_v_step=1.8); s.B.c=tuple(T(0,0)); massing(s); openings(s); refinement(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.4 m/total 8.0 m from nomination stories/dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF / Idaho SHPO")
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
