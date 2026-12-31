#!/usr/bin/env python3
"""Hasbrouck Building (84001039), 362 Park Ave., Idaho Falls, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-9). 1895 lava-rock Romanesque Revival, rusticated stone NW front, random lava side walls, flat roof, semicircular legend stone, denticulated cornice, three-bay front, three large second-story segmental-arch windows tall keystones, altered storefront+canopy, rear brick addition to two stories. Photo from west.
MATCH: Point-in-footprint score90 dist0, 27.9x13.9m; IOOF candidate 23.6m is separate named building (84001090), unnamed 9.1m neighbour rejected.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 61deg, model block 27.9x13.9m; merged/addition extents inset/demoted as noted.
No procedural generator; explicit dimensions from evidence. Plain dark sash/arch openings, seated features, no X/star/diamond muntins."""
import math, sys
from pathlib import Path
REF="84001039"; NAME='Hasbrouck Building'; GERS="6763c214-e12a-4296-8b8e-569445390283"
ANG=61; EAVE=8.2; TOTAL=9.0
MU0=-14; MU1=13.9; MV0=-6.9; MV1=7.0; W=MU1-MU0; D=MV1-MV0
WALL=[0.34, 0.3, 0.26, 1]; ROOF=[0.25, 0.24, 0.22, 1]; ACCENT=[0.74, 0.68, 0.58, 1]; TEXTURE="stone"
ANCHOR=(-112.0407228,43.4923991)
FOOTPRINTS=[{'gersId': '6763c214-e12a-4296-8b8e-569445390283', 'version': 1, 'outline': [[-112.0405643, 43.4924785], [-112.0407164, 43.4925373], [-112.0408815, 43.4923186], [-112.0407289, 43.492262], [-112.0405643, 43.4924785]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000a678019b98025cc0d7bd158909bf45404b9af5189b025cc0b3c755760bbf4540bb6070cd9d025cc0331bbf4b04bf45402260634d9b025cc02288f37002bf4540a678019b98025cc0d7bd158909bf4540",-112.0407228,43.4923991)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def winS(u,w,h0,h1,kind='rect',v=None):
        v=MV0 if v is None else v; s.win(((MU0,v),(MU1,v)),(u-MU0)/W,w,h0,h1,kind,mat='roof')
    def winN(u,w,h0,h1,kind='rect',v=None):
        v=MV1 if v is None else v; s.win(((MU1,v),(MU0,v)),(MU1-u)/W,w,h0,h1,kind,mat='roof')
    def winE(v,w,h0,h1,kind='rect',u=None):
        u=MU1 if u is None else u; s.win(((u,MV0),(u,MV1)),(v-MV0)/D,w,h0,h1,kind,mat='roof')
    def winW(v,w,h0,h1,kind='rect',u=None):
        u=MU0 if u is None else u; s.win(((u,MV1),(u,MV0)),(MV1-v)/D,w,h0,h1,kind,mat='roof')
    s.walls(MU0,MU1,MV0,MV1,0,EAVE)
    s.box(MU0,MU1,MV0,MV1,EAVE,TOTAL-0.3,mat='roof')
    for v in (-4.2,0,4.2):
        winW(v,2.4,4.8,7.6,'arch'); winW(v,3.0,0.4,3.4)
    winW(0,1.8,0.2,3.2,'door')
    for u in (-8,-2,4,10):
        winS(u,1.2,4.8,7.2,'arch'); winN(u,1.2,4.8,7.2,'arch')
    s.band(MU0,MU1,MV0,MV1,7.6,8.2,mat='trim',off=0.14)
    s.band(MU0,MU1,MV0,MV1,3.6,4.0,mat='trim',off=0.08)
    s.box(MU0-1.5,MU0,MV0+0.4,MV1-0.4,3.3,3.55,mat='roof')
    s.cyl(MU0-0.1,0,1.1,8.2,9.0,mat='trim',seg=12)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.2m/total 9.0m from nomination stories/dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=3,texture_from_stage=3,wall_color_from_stage=3))
if __name__=="__main__":
    main()
