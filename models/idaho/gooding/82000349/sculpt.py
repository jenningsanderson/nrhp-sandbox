#!/usr/bin/env python3
"""Trinity Episcopal Church (82000349), 7th and Idaho Sts., Gooding, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF. 1909 T-shaped north-facing bungalow church: steepled nave + short east ell (1909), long west ell later, one story, low gables, square-shingle siding, battered uncoursed black lava-rock half-walls (west wing shingled to concrete foundation), outset stone porch with double doors up concrete steps, battered stone chimney with concrete hood right of nave, flared shingled half-story, exposed rafters/purlin gable framework, steeple far back with polygonal shingled drum, louvered vents, steep octagonal cap and cross, larger cross on front ridge, double-hung sash (9/9 in west wing, five-bay front). Photos viewed NNE and WSW.
MATCH: Chosen 37229ac0 v2 score26.0 dist14.0m area707.9m2, nearest <=25m assumptive flagged; outline larger than church (merged/complex), church modelled at photo scale inside it. Rejected 9d7ba897 (Thompson Mortuary candidate, east) and 2a4d0faf/b11acafa blocks.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u width 24.0m at 0deg, v depth 16.0m.
STAGE-5 RE-ROOT (match-bug correction): corrected top candidate fb998c78 v2 score38.3 dist1.7m area359.6m2 replaces wrong footprint ~60-150m from NRHP point. Identity check: T-ish outline 31.9x15.5m: long west ell, central nave/porch north bump, short east ell. Anchor=vertex-mean [-114.7137342, 42.9383601].
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="82000349"; NAME='Trinity Episcopal Church'; GERS="fb998c78-5a70-49ec-a497-e2e4e32c5a72"
ANG=0; EAVE=3.7; TOTAL=11.0; W=32.0; D=15.5
WALL=[0.36, 0.3, 0.26, 1]; ROOF=[0.3, 0.26, 0.22, 1]; ACCENT=[0.13, 0.12, 0.11, 1]  ; TEXTURE="shingle"  # accent=black lava rock / dark glass
ANCHOR=(-114.7137342,42.9383601)
FOOTPRINTS=[
 {'gersId': 'fb998c78-5a70-49ec-a497-e2e4e32c5a72', 'version': 2, 'outline': [[-114.713987, 42.938388], [-114.713987, 42.938294], [-114.713662, 42.938293], [-114.713662, 42.938306], [-114.713595, 42.938306], [-114.713595, 42.938381], [-114.713665, 42.938381], [-114.713665, 42.938432], [-114.713762, 42.938433], [-114.713762, 42.938387], [-114.713987, 42.938388]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b0000003ab187f6b1ad5cc0bc7a15191d7845403ab187f6b1ad5cc03a048e041a784540789961a3acad5cc06a882afc19784540789961a3acad5cc0fed137691a784540b4e55c8aabad5cc0fed137691a784540b4e55c8aabad5cc009185dde1c78454031d3f6afacad5cc009185dde1c78454031d3f6afacad5cc08bc22e8a1e7845402ac8cf46aead5cc05c3e92921e7845402ac8cf46aead5cc0ebfeb1101d7845403ab187f6b1ad5cc0bc7a15191d784540",-114.7137342,42.9383601)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
def build():
    s=UVSculptor(PTS,T,_th)
    # Outline-rooted: nave u -2.2..5.7 v -7.4..5.9, porch to v7.9,
    # long west ell u -20.6..-2.2 v -7.4..3.1, short east ell u 5.7..11.4 v -6..2.3
    s.walls(-2.2,5.7,-7.4,5.9,0,EAVE); s.roof_gable(-2.2,5.7,-7.4,5.9,EAVE,6.4,axis='v',over=0.45)
    s.walls(-20.6,-2.2,-7.4,3.1,0,3.3); s.roof_gable(-20.6,-2.2,-7.4,3.1,3.3,5.2,axis='u',over=0.4)
    s.walls(5.7,11.4,-6.0,2.3,0,3.4); s.roof_gable(5.7,11.4,-6.0,2.3,3.4,5.4,axis='u',over=0.4)
    s.walls(0.0,3.5,5.9,7.9,0,3.1); s.roof_gable(0.0,3.5,5.9,7.9,3.1,4.3,axis='v',over=0.3)
    s.win(((0.0,7.9),(3.5,7.9)),0.5,1.7,0.45,2.85,'door')
    for u in (-18.9,-15.5,-12.1,-5.3):  # five-bay west front (4th bay = door)
     s.win(((u-0.8,3.1),(u+0.8,3.1)),0.5,0.95,1.15,2.85)
    s.win(((-9.5,3.1),(-7.9,3.1)),0.5,1.0,0.2,2.7,'door')
    s.box(-9.6,-7.8,3.1,4.0,2.75,2.95,mat='roof')  # small overdoor
    for u in (-18.9,-15.5,-12.1,-8.7,-5.3):  # 9/9 sash, west wing south side
     s.win(((u+0.8,-7.4),(u-0.8,-7.4)),0.5,0.95,1.15,2.85)
    for u in (-0.6,4.1): s.win(((u-0.5,5.9),(u+0.5,5.9)),0.5,0.9,1.2,3.0,'arch')
    s.win(((0.8,-7.4),(2.7,-7.4)),0.5,1.0,1.2,3.0,'arch')
    s.win(((7.6,2.3),(9.6,2.3)),0.5,1.0,1.15,2.8)
    s.band(-2.2,5.7,-7.4,5.9,0,1.85,mat='accent',off=0.12)  # battered black lava half-wall
    s.band(-2.2,5.7,-7.4,5.9,0,0.9,mat='accent',off=0.24)
    s.band(5.7,11.4,-6.0,2.3,0,1.7,mat='accent',off=0.12)  # east ell (1909) half-wall; west wing shingled to foundation
    s.band(0.0,3.5,5.9,7.9,0,3.1,mat='accent',off=0.1)  # stone porch to eaves
    s.band(0.0,3.5,5.9,7.9,0,1.2,mat='accent',off=0.22)
    s.cyl(1.75,-3.5,1.55,5.2,7.3,mat='wall',seg=8)  # polygonal steeple drum, far back
    s.cone(1.75,-3.5,1.85,7.3,TOTAL-0.7,mat='roof',seg=8)
    s.box(1.66,1.84,-3.59,-3.41,TOTAL-0.7,TOTAL,mat='trim')
    s.box(1.33,2.17,-3.59,-3.41,TOTAL-0.42,TOTAL-0.24,mat='trim')
    s.chimney(6.1,4.2,0,6.2,0.95,mat='accent')  # battered lava chimney right of nave
    s.box(1.65,1.85,4.9,5.1,6.3,7.7,mat='trim')  # larger cross on front ridge
    s.box(1.2,2.3,4.9,5.1,7.05,7.28,mat='trim')
    s.steps(((0.0,7.9),(3.5,7.9)),0.5,w=2.4,top=0.45,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.7m/total 11.0m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
