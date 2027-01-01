#!/usr/bin/env python3
"""Stately Oaks (72000382), Jodeco Rd., Jonesboro.
Evidence: NPS nomination Text Section 7 read; Photos PDF as noted. Stately Oaks (Orr House): two-story frame Greek Revival, double galleries on front (house faces east) supported by four square pillars on each level, granite-slab foundations, hipped roof, mortar-covered end chimneys, central hall 10ft wide with two rooms each side, two-story rear wing over field-granite cellar. Moved 1972 to Jodeco Rd site. Photo 1 (front facade) viewed.
MATCH: Nearest candidate is named McDonald's (14.3m, 392m2) and is explicitly rejected as wrong building. Chosen unnamed candidate 22.4m, score 17.6, area 303.8m2, 24.2x12.6m (front width x gallery-to-rear-wing depth), east-facing long facade consistent with caption. Assumptive, identity_held.
Frame: u width 24.2m at 268.9deg, v depth 12.6m, front facade at +v. Anchor = footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions/features from evidence above."""
import sys
from pathlib import Path
REF="72000382"; NAME="Stately Oaks"; GERS="5458e6d0-e793-4146-9aff-9bf5a161468d"
ANG=268.9; EAVE=6.4; TOTAL=8.9; W=24.2; D=12.6
WALL=[0.84, 0.80, 0.72, 1]; ROOF=[0.36, 0.34, 0.33, 1]; ACCENT=[0.3, 0.3, 0.3, 1]; TEXTURE="clapboard"
ANCHOR=(-84.37121245,33.57265615)
FOOTPRINTS=[{'gersId': '5458e6d0-e793-4146-9aff-9bf5a161468d', 'version': 4, 'outline': [[-84.3712776, 33.5727667], [-84.3712826, 33.5725478], [-84.3711473, 33.5725456], [-84.3711423, 33.5727645], [-84.3712776, 33.5727667]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000316f1f03c31755c0725e526b50c94040ba241818c31755c0c9320e3f49c94040ebdf9ae0c01755c0febb992c49c94040622aa2cbc01755c0a7e7dd5850c94040316f1f03c31755c0725e526b50c94040",-84.37121245,33.57265615)
T,_th=uv_transform(ANG)
# main-block extents are explicit in build(); facade segments:
F=((-8,3),(8,3)); Bk=((8,-3),(-8,-3)); Lf=((-8,-3),(-8,3)); Rt=((8,3),(8,-3))
def build():
    # stage-5: shrink 22m block, make double galleries dominant, fix square-pillar box order
    s=UVSculptor(PTS,T,_th)
    s.walls(-8,8,-3,3,0,EAVE)
    s.roof_hip(-8,8,-3,3,EAVE,8.6,3.8,over=0.45); s.roof_shed_v(-8.6,8.6,3,5.8,6.55,6.2)  # gallery roof under eave
    s.walls(-2.4,2.4,-5.8,-3,0,5.8); s.roof_gable(-2.4,2.4,-5.8,-3,5.8,7.2,axis='v',over=0.3)
    s.box(-8.6,8.6,3,5.6,0,0.5,mat='trim'); s.box(-8.6,8.6,3,5.6,3.45,3.75,mat='trim')
    for t in (0.14,0.34,0.66,0.86):
        s.win(F,t,1.1,1.0,3.1); s.win(F,t,1.1,4.2,6.1)
    s.win(F,0.5,1.5,0.5,3.1,'door'); s.win(F,0.5,1.4,3.75,6.1,'door')
    for seg in (Lf,Rt):
        for t in (0.3,0.7): s.win(seg,t,1.0,1.0,3.1); s.win(seg,t,1.0,4.2,6.1)
    s.win(Bk,0.5,1.0,4.2,6.1)
    for u in (-8.1,-2.7,2.7,8.1):
        s.box(u-0.19,u+0.19,5.11,5.49,0.5,3.45,mat='trim')
        s.box(u-0.19,u+0.19,5.11,5.49,3.75,6.35,mat='trim')
    s.rail(((-8.6,5.45),(8.6,5.45)),0.55,1.4,n=21); s.rail(((-8.6,5.45),(8.6,5.45)),3.8,4.65,n=21)
    s.chimney(-8.35,0,0,8.9,0.85); s.chimney(8.35,0,0,8.9,0.85)
    s.band(-8,8,-3,3,0,0.45,mat='accent',off=0.06)
    s.steps(((-8.6,5.6),(8.6,5.6)),0.5,w=2.8,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.4m/total 8.9m from nomination form, story count and photo proportion; Overture height not used as authority.",photo_credit="NRHP nomination Photos PDF (see README evidence note)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
