#!/usr/bin/env python3
"""Shane Building (84001101), 381 N. Shoup Ave., Idaho Falls, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-9). ca.1915 two-story red/rose brick Renaissance Revival Shane Building, terra-cotta band stepped parapet pedimented east entrance section, outset pilaster columns bays two second-story windows each, 1/1 sash north/east, terra-cotta entrance entablature lion/shield (plain), denticulated cornice impressed stars (plain), terra-cotta bands/sills, remodelled storefronts. Photo from east.
MATCH: Exact-name point-in-footprint score111.9, L footprint 29x31m modelled main block + north wing following outline. Rejected bridal/First Security neighbours.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 151deg, model block 29.3x16.1m; merged/addition extents inset/demoted as noted.
No procedural generator; explicit dimensions from evidence. Plain dark sash/arch openings, seated features, no X/star/diamond muntins."""
import math, sys
from pathlib import Path
REF="84001101"; NAME='Shane Building'; GERS="cb67f903-366e-4d8d-9fcb-a16b5039c75b"
ANG=151; EAVE=8.8; TOTAL=9.8
MU0=-14.1; MU1=15.2; MV0=-18.2; MV1=-2.1; W=MU1-MU0; D=MV1-MV0
WALL=[0.56, 0.34, 0.26, 1]; ROOF=[0.28, 0.26, 0.24, 1]; ACCENT=[0.10,0.14,0.18,1]; TEXTURE="brick"
ANCHOR=(-112.0400388,43.4920844)
FOOTPRINTS=[{'gersId': 'cb67f903-366e-4d8d-9fcb-a16b5039c75b', 'version': 1, 'outline': [[-112.0401402, 43.4921489], [-112.0402196, 43.4920453], [-112.040044, 43.4919777], [-112.0400571, 43.4919592], [-112.0399735, 43.4919249], [-112.0399638, 43.491921], [-112.0398729, 43.4920399], [-112.0397779, 43.4921665], [-112.0400948, 43.4922937], [-112.0400992, 43.4922863], [-112.0401839, 43.4921653], [-112.0401402, 43.4921489]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000c000000509033a891025cc0952133bcfebe454020aa3af592025cc044d32357fbbe4540aa99b51490025cc03fee1120f9be45403f9ea74b90025cc0b07be184f8be45403acd02ed8e025cc046cb2665f7be4540878153c48e025cc0999b6f44f7be4540ca5f10478d025cc0df69d729fbbe4540a1e69ab88b025cc0e9d7d64fffbe454057afc7e990025cc06fc3de7a03bf454021263cfc90025cc06a62cb3c03bf4540d9147e5f92025cc0efdcc545ffbe4540509033a891025cc0952133bcfebe4540",-112.0400388,43.4920844)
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
    s.walls(-14.1,10.6,-2.1,12.9,0,EAVE)
    s.box(MU0+0.35,MU1-0.35,MV0+0.35,MV1-0.35,EAVE,9.25,mat='roof')
    s.box(-13.75,10.25,-1.75,12.55,EAVE,9.25,mat='roof')
    # entrance + pediment on the long street facade (v=MV0), paired windows, pilasters
    for cu in (-11,-5,3,9):
        winS(cu-1.15,1.15,4.8,7.6); winS(cu+1.15,1.15,4.8,7.6)
        winS(cu,3.4,0.45,3.35)
    winS(-2,2.1,0.2,3.6,'door')
    winS(13.2,1.4,4.8,7.6); winS(13.2,2.2,0.45,3.35)
    for u in (-14,-8,-2,6,12,14.9):
        s.box(u-0.42,u+0.42,MV0-0.3,MV0,0,EAVE,mat='wall')
        s.box(u-0.55,u+0.55,MV0-0.38,MV0,7.85,8.25,mat='trim')
    s.box(-4.6,0.6,MV0-0.42,MV0,3.65,4.25,mat='trim')
    for u in (-4.15,0.15):
        s.box(u-0.32,u+0.32,MV0-0.48,MV0-0.3,3.3,3.95,mat='trim')
    s.box(-2.45,-1.55,MV0-0.5,MV0-0.32,4.35,5.05,mat='trim')
    s.box(-5.2,1.2,MV0-0.34,MV0+0.12,EAVE,9.45,mat='wall')
    s.box(-4.2,0.2,MV0-0.4,MV0+0.12,9.45,TOTAL,mat='trim')
    # short east face: windows/storefront only, pilasters, no entrance/pediment
    for v in (-15,-11,-7,-3):
        winE(v,1.5,4.8,7.6); winE(v,2.3,0.45,3.35)
    for v in (-17.2,-13,-9,-5,-2.4):
        s.box(MU1-0.05,MU1+0.3,v-0.42,v+0.42,0,EAVE,mat='wall')
    # north wing differentiated: paired windows, pilasters, stepped parapet
    for cu in (-10,-4,2,8):
        winN(cu-1.1,1.1,4.8,7.6,v=12.9); winN(cu+1.1,1.1,4.8,7.6,v=12.9)
        winN(cu,3.2,0.45,3.35,v=12.9)
    for u in (-13.6,-7,-1,5,10.2):
        s.box(u-0.42,u+0.42,12.85,13.2,0,EAVE,mat='wall')
    s.box(-6,2,12.75,13.22,EAVE,9.45,mat='wall')
    s.band(MU0,MU1,MV0,MV1,8.2,8.8,mat='trim',off=0.14)
    s.band(-14.1,10.6,-2.1,12.9,8.2,8.8,mat='trim',off=0.14)
    s.band(MU0,MU1,MV0,MV1,3.7,4.2,mat='trim',off=0.09)
    s.band(MU0,MU1,MV0,MV1,4.55,4.8,mat='trim',off=0.08)
    s.brackets(((MU0,MV0-0.16),(MU1,MV0-0.16)),8.2,n=15)
    s.brackets(((MU1+0.16,MV0),(MU1+0.16,MV1)),8.2,n=8)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.8m/total 9.8m from nomination stories/dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
