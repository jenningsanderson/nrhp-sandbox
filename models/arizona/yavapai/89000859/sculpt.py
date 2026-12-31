#!/usr/bin/env python3
"""Mayer Business Block (89000859), Oak St. and Central Ave., Mayer.
Evidence: 1902 Mayer Business Block: four adjacent 1-story Panel Brick Commercial structures (widths 27/25/28/15 ft, height 15 ft), decorative brick parapet trim with sign bands, flat built-up roofs except building two rear end-gable, recessed double entries on buildings 2-3, bent-glass window, segmental-arch side/rear openings. Photo p.1 viewed: white-painted brick parapet storefronts.
MATCH: nearest 21.3, 18.7m, 265m2 (19.8x13.5m); narrower than full 95ft block, so partial/merged footprint; four storefront divisions modelled on its modelled front wall, assumptive. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 70deg from east; openings placed on modelled sub-block walls, never bbox.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="89000859"; NAME='Mayer Business Block'; GERS="188fba88-7e67-4ba9-bdc7-57acd321e5f2"
ANG=70; EAVE=4.6; TOTAL=5.4
WALL=[0.88, 0.8, 0.68, 1]; ROOF=[0.3, 0.28, 0.26, 1]; ACCENT=[0.22, 0.18, 0.15, 1]; TEXTURE="brick"
ANCHOR=(-112.233459575,34.3983236)
FOOTPRINTS=[{'gersId': '188fba88-7e67-4ba9-bdc7-57acd321e5f2', 'version': 2, 'outline': [[-112.2334271, 34.3982193], [-112.2333542, 34.3983871], [-112.233492, 34.3984279], [-112.233565, 34.3982601], [-112.2334271, 34.3982193]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000002203878f00e5cc069119bd9f832414097587446ef0e5cc0fbd23659fe3241402bf86d88f10e5cc0302878afff324140601f9dbaf20e5cc09e66dc2ffa32414002203878f00e5cc069119bd9f8324140",-112.233459575,34.3983236)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage-5 fix: footprint stays 19.8m (documented block 95ft/29m, too-small
    # footprint, not overshot) but four storefronts now use documented width
    # proportions 27/25/28/15ft -> boundaries below, each legible separately.
    B=[-9.9,-4.27,0.94,6.78,9.9]
    s.walls(-9.9,9.9,-6.7,6.7,0,EAVE); s.box(-9.9,9.9,-6.7,6.7,EAVE,EAVE+0.16,mat='roof')
    s.walls(-9.9,9.9,-6.7,6.7,EAVE,TOTAL,mat='wall')
    F=((-9.9,-6.7),(9.9,-6.7)); Bk=((9.9,6.7),(-9.9,6.7)); L=((-9.9,6.7),(-9.9,-6.7)); R=((9.9,-6.7),(9.9,6.7))
    def seg(u0,u1): return ((u0,-6.7),(u1,-6.7))
    def shopwin(u0,u1,t,w=1.7):
        s.win(seg(u0,u1),t,w,0.75,3.05)                       # fixed sidelight/storefront glass
        c=u0+(u1-u0)*t; s.box(c-w/2,c+w/2,-6.92,-6.62,0.12,0.72,mat='trim')  # wood kickplate
    def recessed(u0,u1):
        c=(u0+u1)/2
        s.box(c-1.05,c+1.05,-7.02,-6.6,0.05,3.25,mat='accent')   # recess shadow-box
        s.win(seg(u0,u1),0.5,1.55,0.12,2.95,'door')              # recessed double doors
        for du in (-1.05,1.05): s.box(c+du-0.09,c+du+0.09,-7.05,-6.6,0,3.3,mat='trim')  # cheeks
        s.box(c-1.15,c+1.15,-7.05,-6.6,3.25,3.45,mat='trim')
    # building 1 (27ft): door + two storefront windows
    s.win(seg(B[0],B[1]),0.5,1.35,0.12,2.95,'door'); shopwin(B[0],B[1],0.18); shopwin(B[0],B[1],0.82)
    # building 2 (25ft): recessed double entry, bent-glass window, sidelight
    recessed(B[1],B[2]); shopwin(B[1],B[2],0.86,1.15)
    s.cyl(B[1]+0.95,-6.75,0.82,0.72,3.05,mat='accent',seg=14)    # bent glass, 1/4-circle
    s.box(B[1]+0.15,B[1]+1.75,-7.45,-6.6,0.12,0.7,mat='trim')    # kickplate under bent glass
    for i in range(7): s.box(B[1]+0.25+i*0.24,B[1]+0.4+i*0.24,-7.35,-6.62,3.08,3.28,mat='trim')  # denticular cornice
    # building 3 (28ft): recessed double entry + two storefront windows
    recessed(B[2],B[3]); shopwin(B[2],B[3],0.16,1.45); shopwin(B[2],B[3],0.84,1.45)
    # building 4 (15ft, narrow): single door + one window
    s.win(seg(B[3],B[4]),0.32,1.1,0.12,2.95,'door'); shopwin(B[3],B[4],0.76,1.2)
    # segmental-arch side/rear openings, paired rear casements
    for t in (0.2,0.27,0.47,0.54,0.74,0.81): s.win(Bk,t,0.72,1.1,3.0,'arch')
    s.win(L,0.5,0.95,1.1,3.0,'arch'); s.win(R,0.5,0.95,1.1,3.0,'arch')
    s.win(Bk,0.94,1.0,0.12,2.8,'arch')   # rear exit, segmental arch + transom form
    # pilasters at true building divisions; separate sign-band panel + panel-
    # brick parapet frame per building (blank bands, no invented lettering)
    for u in B: s.box(u-0.3,u+0.3,-7.02,-6.52,0,TOTAL,mat='wall')
    for i in range(4):
        u0,u1=B[i]+0.38,B[i+1]-0.38
        s.box(u0,u1,-6.95,-6.6,3.6,4.3,mat='trim')
        s.box(u0,u1,-6.9,-6.62,4.72,4.86,mat='trim'); s.box(u0,u1,-6.9,-6.62,5.14,5.28,mat='trim')
        s.box(u0,u0+0.14,-6.9,-6.62,4.72,5.28,mat='trim'); s.box(u1-0.14,u1,-6.9,-6.62,4.72,5.28,mat='trim')
    s.band(-9.9,9.9,-6.7,6.7,4.35,4.6,mat='trim',off=0.1)
    # building-two rear end-gable, aligned to its documented bay, legible
    s.roof_gable(B[1],B[2],3.1,6.7,EAVE,TOTAL+0.65,axis='v',over=0.2,gable='wall')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.6m/total 5.4m from nomination stories/dimensions + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
