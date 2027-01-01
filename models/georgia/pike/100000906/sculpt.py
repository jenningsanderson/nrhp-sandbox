#!/usr/bin/env python3
""" New Hebron Baptist Church (100000906), 570 New Hebron Church Rd., Concord.
Evidence: 1908 single-story white clapboard front-gable church, 33x48 ft, standing-seam tin roof, 30 brick piers, 4/4 windows (3 each east/west), two six-panel south doors, 1958 brick/CMU south porch with gabled portico on four square wood columns, brick steps, louver in portico gable, small brick chimney on ridge 12 ft from north gable, single north utility door. Photos embedded in Text PDF; Photos PDF not digitized (placeholder).
MATCH: score 30.0, dist 43.6 m, area 196.8 m2, margin 30.0; polygon-overlap 1.00 of footprint and 12.7x17.1 m outline (main block + south porch notch) converge with 33x48 ft church + porch, so sculpted despite point offset; identity_held flag for score<34/dist>25 m. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0deg from east (footprint axes), dimensions in metres from outline.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="100000906"; NAME='New Hebron Baptist Church'; GERS="8a214a72-262a-4b6f-b657-611ae480818a"
ANG=0; EAVE=3.6; TOTAL=6.8
WALL=[0.92, 0.9, 0.85, 1]; ROOF=[0.55, 0.57, 0.58, 1]; ACCENT=[0.25, 0.28, 0.3, 1]; TEXTURE="clapboard"
ANCHOR=(-84.49005970,33.10149272)
FOOTPRINTS=[
 {'gersId': '8a214a72-262a-4b6f-b657-611ae480818a', 'version': 4, 'outline': [[-84.4900006, 33.1015997], [-84.4901308, 33.1015956], [-84.4901226, 33.1014642], [-84.4901063, 33.1014642], [-84.4901056, 33.1014451], [-84.4900085, 33.1014462], [-84.4900091, 33.1014626], [-84.4899941, 33.1014642], [-84.4900006, 33.1015997]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000090000004e017a2b5c1f55c047640e38018d4040ca30934d5e1f55c071b5a915018d4040f4812e2b5e1f55c07f5b66c7fc8c40401184d0e65d1f55c07f5b66c7fc8c404089e5e0e35d1f55c0736b2d27fc8c4040c5909c4c5c1f55c0d8a66730fc8c404083cf204f5c1f55c03162fab9fc8c4040e9ae36105c1f55c07f5b66c7fc8c40404e017a2b5c1f55c047640e38018d4040",-84.49005970,33.10149272)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    # Stage 5 fix: documented 33x48 ft (10.1x14.6 m) block, not 12 m footprint width
    s.walls(-5.05,5.05,-3.2,11.4,0.5,EAVE)
    s.roof_gable(-5.05,5.05,-3.2,11.4,EAVE,TOTAL,axis='v',over=0.35)
    for pu in (-4.6,-2.3,0,2.3,4.6):
        for pv in (-2.8,1.0,4.8,8.6,11.0): s.box(pu-0.28,pu+0.28,pv-0.28,pv+0.28,0,0.5,mat='roof')  # discrete brick piers (30 documented, grey-brown palette limit)
    # Stage 2: openings/features
    F=((-5.05,-3.2),(5.05,-3.2)); Bk=((5.05,11.4),(-5.05,11.4)); Lf=((-5.05,11.4),(-5.05,-3.2)); Rt=((5.05,-3.2),(5.05,11.4))
    for t in (0.22,0.5,0.78):
        s.win(Lf,t,0.95,1.35,3.05); s.win(Rt,t,0.95,1.35,3.05)
    s.win(F,0.32,1.05,0.55,2.75,'door'); s.win(F,0.68,1.05,0.55,2.75,'door')
    s.win(Bk,0.5,1.0,0.55,2.65,'door')
    # stage-5: undocumented gable windows removed
    # Stage 3: materials/refinement
    s.box(-3.6,3.6,-5.3,-3.2,0,0.75,mat='roof')  # 1958 brick/CMU porch pad (muted, not slate slab)
    for u in (-3.2,-1.07,1.07,3.2): s.column(u,-5.0,0.75,3.15,0.16)
    s.roof_gable(-3.9,3.9,-5.45,-3.1,3.15,4.35,axis='v',over=0.18)
    s.win(((-3.9,-5.45),(3.9,-5.45)),0.5,0.65,3.45,4.05)
    s.steps(((-3.6,-5.3),(3.6,-5.3)),0.5,w=3.2,top=0.75,n=5)
    s.chimney(0,7.7,5.9,7.15,0.55)  # 12 ft from north gable
    s.band(-5.05,5.05,-3.2,11.4,3.38,3.6,mat='trim',off=0.05)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 3.6m/ridge 6.8m from 33 ft width, high-pitched roof and photo/text proportion; Overture height 3.57m is eave-like, not ridge.',photo_credit="NRHP nomination Text/Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
