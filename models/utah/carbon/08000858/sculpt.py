#!/usr/bin/env python3
"""Bryner, Albert and Mariah, House (68 S. 100 E., Price).
Evidence: 1892 two-story Victorian Eclectic brick (painted salmon-pink) L-shaped cross-wing house, pebble-concrete foundation, cedar-shake roof, two-story octagonal bay on east elevation, segmental-arched brick window hoods, 2/2 double-hung windows, porches east and south, south elevation five bays under gable parallel to 200 South, one-story brick lean-to NW corner. Photos PDF not digitized (placeholder PNG); text-judged.
MATCH: REASSIGNED: top d2be96d3 (418.7 m2, 31.6x13.3 m plain rectangle, score 37.0) rejected as oversize/non-L-shaped for this house; chosen 9a9ce427 (220.1 m2, 8.7 m, score 31.3) irregular L/notched outline converging with cross-wing plan. Identity held pending verification.
Frame u at 0 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Unseen elevations follow documented bay rhythm."""
import math, sys
from pathlib import Path
REF="08000858"; NAME='Bryner, Albert and Mariah, House'; GERS="9a9ce427-3072-4873-a9a3-42a426ca4032"
ANG=0; EAVE=6.4; TOTAL=9.2
WALL=[0.88, 0.58, 0.48, 1]; ROOF=[0.38, 0.3, 0.24, 1]; ACCENT=[0.14, 0.18, 0.22, 1]; TEXTURE="brick"
ANCHOR=(-110.8096379875, 39.6003663625)
FOOTPRINTS=[
 {'gersId': '9a9ce427-3072-4873-a9a3-42a426ca4032', 'version': 1, 'outline': [[-110.8096093, 39.600395], [-110.8096083, 39.600411], [-110.8097064, 39.600412], [-110.8097074, 39.600359], [-110.8097373, 39.6003599], [-110.8097384, 39.600301], [-110.8094994, 39.600299], [-110.8094974, 39.600394], [-110.8096093, 39.600395]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000668286a3d0b35bc049d74cbed9cc43407dc4549fd0b35bc04f948444dacc434029d7ca3ad2b35bc01f10e84cdacc43401195fc3ed2b35bc0fc6d4f90d8cc43407c7665bcd2b35bc0382adc97d8cc43402f9402c1d2b35bc0c860c5a9d6cc43406d4892d6ceb35bc02769fe98d6cc43409ccc2ececeb35bc0795be9b5d9cc4340668286a3d0b35bc049d74cbed9cc4340",-110.8096379875,39.6003663625)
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
    s.walls(U0,U1,V0+3.5,V1,0.6,6.4)  # north cross-wing bar
    s.walls(U0+8,U1,V0,V0+4.5,0.6,6.4)  # east wing of L
    s.cyl(U1-0.4,CV-1,1.9,0.6,6.4,seg=8)  # two-story octagonal east bay
    s.roof_gable(U0,U1,V0+3.5,V1,6.4,9.2,axis='u',over=0.45)
    s.roof_gable(U0+8,U1,V0,V0+4.5,6.4,8.8,axis='v',over=0.45)
    s.cone(U1-0.4,CV-1,2.15,6.4,7.6,seg=8)
    s.walls(U0,U0+5,V0,V0+3.5,0.6,3.4)  # NW lean-to (in plan SW of notch)
    s.roof_shed_v(U0,U0+5,V0,V0+3.5,3.0,3.7)
    for t in (0.15,0.35,0.55,0.75,0.92):
     W((U0,V0+3.5),(U1,V0+3.5),[t],0.95,1.1,3.1,'arch'); W((U0,V0+3.5),(U1,V0+3.5),[t],0.95,3.9,5.9,'arch')
    W((U1,V0),(U1,V1),[0.25,0.7],0.95,1.1,3.1,'arch'); W((U1,V0),(U1,V1),[0.25,0.7],0.95,3.9,5.9,'arch')
    W((U1+1.4,CV-2.2),(U1+1.4,CV+0.2),[0.5],1.0,1.1,3.1,'arch'); W((U1+1.4,CV-2.2),(U1+1.4,CV+0.2),[0.5],1.0,3.9,5.9,'arch')
    W((U0,V1),(U1,V1),[0.25,0.55,0.85],0.95,1.1,3.1,'arch'); W((U0,V1),(U1,V1),[0.25,0.55,0.85],0.95,3.9,5.9,'arch')
    W((U0,V0+3.5),(U0,V1),[0.5],1.05,0.7,3.0,'door')
    s.roof_hip(U0+8,U1+1.6,V0-1.6,V0+2.5,3.3,4.1,1.4,over=0.3)  # south/east porch roof
    for u in (U0+9,CU+4,U1+1.2): s.column(u,V0-1.2,0.6,3.3,0.13)
    s.band(U0,U1,V0+3.5,V1,6.05,6.4,mat='trim',off=0.08)
    s.band(U0,U1,V0+3.5,V1,3.45,3.65,mat='trim',off=0.06)
    s.chimney(CU,CV+2.5,7.8,9.7,0.8,mat='wall'); s.chimney(U1-3,V0+2,7.2,9.2,0.8,mat='wall')
    # stage-5 fix: gable-end attic windows, bay glazing, hoods, porches
    W((U0,V0+3.5),(U0,V1),[0.5],0.85,6.9,8.3,'arch')
    W((U0+8,V0),(U1,V0),[0.5],0.85,6.9,8.1,'arch')
    for hh in (1.1,3.9):
     W((U1+1.45,CV-2.4),(U1+1.45,CV+0.4),[0.5],1.35,hh,hh+2.1,'arch')
     W((U1+0.7,CV-2.9),(U1+1.9,CV-1.7),[0.5],0.9,hh,hh+2.1,'arch')
     W((U1+0.7,CV-0.3),(U1+1.9,CV+0.9),[0.5],0.9,hh,hh+2.1,'arch')
    for t in (0.15,0.35,0.55,0.75,0.92):
     s.brackets(((U0,V0+3.5),(U1,V0+3.5)),3.25,n=10)
    s.band(U0,U1,V0+3.5,V1,3.18,3.38,mat='trim',off=0.09)
    s.band(U0,U1,V0+3.5,V1,5.98,6.18,mat='trim',off=0.09)
    for u in (U0+8.6,CU+2,U1+1.3): s.column(u,V0-1.35,0.6,3.3,0.15)
    s.rail(((U0+8.6,V0-1.35),(U1+1.3,V0-1.35)),0.6,1.55,n=12)
    s.roof_hip(U1-0.5,U1+2.0,V0+2.5,V0+6.5,3.3,4.1,1.2,over=0.3)
    for v in (V0+3.0,V0+6.0): s.column(U1+1.7,v,0.6,3.3,0.14)
    s.steps(((U0+8,V0-1.6),(U1+1.6,V0-1.6)),0.5,w=2.0,top=0.6,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.4/ridge 9.2 m from two-story cross-wing proportion in text; no Overture height; photos not digitized.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
