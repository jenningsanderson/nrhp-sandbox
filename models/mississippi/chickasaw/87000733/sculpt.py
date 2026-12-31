#!/usr/bin/env python3
"""Merchants and Farmers Bank Building (87000733), 423 Main St., Okolona.
Evidence: Two-story stone-facade commercial row bank, first-story large arch divided into three bays by slender engaged Tuscan columns with dentilled transom bar, angled end-bay entrance, three large arched 1/1 windows on second level, plain stone belt course, scrolled keystones, stepped parapet. Photo 1 viewed (front elevation in row).
MATCH: score 90.0 point-in-footprint but area 1819.1 m2 is merged Main Street row (OSM); bank modelled as its 11 m frontage portion at north edge near NPS point, rest flagged merged. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u along facade at 0deg, +v toward front (90deg from east). Blocks (ou,ov,W,D,eave,roof): [(-2, 20, 11, 15, 7.2, 'flat')].
No procedural generator; explicit dimensions from evidence above. Stage-5 fix round addressing the independent judge's largest discrepancy; still HELD pending re-judge."""
import math, sys
from pathlib import Path
REF='87000733'; NAME='Merchants and Farmers Bank Building'; GERS='913261e5-1f21-4165-8737-116c9a2b7c1a'
ANG=0; EAVE=7.2; TOTAL=8.15; W=11; D=15
WALL=[0.62, 0.55, 0.47, 1]; ROOF=[0.3, 0.3, 0.32, 1]; ACCENT=[0.15, 0.19, 0.23, 1]; TEXTURE='stone'  # dark glass
ANCHOR=(-88.7488683,34.0040172)
FOOTPRINTS=[
 {'gersId': '913261e5-1f21-4165-8737-116c9a2b7c1a', 'version': 1, 'outline': [[-88.7490921, 34.0043217], [-88.7491345, 34.0041075], [-88.7489201, 34.0040783], [-88.7489694, 34.0038295], [-88.7487997, 34.0038064], [-88.7487853, 34.0038793], [-88.7486613, 34.0038625], [-88.7485841, 34.0042527], [-88.7490921, 34.0043217]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000900000049ccfd1ff12f56c0e1140c9d8d0041408a73d4d1f12f56c08c153598860041404b34924eee2f56c0c88f42a3850041401aad591def2f56c049a12c7c7d0041404cb09355ec2f56c0fcc165ba7c0041406fce2d19ec2f56c0d150ed1d7f004140f9d11511ea2f56c02497ff907e0041408ff348cde82f56c0b9b53b5a8b00414049ccfd1ff12f56c0e1140c9d8d004140',-88.7488683,34.0040172)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage-5: first-story great arch in three bays divided by engaged Tuscan
    # columns, angled end-bay entrance, stepped parapet, stone belt course,
    # scrolled keystones; blank party walls. Placement in the merged Main
    # Street row footprint remains approximate (HELD).
    s.walls(-7.5,3.5,12.5,27.5,0,7.2)
    s.box(-7.3,3.3,12.7,27.3,7.2,7.42,mat="roof")  # flat roof behind parapet
    F=((-7.5,27.5),(3.5,27.5))
    s.win(F,0.5,8.7,0.35,3.95,"arch")  # great arch, dark glass
    for u in (-5.35,-2.0,1.35): s.column(u,27.68,0.35,3.6,0.23)  # engaged Tuscan columns
    s.box(-6.45,2.45,27.5,27.72,3.52,3.74,mat="trim")  # dentilled transom bar
    s.brackets(((-6.45,27.62),(2.45,27.62)),3.54,n=11)
    s.win(((1.35,27.62),(3.5,26.1)),0.5,1.25,0.15,2.7,"door")  # angled end-bay entrance
    s.band(-7.5,3.5,12.5,27.5,4.02,4.38,mat="trim",off=0.1)  # plain stone belt course
    for u in (-5.35,-2.0,1.35):
        s.win(F,(u+7.5)/11,1.5,4.72,6.78,"arch")  # three large arched 1/1 windows
        s.box(u-0.17,u+0.17,27.5,27.74,6.68,7.08,mat="trim")  # scrolled keystone
    for u0,u1,h in ((-7.5,-6.4,7.48),(-6.4,-4.6,7.78),(-4.6,0.6,8.15),(0.6,2.4,7.78),(2.4,3.5,7.48)):
        s.box(u0,u1,27.15,27.62,7.2,h,mat="wall")  # stepped parapet
    s.band(-7.5,3.5,12.5,27.5,6.92,7.2,mat="trim",off=0.08)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave/total from nomination form, documented dimensions and photo proportion; Overture height not used.",photo_credit="NRHP nomination Photos PDF / Text PDF photos / MDAH substitute as noted in README")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
