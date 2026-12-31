#!/usr/bin/env python3
"""Buhl IOOF Building (84000482), 1014-16 Main St., Buhl, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-11).
1920 Buhl IOOF Building, 1014-16 Main: three-story local basalt masonry, Commercial Style straight front level skyline, two corner piers, storefronts/entrances first level, horizontal concrete band lintels second level, regular one-over-one sash second/third with transoms third, large concrete lintels, decorative band above third windows with IOOF inscription centre, two attic vents, concrete cornice, cross patterns at pier tops. Dressed lava-rock facade, random rubble sides/back. 50ft wide x 120ft deep. Photo from south: four bays upper floors, altered storefront.
MATCH: Chosen 0cfe1be4 v2 score90 point-in-footprint area2078.7m2 66.8x38.7m merged Main St block shared with Hotel Buhl (85002158) — duplicate GERS, each building modelled as documented-width inset at opposite ends (IOOF NE end by address), footprint_problem one-of-several. Parent must group shared GERS in index.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u = front width at
45.6deg, v = depth, front at -v. Model 15.2x30.0m.
Individual specification; no procedural generator."""
import math, sys
from pathlib import Path
REF="84000482"; NAME='Buhl IOOF Building'; GERS="0cfe1be4-704b-4c57-9de4-2e883880ca77"
ANG=45.6; EAVE=10.8; TOTAL=11.3; W=15.2; D=30.0
CU=11.0; CV=-2.0
WALL=[0.3, 0.27, 0.25, 1]; ROOF=[0.36, 0.34, 0.32, 1]; ACCENT=[0.1, 0.14, 0.18, 1]; TEXTURE="stone"
ANCHOR=(-114.76053798000001,42.59881299)
FOOTPRINTS=[
 {'gersId': '0cfe1be4-704b-4c57-9de4-2e883880ca77', 'version': 2, 'outline': [[-114.7603504, 42.5988643], [-114.7605521, 42.5990088], [-114.760661, 42.5989264], [-114.7604882, 42.5988026], [-114.7605591, 42.598749], [-114.7607384, 42.5988774], [-114.7610134, 42.5986692], [-114.760674, 42.5984262], [-114.760106, 42.598856], [-114.7602372, 42.59895], [-114.7603504, 42.5988643]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000b0000000860b994a9b05cc0f89edb95a74c4540dd19b7e2acb05cc013020352ac4c4540ee9579abaeb05cc0035bca9ea94c45409cffb2d6abb05cc040e14790a54c4540364b1300adb05cc0a0c1a6cea34c4540ed331df0afb05cc021a8bf03a84c454056348c71b4b05cc0ae8f3d31a14c4540b83a00e2aeb05cc0e708cf3a994c454093dfa293a5b05cc0b6813b50a74c4540f8ccedb9a7b05cc038f8c264aa4c45400860b994a9b05cc0f89edb95a74c4540",-114.76053798000001,42.59881299)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(CU-W2,CU+W2,CV-D2,CV+D2,0,EAVE)
    s.box(CU-W2-0.25,CU+W2+0.25,CV-D2-0.25,CV+D2+0.25,EAVE,EAVE+0.4,mat='roof')
    F=((CU-W2,CV-D2),(CU+W2,CV-D2))
    for u in (-5.7,-1.9,1.9,5.7):
     s.win(F,(u+W2)/W,1.35,4.6,7.3); s.win(F,(u+W2)/W,1.35,8.0,10.35)
    for u in (-5.2,0,5.2): s.win(F,(u+W2)/W,3.4,0.25,3.55)
    s.win(F,0.5,1.8,0.15,3.4,'door')
    s.band(CU-W2,CU+W2,CV-D2,CV+D2,3.85,4.3,mat='trim',off=0.12)
    s.band(CU-W2,CU+W2,CV-D2,CV+D2,7.55,7.9,mat='trim',off=0.12)
    s.band(CU-W2,CU+W2,CV-D2,CV+D2,EAVE-0.15,EAVE+0.55,mat='trim',off=0.12)
    for u in (CU-W2,CU+W2): s.box(u-0.4,u+0.4,CV-D2-0.4,CV-D2+0.4,0,EAVE+0.7,mat='wall')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 10.8m/total 11.3m from nomination form, documented dimensions/stories and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
