#!/usr/bin/env python3
"""Daniels, Capts. Louis and Philomene, House (01000733), Vergennes, Addison County, VT.
Evidence: Vernacular wood-frame house: 1.5-story gable-front main block, contemporaneous 1.5-story west ell with lower ridge, shed-roof rear appendage/garage (Sec.7).
Evidence: Wood/aluminium weatherboard, standing-seam metal roof, stone foundation, shed porch spanning main front and ell front with chamfered posts.
Evidence: Mixed 1/1, 2/2, 6/6 sash; two gable dormers on ell front slope; brick chimney at ell rear slope.
Match: assumptive (nearest footprint 33.5m at 50 Macdonough Dr, plan size converges; score 6.5 weak, reassessed). Chosen 3c5909cd-0c89-469a-b17d-49e857924572 score 6.5 dist 33.5m.
Footprint problem: weak match: nearest candidate only, identity flagged for judge; footprint rectangle merges main+ell+rear shed
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 69.5 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement (candidate)."""
import sys
from pathlib import Path
REF="01000733"; NAME='Daniels, Capts. Louis and Philomene, House'; GERS="3c5909cd-0c89-469a-b17d-49e857924572"
ANG=69.5; EAVE=3.9; TOTAL=6.6
WALL=[0.95, 0.94, 0.90]; ROOF=[0.52, 0.55, 0.57]; ACCENT=[0.32, 0.44, 0.52]; TEXTURE="clapboard"
ANCHOR=(-73.25892945, 44.169934675)
FOOTPRINTS=[
 {'gersId': '3c5909cd-0c89-469a-b17d-49e857924572', 'version': 1, 'outline': [[-73.2590245, 44.1698809], [-73.2589064, 44.1698499], [-73.2588345, 44.169988], [-73.2589524, 44.1700199], [-73.2590245, 44.1698809]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000037177fdb935052c087db46a8be154640682e26ec915052c04cdd3aa4bd154640e62494be905052c0315bb22ac2154640204e16ad925052c0a8154b36c315464037177fdb935052c087db46a8be154640",-73.25892945,44.169934675)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # massing/footprint lock
    s.walls(-8.2,-0.5,-5.0,5.0,0,3.9)
    s.roof_gable(-8.2,-0.5,-5.0,5.0,3.9,6.6,axis='v')
    s.walls(-0.5,8.2,-4.2,4.2,0,3.6)
    s.roof_gable(-0.5,8.2,-4.2,4.2,3.6,6.0,axis='u')
    # identity/openings
    W(((-8.2,-5.0),(-0.5,-5.0)),[0.167, 0.5, 0.833],1.22,1.0,2.8,'rect')
    W(((-0.5,5.0),(-8.2,5.0)),[0.167, 0.5, 0.833],1.22,1.0,2.8,'rect')
    W(((-8.2,5.0),(-8.2,-5.0)),[0.25, 0.75],1.22,1.0,2.8,'rect')
    W(((-0.5,-5.0),(-0.5,5.0)),[0.25, 0.75],1.22,1.0,2.8,'rect')
    W(((-8.2,-5.0),(-0.5,-5.0)),[0.167, 0.5, 0.833],1.22,3.2,4.2,'rect')
    W(((-0.5,5.0),(-8.2,5.0)),[0.167, 0.5, 0.833],1.22,3.2,4.2,'rect')
    W(((-8.2,5.0),(-8.2,-5.0)),[0.25, 0.75],1.22,3.2,4.2,'rect')
    W(((-0.5,-5.0),(-0.5,5.0)),[0.25, 0.75],1.22,3.2,4.2,'rect')
    W(((-0.5,-4.2),(8.2,-4.2)),[0.167, 0.5, 0.833],1.22,1.0,2.8,'rect')
    W(((8.2,4.2),(-0.5,4.2)),[0.167, 0.5, 0.833],1.22,1.0,2.8,'rect')
    W(((-0.5,4.2),(-0.5,-4.2)),[0.25, 0.75],1.22,1.0,2.8,'rect')
    W(((8.2,-4.2),(8.2,4.2)),[0.25, 0.75],1.22,1.0,2.8,'rect')
    s.win(((-8.2,-5.0),(-0.5,-5.0)),0.3,1.35,0.2,2.9,'door')
    s.box(-8.3,8.3,-6.25,-4.95,2.65,3.05,mat='roof'); s.box(-8.3,8.3,-6.3,-6.05,2.35,2.7,mat='trim')
    for u in (-7.5,-3.5,0.5,4.5,7.5): s.column(u,-5.95,0,2.65,r=0.17)
    for u in (2.0,5.5): s.dormer(u,-3.7,'S',4.0,w=1.35,h=1.45,depth=1.5)
    # materials/refinement + stage-5 fix round (judge-addison-a HELD)
    s.chimney(6.8,2.5,4.9,6.9,w=0.60,mat='wall'); s.band(-8.2,-0.5,-5.0,5.0,0,0.45,mat='trim',off=0.06)
    s.brackets(((-8.2,-6.1),(8.2,-6.1)),2.35,n=16); s.box(-8.2,8.2,-6.2,-5.0,0,0.18,mat='trim')
    s.band(-0.5,8.2,-4.2,4.2,0,0.45,mat='trim',off=0.06)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 3.9m/ridge 6.6m from 1.5 stories; Overture height 13.4m is ML over-read, not used.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
