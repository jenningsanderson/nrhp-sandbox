#!/usr/bin/env python3
"""Goodall-Woods Law Office (80000285), NE of Bath on U.S. 302, Bath.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (see README).
1816 small 2-story brick law office/house, unusual 2-story bow projection facing west, 4 6/6 sash granite lintels fixed slat shutters in bow, 11 in rectangular portion, 6-panel north entrance semicircular fanlight, gabled main roof, bow half-domed roof crowned balustrade, cut-granite foundation, wooden rear ell ex-carriage shed. Photo: bow right with balustrade+chimney in bow, arched door, shuttered sash.
MATCH: Chosen top candidate score 35.8 dist 4.2m 97m2 16x6m rectangle (bow smoothed in outline); rejected eaca3c5e larger northern block.
Frame: u at -20deg from east; explicit dimensions in build(); no generator.
Anchor = footprint ring vertex-mean, never NRHP point."""
import math, sys
from pathlib import Path
REF="80000285"; NAME='Goodall-Woods Law Office'; GERS="bae9625e-b83c-4209-9174-e2da6854d03e"
ANG=-20; EAVE=6.0; TOTAL=9.0
WALL=[0.58, 0.3, 0.24, 1]; ROOF=[0.3, 0.29, 0.28, 1]; ACCENT=[0.15, 0.15, 0.15, 1]; TEXTURE="brick"
ANCHOR=(-71.9441446,44.1766554)
FOOTPRINTS=[
 {'gersId': 'bae9625e-b83c-4209-9174-e2da6854d03e', 'version': 1, 'outline': [[-71.9442262, 44.1767056], [-71.9442522, 44.1766547], [-71.9440629, 44.1766051], [-71.944037, 44.176656], [-71.9442262, 44.1767056]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000b041ba336efc51c09182024a9e164640448bc7a06efc51c0a497079f9c1646407c37cc866bfc51c04667f4fe9a164640b14d2a1a6bfc51c03352efa99c164640b041ba336efc51c09182024a9e164640",-71.9441446,44.1766554)
T,_th=uv_transform(ANG)
N=((-4.0,3.0),(8.0,3.0)); S=((8.0,-3.0),(-4.0,-3.0)); E=((8.0,-3.0),(8.0,3.0))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-4.5,8.0,-3.0,3.0,0.0,6.0)
    s.roof_gable(-4.5,8.0,-3.0,3.0,6.0,8.3,axis='u',over=0.35)
    s.cyl(-4.8,0.0,3.0,0.0,6.0,mat='wall',seg=16)
    s.cone(-4.8,0.0,3.25,6.0,7.35,mat='roof',seg=16)
    s.band(-4.5,8.0,-3.0,3.0,0.0,0.6,mat='accent',off=0.07)
    s.win(N,0.18,1.1,0.05,2.75,'arch')
    for t in (0.42,0.68,0.9):
        s.win(N,t,0.9,1.0,2.7); s.win(N,t,0.9,3.7,5.4)
    for t in (0.2,0.45,0.7,0.92):
        s.win(S,t,0.9,1.0,2.7); s.win(S,t,0.9,3.7,5.4)
    s.win(E,0.5,0.9,1.0,2.7); s.win(E,0.5,0.9,3.7,5.4)
    for ang in (150,180,210):
        import math as _m
        u=-4.8+3.02*_m.cos(_m.radians(ang)); v=3.02*_m.sin(_m.radians(ang))
        s.box(u-0.42,u+0.42,v-0.1,v+0.1,1.0,2.7,mat='accent')
        s.box(u-0.42,u+0.42,v-0.1,v+0.1,3.7,5.4,mat='accent')
    # Stage 5: balustrade stands on flat crown platform, posts no longer
    # float on the cone slope; top rail segments join post heads.
    import math as _m
    s.cyl(-4.8,0.0,2.55,6.95,7.12,mat='trim',seg=16)
    _pts=[]
    for i in range(13):
        a=_m.radians(90+i*15); u=-4.8+2.45*_m.cos(a); v=2.45*_m.sin(a)
        _pts.append((u,v)); s.column(u,v,7.12,7.92,0.045)
    for i in range(len(_pts)-1): s.rail((_pts[i],_pts[i+1]),7.55,7.98,n=1)
    # Stage 5: wooden rear ell / ex-carriage shed attached at east (rear) end,
    # clapboard-light walls, placement inferred (not in chosen footprint)
    s.walls(8.0,13.2,-2.6,2.6,0.0,3.4,mat='trim')
    s.roof_gable(8.0,13.2,-2.6,2.6,3.4,5.6,axis='u',over=0.3)
    s.win(((13.2,-2.6),(13.2,2.6)),0.5,2.6,0.05,2.9,'door')  # carriage doors
    for seg in (((8.0,2.6),(13.2,2.6)),((13.2,-2.6),(8.0,-2.6))):
        for tt in (0.3,0.7): s.win(seg,tt,0.85,1.1,2.7)
    s.chimney(-4.8,0.0,6.8,9.0,w=0.9,mat='wall')
    s.chimney(6.8,0.0,7.2,8.9,w=0.75,mat='wall')
    s.band(-4.5,8.0,-3.0,3.0,5.7,6.0,mat='trim',off=0.09)
    s.steps(N,0.18,w=1.5,top=0.4,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.0m/total 9.0m from nomination form, photo proportion and Overture height where present.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
