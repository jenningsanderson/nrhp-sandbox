#!/usr/bin/env python3
"""Booth, Edwin Robert, House (94 W. 300 South, Nephi).
Evidence: Two-story brick Victorian house, decorative two-story gable-end facade (south), large octagonal first-floor bay with 3 sash windows + rusticated stone sills/lintels, balcony above bay (missing, door+sidelights to roof), tripartite attic window behind projecting round arch, imbricated/diamond shingle gable, front wooden porch, 1.5-story side section with shed dormers, cement foundation. Photos pp.1-2 viewed (south facade).
MATCH: Nearest candidate 22.4 m, score 17.6, 164.6 m2 14.3x13.1 m; next candidates farther/larger. Accept nearest <=25 m with size convergence; identity held (point offset south).
Frame u at 0 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Unseen elevations follow documented bay rhythm."""
import math, sys
from pathlib import Path
REF="79002497"; NAME='Booth, Edwin Robert, House'; GERS="cabc875a-a540-455b-bbf6-de0ed1187f56"
ANG=0; EAVE=6.4; TOTAL=9.8
WALL=[0.66, 0.44, 0.34, 1]; ROOF=[0.36, 0.3, 0.26, 1]; ACCENT=[0.14, 0.18, 0.22, 1]; TEXTURE="brick"
ANCHOR=(-111.83768615000001, 39.70386121666667)
FOOTPRINTS=[
 {'gersId': 'cabc875a-a540-455b-bbf6-de0ed1187f56', 'version': 2, 'outline': [[-111.837768, 39.7039309], [-111.8377685, 39.7038402], [-111.8376881, 39.7038399], [-111.8376882, 39.7038131], [-111.8376024, 39.7038128], [-111.8376017, 39.7039304], [-111.837768, 39.7039309]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000a968acfd9df55bc06a1261681ada43409d47c5ff9df55bc0184e886f17da4340e56f8cae9cf55bc0590f046d17da4340b0cff7ae9cf55bc0897f338c16da434045c318479bf55bc0cb40af8916da4340bc2429449bf55bc081542f641ada4340a968acfd9df55bc06a1261681ada4340",-111.83768615000001,39.70386121666667)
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
    s.walls(U0,U0+8,V0,V1,0.6,6.4)  # two-story gable-end block west
    s.roof_gable(U0,U0+8,V0,V1,6.4,9.8,axis='v',over=0.5)  # gable to south
    s.walls(U0+8,U1,V0+1,V1,0.6,4.4)  # 1.5-story side section east
    s.roof_gable(U0+8,U1,V0+1,V1,4.4,7.2,axis='u',over=0.45)
    s.cyl(U0+4,V0+0.2,2.1,0.6,3.6,seg=8)  # octagonal south bay
    s.cone(U0+4,V0+0.2,2.4,3.6,4.3,seg=8)  # bay roof / former balcony floor
    s.roof_hip(U0+8.5,U1,V0-0.6,V0+2.2,3.2,4.0,1.2,over=0.35)  # front porch east
    W((U0+2.2,V0-1.6),(U0+5.8,V0-1.6),[0.5],1.3,1.1,3.3)
    W((U0,U0+8) and (U0,V0),(U0+8,V0),[0.5],1.5,3.8,6.0)  # door+sidelights over bay
    W((U0,V0),(U0+8,V0),[0.5],1.7,6.9,8.7,'arch')  # tripartite attic window in round arch
    W((U0,V0),(U0+8,V0),[0.15,0.85],0.95,1.2,3.3); W((U0,V0),(U0+8,V0),[0.15,0.85],0.95,4.2,6.1)
    for t in (0.3,0.7):
     W((U0,V0),(U0,V1),[t],0.95,1.2,3.3); W((U0,V0),(U0,V1),[t],0.95,4.2,6.1)
     W((U0+8,V1),(U1,V1),[t],0.95,1.2,3.3); W((U1,V0+1),(U1,V1),[t],0.95,1.2,3.3)
    W((U0,V1),(U1,V1),[0.25,0.6,0.88],0.95,1.2,3.3); W((U0,V1),(U0+8,V1),[0.4],0.95,4.2,6.1)
    W((U0+8,V0+1),(U1,V0+1),[0.35],1.15,0.7,3.1,'door')
    for u in (U0+9,CU+3,U1-0.5): s.column(u,V0-0.2,0.6,3.2,0.12)
    s.dormer(CU+3,V0+1.6,'S',4.6,w=1.5,h=1.4,depth=1.6)
    s.band(U0,U0+8,V0,V1,6.05,6.4,mat='trim',off=0.1)
    s.chimney(U0+9,CV+2,6.2,8.4,0.8,mat='wall')
    s.brackets(((U0,V0),(U0+8,V0)),6.35,n=9)  # scroll-saw cornice trim level
    # stage-5 fix: attic tripartite, shingle gable, bay, balcony, dormers
    W((U0,V0-0.06),(U0+8,V0-0.06),[0.5],2.1,6.8,8.9,'arch')
    for t in (0.38,0.5,0.62): W((U0,V0-0.1),(U0+8,V0-0.1),[t],0.62,7.0,8.55)
    for h in (6.55,7.15,7.75,8.35): s.band(U0,U0+8,V0,V1,h,h+0.11,mat='roof',off=0.05)
    s.cyl(U0+4,V0+0.1,2.3,0.6,3.65,seg=8)
    s.cone(U0+4,V0+0.1,2.6,3.65,4.35,seg=8)
    W((U0+2.1,V0-1.95),(U0+5.9,V0-1.95),[0.5],1.6,1.05,3.4)
    W((U0+1.9,V0-1.5),(U0+3.2,V0-0.4),[0.5],0.95,1.05,3.4)
    W((U0+6.1,V0-1.5),(U0+4.8,V0-0.4),[0.5],0.95,1.05,3.4)
    s.band(U0+1.8,U0+6.2,V0-2.1,V0+0.6,3.45,3.7,mat='trim',off=0.08)
    s.band(U0+1.8,U0+6.2,V0-2.1,V0+0.6,0.95,1.15,mat='trim',off=0.08)
    W((U0,V0-0.06),(U0+8,V0-0.06),[0.5],1.7,3.75,6.15,'door')
    s.rail(((U0+2.2,V0-1.9),(U0+5.8,V0-1.9)),3.7,4.6,n=10)
    s.dormer(CU+2.5,V0+1.7,'S',4.55,w=1.7,h=1.5,depth=1.7)
    s.dormer(U1-1.8,V0+1.7,'S',4.55,w=1.5,h=1.4,depth=1.6)
    for t in (0.14,0.86):
     W((U0,V0-0.06),(U0+8,V0-0.06),[t],1.05,1.1,3.4); W((U0,V0-0.06),(U0+8,V0-0.06),[t],1.05,4.1,6.2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.4/gable ridge 9.8 m from photo; Overture height 4.91 m ML low.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
