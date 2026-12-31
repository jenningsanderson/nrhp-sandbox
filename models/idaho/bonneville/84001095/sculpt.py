#!/usr/bin/env python3
"""Kress Building (84001095), 451 N. Park Ave., Idaho Falls, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-9). 1930-32 two-story brick, terra-cotta facade, front six second-story bays pilasters egg/dart+garland capitals, double 6/6 sash each bay (plain dark), molding bands, cornice scroll dentils, attic parapet Kress legend (not modelled) heraldic terra-cotta, storefront curved glass/mezzanine. Photo from south.
MATCH: Exact-name Kress score58.5 dist6.5m; nearer MarCellar's 0.6m rejected wrong building. Duplicate GERS note: same footprint was top candidate for demolished Douglas-Farr 84001035 (score20.1) - rejected there, claimed only here. Footprint depth 42.5m rear extent demoted to 30m block.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 151deg, model block 30.2x20.6m; merged/addition extents inset/demoted as noted.
No procedural generator; explicit dimensions from evidence. Plain dark sash/arch openings, seated features, no X/star/diamond muntins."""
import math, sys
from pathlib import Path
REF="84001095"; NAME='Kress Building'; GERS="ab2a45e7-1658-414e-9efa-81ca1e844f56"
ANG=151; EAVE=8.8; TOTAL=9.7
MU0=-14.2; MU1=16; MV0=-9.3; MV1=11.3; W=MU1-MU0; D=MV1-MV0
WALL=[0.52,0.34,0.24,1]; ROOF=[0.28, 0.26, 0.24, 1]; ACCENT=[0.10,0.14,0.18,1]; TEXTURE="brick"
ANCHOR=(-112.0405975,43.4933016)
FOOTPRINTS=[{'gersId': 'ab2a45e7-1658-414e-9efa-81ca1e844f56', 'version': 1, 'outline': [[-112.0404126, 43.4932811], [-112.040388, 43.4933134], [-112.0408494, 43.493498], [-112.0409725, 43.4933362], [-112.040511, 43.4931516], [-112.0404518, 43.4932294], [-112.0404126, 43.4932811]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000070000002ad6ba1e96025cc0111ec8d523bf4540a7c98cb795025cc0dbd6bbe424bf4540eb43cd469d025cc01a5245f12abf454043e21e4b9f025cc06a77fea325bf4540350873bb97025cc02bfc74971fbf45401e8425c396025cc07d36172422bf45402ad6ba1e96025cc0111ec8d523bf4540",-112.0405975,43.4933016)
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
    s.box(MU0+0.35,MU1-0.35,MV0+0.35,MV1-0.35,EAVE,9.15,mat='roof')
    # light terra-cotta front differentiated from warm-brick side walls
    s.seg((MU0,MV1),(MU0,MV0),0,EAVE,mat='trim',off=0.03)
    # six front bays, double plain sash each, storefront + mezzanine below
    for v in (-7.5,-4.5,-1.5,1.5,4.5,7.5):
        winW(v-0.58,0.88,4.8,7.8); winW(v+0.58,0.88,4.8,7.8)
        winW(v,2.45,0.45,3.3)
    winW(0,1.9,0.2,3.2,'door')
    s.seg((MU0,MV1),(MU0,MV0),3.45,4.15,mat='trim',off=0.12)
    s.seg((MU0,MV1),(MU0,MV0),7.95,8.35,mat='trim',off=0.14)
    for v in (-9,-6,-3,0,3,6,9):
        s.box(MU0-0.4,MU0+0.05,v-0.32,v+0.32,4.15,8.45,mat='trim')
        s.box(MU0-0.48,MU0+0.05,v-0.48,v+0.48,7.95,8.45,mat='trim')
    s.brackets(((MU0-0.2,MV0),(MU0-0.2,MV1)),8.35,n=12)
    # attic parapet on the front, stepped centre, heraldic shields + legend panel (plain)
    s.box(MU0-0.28,MU0+0.28,MV0,MV1,EAVE,9.3,mat='trim')
    s.box(MU0-0.32,MU0+0.32,-3.2,3.2,EAVE,TOTAL,mat='trim')
    s.box(MU0-0.42,MU0-0.2,-2.2,2.2,9.05,9.55,mat='wall')
    for v in (-6.5,6.5):
        s.box(MU0-0.42,MU0-0.2,v-0.55,v+0.55,8.95,9.25,mat='wall')
    for u in (-8,-1,6,13): winS(u,1.3,4.8,7.6); winN(u,1.3,4.8,7.6)
    s.band(MU0,MU1,MV0,MV1,8.35,8.8,mat='trim',off=0.1)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.8m/total 9.7m from nomination stories/dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
