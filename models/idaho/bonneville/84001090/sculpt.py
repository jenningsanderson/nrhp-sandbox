#!/usr/bin/env python3
"""I.O.O.F. Building (84001090), 393 N. Park Ave., Idaho Falls, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-9). ca.1909 Romanesque Revival brick painted light cream, mustard raised trim, east facade three bays over altered storefront, central paired sash under raised round arch, flanking Chicago windows, triangle pediment moldings, stepped corbel cornice, four sheet-iron capped towers, central outset bay with IOOF legend/stained panel (plain), north facade ten second-story sash. Photo from east.
MATCH: NRHP point erroneous (~42km north, no candidates); reassigned by exact-name I.O.O.F Building footprint c26d54ea 32.8x15.8m at 393 N Park Ave, appearing as candidate for neighbouring Hasbrouck. Duplicate GERS: none, not claimed by another ref. Rejected NRHP point.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 151deg, model block 32.8x15.8m; merged/addition extents inset/demoted as noted.
No procedural generator; explicit dimensions from evidence. Plain dark sash/arch openings, seated features, no X/star/diamond muntins."""
import math, sys
from pathlib import Path
REF="84001090"; NAME='I.O.O.F. Building'; GERS="c26d54ea-a819-4576-8eb9-20a6bf183836"
ANG=151; EAVE=8.4; TOTAL=10.1
MU0=-13.1; MU1=19.7; MV0=-7.9; MV1=7.9; W=MU1-MU0; D=MV1-MV0
WALL=[0.68, 0.58, 0.42, 1]; ROOF=[0.3, 0.27, 0.24, 1]; ACCENT=[0.7, 0.52, 0.2, 1]; TEXTURE="brick"
ANCHOR=(-112.0411070,43.4926157)
FOOTPRINTS=[{'gersId': 'c26d54ea-a819-4576-8eb9-20a6bf183836', 'version': 1, 'outline': [[-112.0409201, 43.4926216], [-112.0412693, 43.492761], [-112.041368, 43.4926396], [-112.0410119, 43.4924969], [-112.0409655, 43.4925593], [-112.0409201, 43.4926216]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000006000000f0cf566f9e025cc0cfa67e390ebf45400b75fd27a4025cc044dfddca12bf454076c6f7c5a5025cc0755b7dd00ebf4540cc4f60f09f025cc0d1706f230abf4540eab0c22d9f025cc09b6be22e0cbf4540f0cf566f9e025cc0cfa67e390ebf4540",-112.0411070,43.4926157)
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
    s.box(MU0,MU1,MV0,MV1,EAVE,TOTAL-1.0,mat='roof')
    winE(0,2.4,4.8,7.6,'arch')
    for v in (-5,5): winE(v,3.0,4.8,7.4); winE(v,3.4,0.4,3.4)
    winE(0,2.0,0.2,3.2,'door')
    for u in range(-11,18,3): winN(u,1.2,4.8,7.4)
    for u in range(-9,16,5): winS(u,1.2,4.8,7.4)
    s.band(MU0,MU1,MV0,MV1,7.8,8.4,mat='trim',off=0.14)
    s.band(MU0,MU1,MV0,MV1,3.6,4.0,mat='trim',off=0.08)
    for v in (-7.4,-2.6,2.6,7.4):
        s.box(MU1-0.7,MU1+0.3,v-0.6,v+0.6,8.4,9.6,mat='wall')
        s.pyramid(MU1-0.2,v,0.75,0.75,9.6,10.1,mat='roof')
    s.box(MU1,MU1+0.25,-1.4,1.4,7.9,8.4,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.4m/total 10.1m from nomination stories/dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=3,texture_from_stage=3,wall_color_from_stage=3))
if __name__=="__main__":
    main()
