#!/usr/bin/env python3
"""Underwood Hotel (84001102), 343-349 W. C Street, Idaho Falls, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-9). 1918 two-story light-dark burnt-red brick Underwood/Ross Hotel, stepped attic concrete cap, legend 19 Ward 18 (not modelled) metal scrolls, denticulated metal cornice egg/dart, second story four bays sash pairs/threes, vertical brick band, altered storefront, brick columns pressed-iron capitals shields. Photo from north, narrow front.
MATCH: Point-in-footprint score90 but 1520m2 42.6x35.9m footprint merged with Rogers block; historic four-bay front block inset at north face by NRHP point, merged extents demoted not modelled overscaled. Rejected Rogers/Hotel Rogers neighbours.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 151deg, model block 18.0x19.9m; merged/addition extents inset/demoted as noted.
No procedural generator; explicit dimensions from evidence. Plain dark sash/arch openings, seated features, no X/star/diamond muntins."""
import math, sys
from pathlib import Path
REF="84001102"; NAME='Underwood Hotel'; GERS="d1558540-6d12-408a-834f-34e836ae792b"
ANG=151; EAVE=8.4; TOTAL=9.5
MU0=-20; MU1=-2; MV0=-2; MV1=17.9; W=MU1-MU0; D=MV1-MV0
WALL=[0.46,0.24,0.18,1]; ROOF=[0.27, 0.25, 0.23, 1]; ACCENT=[0.10,0.14,0.18,1]; TEXTURE="brick"
ANCHOR=(-112.0390024,43.4938565)
FOOTPRINTS=[{'gersId': 'd1558540-6d12-408a-834f-34e836ae792b', 'version': 2, 'outline': [[-112.038664, 43.493905], [-112.0391246, 43.4940906], [-112.039341, 43.493808], [-112.03888, 43.4936225], [-112.038664, 43.493905]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000015e2917879025cc05a2a6f4738bf4540055e770481025cc069215c5c3ebf454015191d9084025cc06840bd1935bf4540fc1d8a027d025cc0ee08a7052fbf454015e2917879025cc05a2a6f4738bf4540",-112.0390024,43.4938565)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def winS(u,w,h0,h1,kind='rect',v=None):
        v=MV0 if v is None else v; s.win(((MU0,v),(MU1,v)),(u-MU0)/W,w,h0,h1,kind,mat='accent')
    def winN(u,w,h0,h1,kind='rect',v=None):
        v=MV1 if v is None else v; s.win(((MU1,v),(MU0,v)),(MU1-u)/W,w,h0,h1,kind,mat='accent')
    def winE(v,w,h0,h1,kind='rect',u=None):
        u=MU1 if u is None else u; s.win(((u,MV0),(u,MV1)),(v-MV0)/D,w,h0,h1,kind,mat='accent')
    def winW(v,w,h0,h1,kind='rect',u=None):
        u=MU0 if u is None else u; s.win(((u,MV1),(u,MV0)),(MV1-v)/D,w,h0,h1,kind,mat='accent')
    s.walls(MU0,MU1,MV0,MV1,0,EAVE)
    s.box(MU0+0.35,MU1-0.35,MV0+0.35,MV1-0.35,EAVE,8.85,mat='roof')
    # four front bays, paired plain sash, brick outline + dropped sill pieces
    for u in (-17.5,-13.5,-9.5,-5.5):
        winN(u-0.62,0.95,4.8,7.4); winN(u+0.62,0.95,4.8,7.4)
        winN(u,2.9,0.45,3.35)
        for du in (-1.25,1.25):
            s.box(u+du-0.16,u+du+0.16,MV1,MV1+0.2,4.35,4.8,mat='trim')
    winN(-11,1.8,0.2,3.2,'door')
    for v in (2,7,12): winW(v,1.3,4.8,7.4); winE(v,1.3,4.8,7.4)
    s.seg((MU0,MV1),(MU1,MV1),7.4,7.85,mat='wall',off=0.1)
    s.band(MU0,MU1,MV0,MV1,7.85,8.4,mat='trim',off=0.16)
    s.brackets(((MU0,MV1+0.18),(MU1,MV1+0.18)),7.85,n=11)
    # stepped attic cap with concrete coping, legend panel, metal scrolls (plain stepped)
    s.box(-16.5,-5.5,MV1-0.25,MV1+0.28,8.4,8.95,mat='wall')
    s.box(-14.5,-7.5,MV1-0.25,MV1+0.32,8.95,TOTAL,mat='wall')
    s.box(-14.7,-7.3,MV1-0.3,MV1+0.38,TOTAL-0.14,TOTAL,mat='trim')
    s.box(-13.2,-8.8,MV1+0.28,MV1+0.42,8.62,9.22,mat='trim')
    for cu in (-17.6,-4.4):
        s.box(cu-0.14,cu+0.14,MV1+0.1,MV1+0.3,8.4,9.15,mat='trim')
        s.box(cu-0.5,cu+0.5,MV1+0.1,MV1+0.3,8.95,9.2,mat='trim')
        s.box(cu-0.34,cu+0.34,MV1+0.1,MV1+0.3,8.55,8.8,mat='trim')
    # storefront brick columns with pressed-iron capitals + shields (plain trim)
    for u in (MU0+0.6,MU1-0.6):
        s.box(u-0.48,u+0.48,MV1-0.2,MV1+0.28,0,3.8,mat='wall')
        s.box(u-0.62,u+0.62,MV1-0.24,MV1+0.38,3.35,3.85,mat='trim')
        s.box(u-0.3,u+0.3,MV1+0.28,MV1+0.44,2.55,3.2,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.4m/total 9.5m from nomination stories/dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
