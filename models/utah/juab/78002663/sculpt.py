#!/usr/bin/env python3
"""Whitmore, George Carter, Mansion (106 S. Main, Nephi).
Evidence: Eastlake/Queen Anne mansion, 3 stories incl basement+full attic, tan brick, red sandstone foundation/window surrounds, asymmetrical, domed turret with tin finial, tin finials on gable + side porch, rounded side porch with round posts/bracketed cornice, front porch with rounded posts/projecting carved pediment, north side porch, spindle baluster balcony over front porch, leaded/curved glass. Photos pp.1-4 viewed: steep cross-gable/hip roof, corner turret dome, wrap porches. Front faces west (Main St).
MATCH: Top candidate point-in score 90, 295.8 m2 26.1x11.4 m. Confident.
Frame u at 0 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Unseen elevations follow documented bay rhythm."""
import math, sys
from pathlib import Path
REF="78002663"; NAME='Whitmore, George Carter, Mansion'; GERS="9a33b069-cb20-42e2-b461-eafbea613721"
ANG=0; EAVE=7.2; TOTAL=11.4
WALL=[0.78, 0.6, 0.42, 1]; ROOF=[0.42, 0.3, 0.25, 1]; ACCENT=[0.14, 0.18, 0.22, 1]; TEXTURE="brick"
ANCHOR=(-111.83655675, 39.708153575)
FOOTPRINTS=[
 {'gersId': '9a33b069-cb20-42e2-b461-eafbea613721', 'version': 1, 'outline': [[-111.8364044, 39.7081025], [-111.8364047, 39.7082052], [-111.8367091, 39.7082046], [-111.8367088, 39.708102], [-111.8364044, 39.7081025]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000c10e52a687f55bc0a1db4b1aa3da4340202e94a787f55bc0b76dce77a6da4340ff3053a48cf55bc03af0c572a6da4340a01111a38cf55bc0b81d1a16a3da4340c10e52a687f55bc0a1db4b1aa3da4340",-111.83655675,39.708153575)
T,_th=uv_transform(ANG)
# footprint bbox in local frame (metres, anchor origin)
_loc=[(x*math.cos(math.radians(ANG))+y*math.sin(math.radians(ANG)),-x*math.sin(math.radians(ANG))+y*math.cos(math.radians(ANG))) for x,y in PTS]
U0=min(p[0] for p in _loc); U1=max(p[0] for p in _loc); V0=min(p[1] for p in _loc); V1=max(p[1] for p in _loc)
CU=(U0+U1)/2; CV=(V0+V1)/2; Wd=U1-U0; Dp=V1-V0
def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)
    s.box(U0,U1,V0,V1,0,0.9,mat='roof')  # red sandstone foundation
    s.walls(U0+2,U1,V0,V1,0.9,7.2)
    s.roof_hip(U0+2,U1,V0,V1,7.2,10.2,5.0,over=0.55)
    s.roof_gable(U0+2,U0+10,V0,V1,7.2,10.0,axis='v',over=0.45)  # front cross gable
    s.cyl(U0+2.6,V1-1.6,2.2,0.9,7.6,seg=10)  # domed turret NW
    s.cone(U0+2.6,V1-1.6,2.55,7.6,10.6,seg=10)
    s.roof_hip(U0,U0+3.2,V0,V0+6,3.6,4.5,1.1,over=0.35)  # front porch
    s.roof_hip(U0+6,U0+13,V1,V1+2.0,3.6,4.5,1.6,over=0.35)  # north rounded side porch (rect approx)
    W((U0+2,V0),(U0+2,V1),[0.3],1.25,1.0,3.4,'door'); W((U0+2,V0),(U0+2,V1),[0.68],1.05,1.4,3.4)
    W((U0+2,V0),(U0+2,V1),[0.3,0.68],1.05,4.3,6.6)
    W((U0+0.6,V1-3.4),(U0+0.6,V1+0.2),[0.5],1.0,1.5,3.5); W((U0+0.6,V1-3.4),(U0+0.6,V1+0.2),[0.5],1.0,4.4,6.7)
    for t in (0.18,0.42,0.66,0.88):
     W((U0+2,V0),(U1,V0),[t],1.0,1.4,3.4); W((U0+2,V0),(U1,V0),[t],1.0,4.3,6.6)
     W((U0+2,V1),(U1,V1),[t],1.0,1.4,3.4); W((U0+2,V1),(U1,V1),[t],1.0,4.3,6.6)
    W((U1,V0),(U1,V1),[0.3,0.7],1.0,1.4,3.4); W((U1,V0),(U1,V1),[0.3,0.7],1.0,4.3,6.6)
    for u,v in ((U0+0.5,V0+0.5),(U0+0.5,V0+3),(U0+0.5,V0+5.5),(U0+7,V1+1.7),(U0+10,V1+1.9),(U0+12.5,V1+1.7)):
     s.column(u,v,0.9,3.6,0.14)
    s.rail(((U0+0.5,V0+0.5),(U0+0.5,V0+5.5)),0.9,1.85,n=10)
    s.rail(((U0+0.4,V0+0.4),(U0+0.4,V0+5.6)),3.6,4.5,n=10)  # balcony balusters over porch
    s.band(U0+2,U1,V0,V1,6.85,7.2,mat='trim',off=0.1)
    s.band(U0+2,U1,V0,V1,3.9,4.2,mat='trim',off=0.07)
    s.chimney(CU+4,CV,8.8,10.8,0.85,mat='wall')
    s.box(U0+2.5,U0+2.7,V1-1.7,V1-1.5,10.6,11.5,mat='accent')  # turret tin finial
    s.pyramid(U0+0.8,V0+3,1.5,1.8,4.5,5.6)  # front porch pediment
    s.brackets(((U0,V0),(U0,V0+6)),3.55,n=8)
    # stage-5 fix: steep cross-gables, turret dome/finial, porches, windows
    s.roof_gable(U0+2,U1,V0,V1,7.2,11.2,axis='u',over=0.5)
    s.roof_gable(U0+2,U0+11,V0-0.3,V1+0.3,7.2,10.9,axis='v',over=0.45)
    s.roof_gable(U1-7,U1,V0,V1,7.2,10.4,axis='v',over=0.45)
    s.cyl(U0+2.6,V1-1.6,2.35,0.9,8.0,seg=12)
    s.cone(U0+2.6,V1-1.6,2.7,8.0,11.0,seg=12)
    s.box(U0+2.5,U0+2.7,V1-1.7,V1-1.5,11.0,11.95,mat='roof')
    for hh in (1.4,4.3):
     W((U0+0.35,V1-3.2),(U0+0.35,V1+0.1),[0.5],1.2,hh,hh+2.2)
    W((U0+2,V0-0.05),(U0+2,V1),[0.3],1.45,0.95,3.55,'door')
    W((U0+2,V0),(U0+11,V0),[0.5],1.0,7.9,9.6,'arch')
    s.cyl(U0+9.5,V1+0.9,2.6,0.9,3.6,seg=10)
    s.cone(U0+9.5,V1+0.9,2.95,3.6,4.7,seg=10)
    for u,v in ((U0+0.4,V0+0.4),(U0+0.4,V0+3),(U0+0.4,V0+5.6),(U0+7.2,V1+2.2),(U0+9.5,V1+3.2),(U0+11.8,V1+2.2)):
     s.column(u,v,0.9,3.6,0.17)
    s.rail(((U0+0.4,V0+0.4),(U0+0.4,V0+5.6)),3.6,4.55,n=12)
    s.pyramid(U0+0.7,V0+3,1.7,2.1,4.5,5.85)
    for t in (0.14,0.34,0.54,0.74,0.92):
     W((U0+2,V0-0.05),(U1,V0-0.05),[t],1.1,1.3,3.5); W((U0+2,V0-0.05),(U1,V0-0.05),[t],1.1,4.2,6.7)
     W((U0+2,V1+0.05),(U1,V1+0.05),[t],1.1,4.2,6.7)
    s.band(U0,U1,V0,V1,0.85,1.15,mat='roof',off=0.08)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.2/ridge 10.2, turret finial 11.4 m from photos; no Overture height.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
