#!/usr/bin/env python3
"""Montgomery Ward Building (84001096), 504 Shoup Ave., Idaho Falls, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-9). 1928-29 two-story steel/brick Montgomery Ward, orange/burnt-red veneer, plain metal cornice attic vents concrete surrounds, soldier/stretcher attic, concrete cornice, south eleven bays Chicago windows outset pilasters concrete capitals, brown trim, diamond transoms (plain dark, no diamond/X), flat relieving arches oversized keystones, storefront canopy/tile. Photo from west.
MATCH: Point-in-footprint score90, 36.6x15.1m rectangle; Designed Life neighbour 13.2m rejected.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 151deg, model block 36.6x15.0m; merged/addition extents inset/demoted as noted.
No procedural generator; explicit dimensions from evidence. Plain dark sash/arch openings, seated features, no X/star/diamond muntins."""
import math, sys
from pathlib import Path
REF="84001096"; NAME='Montgomery Ward Building'; GERS="bec41d8a-e0c6-4f3f-b8ea-419272ed3965"
ANG=151; EAVE=9.2; TOTAL=10.0
MU0=-18.3; MU1=18.3; MV0=-7.5; MV1=7.5; W=MU1-MU0; D=MV1-MV0
WALL=[0.58, 0.32, 0.2, 1]; ROOF=[0.28, 0.26, 0.24, 1]; ACCENT=[0.8, 0.72, 0.58, 1]; TEXTURE="brick"
ANCHOR=(-112.0385783,43.4930723)
FOOTPRINTS=[{'gersId': 'bec41d8a-e0c6-4f3f-b8ea-419272ed3965', 'version': 2, 'outline': [[-112.0383371, 43.4930492], [-112.0387313, 43.4932122], [-112.0388212, 43.4930929], [-112.0384234, 43.492935], [-112.0383371, 43.4930492]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000004eae731d74025cc0d4a8763c1cbf454038b5d8927a025cc07e7ece9321bf45400e19ea0b7c025cc0e5b10bab1dbf4540ac996b8775025cc0e2067c7e18bf45404eae731d74025cc0d4a8763c1cbf4540",-112.0385783,43.4930723)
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
    for u in range(-16,17,3):
        winS(u,2.2,4.8,7.6); winS(u,2.4,0.4,3.4)
    for u in range(-15,16,5): winN(u,1.8,4.8,7.6)
    for v in (-4,0,4): winW(v,2.0,4.8,7.6); winW(v,2.2,0.4,3.4)
    s.band(MU0,MU1,MV0,MV1,8.0,8.5,mat='trim',off=0.1)
    s.band(MU0,MU1,MV0,MV1,3.6,4.1,mat='trim',off=0.09)
    for u in range(-17,18,3): s.box(u-0.3,u+0.3,MV0-0.18,MV0,4.1,8.0,mat='wall')
    s.box(MU0+1,MU1-1,MV0-1.4,MV0,3.3,3.55,mat='roof')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 9.2m/total 10.0m from nomination stories/dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=3,texture_from_stage=3,wall_color_from_stage=3))
if __name__=="__main__":
    main()
