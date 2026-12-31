#!/usr/bin/env python3
"""Riggins High School (100010901), 121 N. Main Street, Riggins, Idaho.
Evidence read/viewed: Idaho SHPO nomination (NPS Text/Photos not digitized, placeholder PNGs) Section 7 + photos viewed: 1940 wood-clapboard school, raised concrete basement, side-gable standing-seam metal roof, projecting enclosed entry vestibule on SE facade with double doors + 5-light transom, two 6-over-6 windows flanking entry, bands of tall 9-over-9 windows on NE (4+3) and SW (4+4) gable-end facades, louvered gable vents, one-story concrete-block rear addition c.1970 with low gable roof.
MATCH: Chosen GERS 64c0d89a-82e8-4d00-810a-b5fb27835f73 v2, score 90.0, dist 0.0 m, area 292.3 m2, Overture 2026-12-16.0. Point-in-footprint score 90; irregular 292 m2 outline includes rear addition, so plan is wrong-shape vs rectangular school; main block + vestibule + rear addition placed inside outline extents.
Anchor = footprint ring vertex-mean (-116.31489996666666, 45.42288238333333), never the NRHP point (-116.31486099999995, 45.42281600000007).
Footprint problem: wrong-shape. Gaps: SHPO PDF cached as 100010901-SHPO.pdf (history.idaho.gov); basement windows boarded, modelled plain; Mapillary not used.
No procedural generator; hand-sculpted explicit dimensions below. Clean final
script: no arguments, no stage parameter; rounds/stage-1..3.gltf are the
massing / openings / refinement saves of this same build."""
import math, sys
from pathlib import Path
REF="100010901"; NAME='Riggins High School'; GERS="64c0d89a-82e8-4d00-810a-b5fb27835f73"
ANG=45; EAVE=5.5; TOTAL=7.5  # shallow side-gable pitch per photo
WALL=[0.88, 0.86, 0.8, 1]; ROOF=[0.32, 0.34, 0.36, 1]; ACCENT=[0.08, 0.11, 0.14, 1]; TEXTURE="clapboard"
ANCHOR=(-116.31489996666666, 45.42288238333333)
FOOTPRINTS=[
 {'gersId': '64c0d89a-82e8-4d00-810a-b5fb27835f73', 'version': 2, 'outline': [[-116.3147246, 45.4229162], [-116.3149546, 45.4229919], [-116.3150096, 45.4229096], [-116.3149253, 45.4228818], [-116.3149657, 45.4228214], [-116.31482, 45.4227734], [-116.3147246, 45.4229162]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000007000000ca0fa67224145dc06cf9371e22b6464062ae563728145dc0887c3c9924b64640447b061e29145dc00c95dae621b64640b60b72bc27145dc06c89a6fd20b646402737e56528145dc04386fa021fb646401c08c90226145dc0324f53701db64640ca0fa67224145dc06cf9371e22b64640",-116.31489996666666,45.42288238333333)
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
    s.box(-6,10,-6,5,0,1.4,mat='trim')  # raised concrete basement
    s.walls(-6,10,-6,5,1.4,EAVE)
    s.roof_gable(-6,10,-6,5,EAVE,TOTAL,axis='u',over=0.35)
    s.walls(0.2,3.8,-8.2,-6,0,3.9)  # projecting entry vestibule, SE
    s.roof_gable(0.2,3.8,-8.2,-6,3.9,5.0,axis='v',over=0.25)
    s.walls(-6,2,5,10,0,3.4)  # c.1970 concrete-block rear addition
    s.roof_gable(-6,2,5,10,3.4,4.6,axis='u',over=0.25)
def openings(s):
    F=FS(-6,10,-6); win(s,F,0.16,1.0,2.2,4.6); win(s,F,0.86,1.0,2.2,4.6)
    V=FS(0.2,3.8,-8.2); win(s,V,0.5,1.7,0.15,2.9,'door'); panel(s,V,0.5,1.5,3.0,3.55,'accent',0.08)
    # Tall 9-over-9 bands, regular rhythm + plain muntin grid (no X/star):
    # NE gable end group of four + three singles; SW two groups of four.
    for seg,ts in ((FE(10,-6,5),(0.11,0.23,0.35,0.47,0.65,0.79,0.92)),
                   (FW(-6,-6,5),(0.10,0.21,0.32,0.43,0.58,0.69,0.80,0.91))):
        for t in ts:
            win(s,seg,t,1.0,1.85,5.15)
            for a in (-0.17,0.17): _quad(s,seg,t,'trim',a-0.025,a+0.025,1.85,5.15,0.095)
            for h in (2.68,4.32): _quad(s,seg,t,'trim',-0.5,0.5,h-0.025,h+0.025,0.095)
    for t in (0.15,0.35,0.65,0.85): win(s,F, t,0.9,0.45,1.25,'plain')  # boarded basement
    panel(s,FE(10,-6,5),0.5,0.8,5.85,6.55,'accent',0.08); panel(s,FW(-6,-6,5),0.5,0.8,5.85,6.55,'accent',0.08)  # louvered gable vents
    win(s,FN(-6,2,10),0.3,0.95,0.2,2.3,'door'); win(s,FW(-6,5,10),0.5,0.9,1.4,2.6)
def refinement(s):
    band(s,-6,10,-6,5,5.18,5.5,'trim',0.07)
    for u,v in ((-6,-6),(10,-6),(10,5),(-6,5)): s.box(u-0.14,u+0.14,v-0.14,v+0.14,1.4,EAVE,mat='trim')  # corner boards
    steps(s,FS(0.2,3.8,-8.2),0.5,w=2.2,top=0.3,n=2)

def build():
    s=UVSculptor(PTS,T,_th); s.B.c=tuple(T(0,0)); massing(s); openings(s); refinement(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.5 m/total 7.5 m from nomination stories/dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF / Idaho SHPO")
def main():
    # stage=3 + wall_color_from_stage: wall baseColorFactor reads as the
    # documented wall colour, not the beige plain texture.
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=3,texture_from_stage=3,wall_color_from_stage=3))
if __name__=="__main__":
    main()
