#!/usr/bin/env python3
"""Booth, Oscar M., House (395 E. 100 South, Nephi).
Evidence: 1893 Queen Anne 1.5-story side-hall house, octagonal stair tower SW corner with conical roof+metal cap, three gables projecting from central hipped roof with ornate fascias/bracketed returns/shingled siding/paired windows, rusticated stone sills/lintels, wrap porch beneath tower (posts removed, modelled restored), masonry walls. Photos pp.1-4 viewed (south + SE elevations, tower dome).
MATCH: Top candidate score 39.0, 1.0 m, 180.3 m2 21x9 m incl porch; margin over next. Confident.
Frame u at 0 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Unseen elevations follow documented bay rhythm."""
import math, sys
from pathlib import Path
REF="83004399"; NAME='Booth, Oscar M., House'; GERS="9a24bba6-ad84-4f54-bc72-62253a933869"
ANG=0; EAVE=5.4; TOTAL=8.8
WALL=[0.68, 0.5, 0.38, 1]; ROOF=[0.36, 0.3, 0.26, 1]; ACCENT=[0.14, 0.18, 0.22, 1]; TEXTURE="brick"
ANCHOR=(-111.83961715, 39.708800499999995)
FOOTPRINTS=[
 {'gersId': '9a24bba6-ad84-4f54-bc72-62253a933869', 'version': 2, 'outline': [[-111.8394948, 39.708763], [-111.8394966, 39.7088414], [-111.8397395, 39.708838], [-111.8397377, 39.7087596], [-111.8394948, 39.708763]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000005fca6548baf55bc0b3cef8beb8da43409b86f24fbaf55bc08286a350bbda4340336abe4abef55bc0be141e34bbda4340f8ad3143bef55bc0ef5c73a2b8da43405fca6548baf55bc0b3cef8beb8da4340",-111.83961715,39.708800499999995)
T,_th=uv_transform(ANG)
# footprint bbox in local frame (metres, anchor origin)
_loc=[(x*math.cos(math.radians(ANG))+y*math.sin(math.radians(ANG)),-x*math.sin(math.radians(ANG))+y*math.cos(math.radians(ANG))) for x,y in PTS]
U0=min(p[0] for p in _loc); U1=max(p[0] for p in _loc); V0=min(p[1] for p in _loc); V1=max(p[1] for p in _loc)
CU=(U0+U1)/2; CV=(V0+V1)/2; Wd=U1-U0; Dp=V1-V0
def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)
    s.box(U0,U1,V0,V1,0,0.6,mat='trim')
    s.walls(U0+2.5,U1,V0+1.8,V1,0.6,5.4)
    s.roof_hip(U0+2.5,U1,V0+1.8,V1,5.4,8.2,4.2,over=0.55)  # central hip
    s.roof_gable(CU-3,CU+3,V0+1.2,V1,5.4,7.9,axis='v',over=0.45)  # south projecting gable
    s.roof_gable(U1-6,U1,V0+1.8,V1,5.4,7.7,axis='u',over=0.45)  # east gable
    s.cyl(U0+2.8,V0+2.4,2.0,0.6,6.6,seg=8)  # SW octagonal stair tower
    s.cone(U0+2.8,V0+2.4,2.35,6.6,8.8,seg=8)  # conical tower roof
    s.roof_hip(U0,U1-4,V0,V0+2.2,3.3,4.2,2.2,over=0.35)  # wrap porch south
    W((U0+2.5,V0+1.8),(U1,V0+1.8),[0.32],1.2,0.7,3.2,'door')
    W((U0+2.5,V0+1.8),(U1,V0+1.8),[0.55,0.8],1.05,1.2,3.3); W((U0+2.5,V0+1.8),(U1,V0+1.8),[0.45,0.62],0.85,4.0,5.2)
    W((U0+1.0,V0+0.8),(U0+4.6,V0+0.8),[0.5],1.0,1.3,3.4); W((U0+1.0,V0+0.8),(U0+4.6,V0+0.8),[0.5],0.9,4.2,5.9)
    for t in (0.25,0.55,0.85):
     W((U0+2.5,V1),(U1,V1),[t],1.0,1.2,3.3); W((U0+2.5,V1),(U1,V1),[t],0.9,4.0,5.2)
    W((U1,V0+1.8),(U1,V1),[0.35,0.7],1.0,1.2,3.3); W((U1,V0+1.8),(U1,V1),[0.5],0.9,4.0,5.2)
    for u in (U0+0.6,U0+4.5,CU,U1-5): s.column(u,V0+0.5,0.6,3.3,0.12)
    s.rail(((U0+0.6,V0+0.5),(U1-5,V0+0.5)),0.6,1.55,n=14)
    s.steps(((U0,V0),(U1-4,V0)),0.35,w=1.7,top=0.6,n=3)
    s.band(U0+2.5,U1,V0+1.8,V1,5.05,5.4,mat='trim',off=0.1)
    s.cyl(U0+2.8,V0+2.4,2.08,6.35,6.65,mat='trim',seg=8)
    s.box(U0+2.7,U0+2.9,V0+2.3,V0+2.5,8.8,9.35,mat='accent')  # metal cap finial
    s.chimney(CU+4,CV+1,7.2,8.9,0.75,mat='wall')
    # stage-5 fix: tower, gables, wrap porch, paired windows
    s.cyl(U0+2.8,V0+2.4,2.25,0.6,6.9,seg=8)
    s.cone(U0+2.8,V0+2.4,2.65,6.9,9.3,seg=8)
    s.box(U0+2.68,U0+2.92,V0+2.28,V0+2.52,9.3,9.9,mat='roof')
    for hh in (1.25,4.1):
     W((U0+0.75,V0+0.55),(U0+4.85,V0+0.55),[0.5],1.2,hh,hh+2.2)
    s.roof_gable(CU-3.2,CU+3.2,V0+1.0,V1,5.4,8.15,axis='v',over=0.45)
    s.roof_gable(U1-6.2,U1,V0+1.8,V1,5.4,7.95,axis='u',over=0.45)
    s.roof_gable(U0+2.5,U0+8.5,V0+1.8,V1,5.4,7.8,axis='u',over=0.45)
    for h in (5.7,6.3,6.9): s.band(CU-3,CU+3,V0+1.2,V1,h,h+0.1,mat='roof',off=0.05)
    s.brackets(((CU-3,V0+1.2),(CU+3,V0+1.2)),5.35,n=10)
    for u in (U0+0.5,U0+4.5,CU-1,CU+1.5,U1-5):
     s.column(u,V0+0.45,0.6,3.3,0.15)
    s.rail(((U0+0.5,V0+0.45),(U1-5,V0+0.45)),0.6,1.6,n=16)
    for t in (0.42,0.52,0.68,0.78,0.9):
     W((U0+2.5,V0+1.75),(U1,V0+1.75),[t],0.95,1.15,3.4)
     W((U0+2.5,V0+1.75),(U1,V0+1.75),[t],0.85,3.95,5.3)
    for t in (0.2,0.45,0.7,0.9):
     W((U0+2.5,V1+0.05),(U1,V1+0.05),[t],1.05,1.15,3.4); W((U0+2.5,V1+0.05),(U1,V1+0.05),[t],0.95,3.95,5.3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 5.4/hip top 8.2, tower cone 8.8 m from photos; Overture height 3.78 m ML low.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
