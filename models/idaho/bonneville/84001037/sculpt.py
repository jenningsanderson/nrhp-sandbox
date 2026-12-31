#!/usr/bin/env python3
"""Farmers and Merchants Bank Building (84001037), 383 W. A St., Idaho Falls, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-9). 1896-97, remodelled 1911-21, two-story brick (cream to dark burnt red), concrete cap/cornice painted dark, second-story 1/1 sash row, three bays north five west, brick pilasters between window sets, street display windows, double-door entries. Photo from north (corner).
MATCH: Point-in-footprint score90 dist0; adjacent unnamed/Yummy House candidates 0.9/3.3m rejected as neighbouring storefront blocks, point lies in chosen 28.5x9.3m block. North 90ft lot matches long dimension.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 151deg, model block 28.4x9.3m; merged/addition extents inset/demoted as noted.
No procedural generator; explicit dimensions from evidence. Plain dark sash/arch openings, seated features, no X/star/diamond muntins."""
import math, sys
from pathlib import Path
REF="84001037"; NAME='Farmers and Merchants Bank Building'; GERS="3e370fd2-fc30-477c-88fc-b50905a4d142"
ANG=151; EAVE=7.8; TOTAL=8.6
MU0=-14.2; MU1=14.2; MV0=-4.6; MV1=4.7; W=MU1-MU0; D=MV1-MV0
WALL=[0.45, 0.25, 0.18, 1]; ROOF=[0.26, 0.24, 0.22, 1]; ACCENT=[0.72, 0.62, 0.5, 1]; TEXTURE="brick"
ANCHOR=(-112.0408794,43.4920568)
FOOTPRINTS=[{'gersId': '3e370fd2-fc30-477c-88fc-b50905a4d142', 'version': 2, 'outline': [[-112.0410617, 43.4920823], [-112.0407518, 43.4919592], [-112.0406979, 43.4920312], [-112.0410063, 43.4921543], [-112.0410617, 43.4920823]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000090a740c1a0025cc061b8848dfcbe4540331070ad9b025cc0b07be184f8be454004615dcb9a025cc04a4edce0fabe4540855be3d89f025cc0fb8a7fe9febe454090a740c1a0025cc061b8848dfcbe4540",-112.0408794,43.4920568)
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
    for u in (-11,-5.5,0,5.5,11):
        winS(u,2.8,0.4,3.2); winS(u,1.4,4.6,7.0); winN(u,1.4,4.6,7.0)
    for v in (-3,0,3):
        winW(v,1.8,0.4,3.2); winW(v,1.2,4.6,7.0)
    winW(0,1.8,0.2,3.0,'door')
    s.band(MU0,MU1,MV0,MV1,3.4,3.9,mat='trim',off=0.08)
    s.band(MU0,MU1,MV0,MV1,7.3,7.8,mat='trim',off=0.12)
    for u in (-8.2,-2.8,2.8,8.2):
        s.box(u-0.35,u+0.35,MV0-0.18,MV0,0,EAVE,mat='wall')
        s.box(u-0.35,u+0.35,MV1,MV1+0.18,0,EAVE,mat='wall')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.8m/total 8.6m from nomination stories/dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=3,texture_from_stage=3,wall_color_from_stage=3))
if __name__=="__main__":
    main()
