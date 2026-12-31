#!/usr/bin/env python3
"""Bonneville County Courthouse (79000781), Capital Ave. and C St., Idaho Falls, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-9). Two-story reinforced-concrete courthouse, Denver turkey-brick veneer second story, stuccoed ground story, outset central entry bay, Corinthian pilasters/entablature, round arch over doors, five bays wide/deep, triple double-hung sash per bay, shield plaques at corners/center, denticulated cornice+parapet, shallow dome-like central skylight. Photo front from southeast.
MATCH: Exact-name point-in-footprint 3959c54f score115, but 3867m2 footprint is merged courthouse complex (89x77m); historic 5x5-bay block inset/demoted inside it around NRHP point, annex extents not modelled overscaled. Rejected county annex/elections/treasurer name-similar blocks.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 151deg, model block 30.0x28.0m; merged/addition extents inset/demoted as noted.
No procedural generator; explicit dimensions from evidence. Plain dark sash/arch openings, seated features, no X/star/diamond muntins."""
import math, sys
from pathlib import Path
REF="79000781"; NAME='Bonneville County Courthouse'; GERS="3959c54f-bb6d-4b2c-bef3-20243abc6251"
ANG=151; EAVE=9.2; TOTAL=10.0
MU0=-20; MU1=10; MV0=-36; MV1=-8; W=MU1-MU0; D=MV1-MV0
WALL=[0.48, 0.3, 0.22, 1]; ROOF=[0.25, 0.23, 0.22, 1]; ACCENT=[0.10,0.14,0.18,1]; TEXTURE="brick"
ANCHOR=(-112.0413957,43.4948890)
FOOTPRINTS=[{'gersId': '3959c54f-bb6d-4b2c-bef3-20243abc6251', 'version': 2, 'outline': [[-112.0418359, 43.495028], [-112.0418643, 43.4950382], [-112.0419051, 43.4949897], [-112.041877, 43.4949758], [-112.0419576, 43.4948705], [-112.0417005, 43.4947695], [-112.0417121, 43.4947541], [-112.0417421, 43.494721], [-112.0416336, 43.4946789], [-112.0416083, 43.4947104], [-112.0415986, 43.494725], [-112.0413988, 43.494648], [-112.041401, 43.4946387], [-112.0410852, 43.4945081], [-112.0410203, 43.4945925], [-112.0409614, 43.4945729], [-112.0409062, 43.4946497], [-112.0409516, 43.4946711], [-112.0409286, 43.4947092], [-112.0410827, 43.4947676], [-112.0410568, 43.4948046], [-112.0411239, 43.4948332], [-112.0411465, 43.4948046], [-112.0414196, 43.4949058], [-112.0414029, 43.4949223], [-112.0412636, 43.4948632], [-112.0411962, 43.4949619], [-112.041122, 43.4949272], [-112.040991, 43.4950869], [-112.0410677, 43.4951177], [-112.0410001, 43.4952101], [-112.0413529, 43.4953507], [-112.0414247, 43.4952584], [-112.0414997, 43.4952872], [-112.0416176, 43.4951332], [-112.0415353, 43.4951077], [-112.0416195, 43.4950092], [-112.0414974, 43.4949576], [-112.0415106, 43.4949426], [-112.041808, 43.4950575], [-112.0418359, 43.495028]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000290000001e937b70ad025cc0594dd7135dbf4540add799e7ad025cc0a7a267695dbf45404782ba92ae025cc0adad8ed25bbf4540185dde1cae025cc0dda7f45d5bbf454065f4ed6eaf025cc0a9a0a2ea57bf454085ee9238ab025cc075c7629b54bf45403d563a69ab025cc0ed87331a54bf454072970ee7ab025cc07cd2890453bf45408b9af91faa025cc0b8c260a351bf45407fefdbb5a9025cc0dc7e9eab52bf4540cda32c8da9025cc0bec1172653bf4540fe052747a6025cc012842ba050bf454063416150a6025cc001eb275250bf45406096d123a1025cc0b58d9a0a4cbf454037be9b13a0025cc0672c9ace4ebf45407f59901c9f025cc0737e2f2a4ebf454008cd09359e025cc0f43c6eae50bf454002ae75f39e025cc05f63f26151bf4540269efd929e025cc0e2838da152bf45409c3b5519a1025cc06a8f728b54bf4540d251b3aca0025cc08774d3c155bf4540606523c6a1025cc0ce7cbdb156bf454012f6ed24a2025cc08774d3c155bf454075da649ea6025cc0e4ccc01259bf4540695d5958a6025cc0d2472a9d59bf4540f9201510a4025cc038ff65ad57bf45400cee62f5a2025cc00da25ae95abf45405a492bbea1025cc04ff344c659bf45408b1bb7989f025cc0c916ee015fbf4540011b6bdaa0025cc0db954c0460bf45407f28e2be9f025cc00f13680b63bf45401146a286a5025cc07e46d8a667bf4540c8efc8b3a6025cc0de8893a064bf4540ce925beea7025cc04f102b9265bf454008bcdddca9025cc0f894528660bf45404bc8ac83a8025cc0b7bf69b05fbf45400ed8d5e4a9025cc00c9c22765cbf45409ef7b5e4a7025cc00d7448c55abf4540fd5b131ca8025cc0d83274475abf4540842d76fbac025cc0dc114e0b5ebf45401e937b70ad025cc0594dd7135dbf4540",-112.0413957,43.4948890)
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
    s.box(MU0+0.35,MU1-0.35,MV0+0.35,MV1-0.35,EAVE,TOTAL-0.35,mat='roof')
    # stuccoed ground story differentiated from turkey-brick upper story
    s.band(MU0,MU1,MV0,MV1,0,3.8,mat='trim',off=0.03)
    # outset entry centred in the 30 m block (centre u=-5), 5x5 bay rhythm
    s.walls(-8.2,-1.8,MV0-1.6,MV0,0,7.6)
    s.band(-8.2,-1.8,MV0-1.6,MV0,0,3.8,mat='trim',off=0.03)
    s.box(-8.6,-1.4,MV0-1.9,MV0+0.2,7.6,8.3,mat='trim')
    winS(-5,2.2,1.0,4.4,'arch',v=MV0-1.6)
    winS(-5,2.6,4.9,7.2,v=MV0-1.6)
    for u in (-17,-11,1,7):
        winS(u,2.6,1.0,3.2); winS(u,2.6,4.6,7.8)
    for u in (-17,-11,-5,1,7):
        winN(u,2.6,1.0,3.2); winN(u,2.6,4.6,7.8)
    for v in (-33.2,-27.6,-22,-16.4,-10.8):
        winW(v,2.6,1.0,3.2); winW(v,2.6,4.6,7.8)
        winE(v,2.6,1.0,3.2); winE(v,2.6,4.6,7.8)
    for u in (-19.6,-14,4,9.6):
        s.box(u-0.28,u+0.28,MV0-0.2,MV0,3.8,8.6,mat='trim')
    s.band(MU0,MU1,MV0,MV1,3.8,4.15,mat='trim',off=0.1)
    s.band(MU0,MU1,MV0,MV1,8.6,9.2,mat='trim',off=0.12)
    s.brackets(((MU0,MV0-0.15),(MU1,MV0-0.15)),8.6,n=15)
    for u in (-7.7,-2.3): s.cyl(u,MV0-1.45,0.32,0,7.6,mat='trim',seg=10)
    s.steps(((-8,MV0-1.6),(-2,MV0-1.6)),0.5,w=4.5,top=1.1,n=5)
    s.cyl(-5,-22,2.8,EAVE,TOTAL,mat='trim',seg=16)
    for u,v in ((MU0,MV0),(MU1,MV0),(MU0,MV1),(MU1,MV1)):
        s.box(u-0.5,u+0.5,v-0.5,v+0.5,7.3,8.5,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 9.2m/total 10.0m from nomination stories/dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
