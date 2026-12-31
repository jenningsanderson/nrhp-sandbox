#!/usr/bin/env python3
"""Wilcox-Cutts House (74000202), Orwell, Addison County, VT.
Evidence: Wilcox-Cutts House: 18th-century farmhouse + much larger 2.5-story Greek Revival addition, frame clapboard, medium-pitch slate gable roofs, temple-style addition (Sec.7).
Evidence: Central projecting two-story bay on five fluted Ionic columns, flanked by single-story three-bay wings with porticos on four smaller columns.
Evidence: Rear ell, chicken house, carriage shed, stable, granary and barns in complex; footprint merges house volumes, partition inferred.
Match: reassigned within NRHP polygon: dd963446 merged complex is house+addition+ell; smaller rectangles are outbuildings. Chosen dd963446-e62b-47bd-bb03-5e942f635846 score 30.0 dist 206.3m.
Footprint problem: merged complex footprint; internal partition inferred, outbuildings not separate
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -2.3 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement (candidate)."""
import sys
from pathlib import Path
REF="74000202"; NAME='Wilcox-Cutts House'; GERS="dd963446-e62b-47bd-bb03-5e942f635846"
ANG=-2.3; EAVE=7.0; TOTAL=10.2
WALL=[0.97, 0.97, 0.95]; ROOF=[0.40, 0.42, 0.45]; ACCENT=[0.32, 0.44, 0.52]; TEXTURE="clapboard"
ANCHOR=(-73.30600940000001, 43.783257500000005)
FOOTPRINTS=[
 {'gersId': 'dd963446-e62b-47bd-bb03-5e942f635846', 'version': 1, 'outline': [[-73.3057684, 43.7832699], [-73.3057624, 43.7833649], [-73.3060664, 43.7833739], [-73.3060704, 43.7833129], [-73.3061544, 43.7833149], [-73.3061614, 43.7831999], [-73.3060784, 43.7831979], [-73.3060824, 43.7831339], [-73.3059794, 43.7831309], [-73.3059704, 43.7832759], [-73.3057684, 43.7832699]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b0000009e899fb5915352c07938263042e445402d16759c915352c0cb2a114d45e44540e3998697965352c01e85909845e4454083914da8965352c07804dc9843e44540b2e19f08985352c019fca2a943e445400b13fc25985352c0805df2e43fe44540c580dbc9965352c0df652bd43fe445406578a2da965352c0c9714cbb3de44540fb0f9f2a955352c058fe21a23de44540d262df04955352c05b1f7b6242e445409e899fb5915352c07938263042e44540",-73.30600940000001,43.783257500000005)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # massing/footprint lock
    s.walls(-5.1,3.0,-13.9,2.2,0,7.0)
    s.roof_gable(-5.1,3.0,-13.9,2.2,7.0,10.2,axis='v')
    s.walls(-11.9,-5.1,-6.9,5.9,0,4.6)
    s.roof_gable(-11.9,-5.1,-6.9,5.9,4.6,7.2,axis='v')
    s.walls(3.0,19.4,2.2,12.7,0,5.4)
    s.roof_gable(3.0,19.4,2.2,12.7,5.4,8.4,axis='u')
    # identity/openings
    W(((-5.1,-13.9),(3.0,-13.9)),[0.167, 0.5, 0.833],1.22,1.1,3.3,'rect')
    W(((3.0,2.2),(-5.1,2.2)),[0.167, 0.5, 0.833],1.22,1.1,3.3,'rect')
    W(((-5.1,2.2),(-5.1,-13.9)),[0.1, 0.3, 0.5, 0.7, 0.9],1.22,1.1,3.3,'rect')
    W(((3.0,-13.9),(3.0,2.2)),[0.1, 0.3, 0.5, 0.7, 0.9],1.22,1.1,3.3,'rect')
    W(((-5.1,-13.9),(3.0,-13.9)),[0.167, 0.5, 0.833],1.22,4.5,6.7,'rect')
    W(((3.0,2.2),(-5.1,2.2)),[0.167, 0.5, 0.833],1.22,4.5,6.7,'rect')
    W(((-5.1,2.2),(-5.1,-13.9)),[0.1, 0.3, 0.5, 0.7, 0.9],1.22,4.5,6.7,'rect')
    W(((3.0,-13.9),(3.0,2.2)),[0.1, 0.3, 0.5, 0.7, 0.9],1.22,4.5,6.7,'rect')
    W(((-11.9,-6.9),(-5.1,-6.9)),[0.25, 0.75],1.22,1.0,3.0,'rect')
    W(((-5.1,5.9),(-11.9,5.9)),[0.25, 0.75],1.22,1.0,3.0,'rect')
    W(((-11.9,5.9),(-11.9,-6.9)),[0.167, 0.5, 0.833],1.22,1.0,3.0,'rect')
    W(((-5.1,-6.9),(-5.1,5.9)),[0.167, 0.5, 0.833],1.22,1.0,3.0,'rect')
    W(((3.0,2.2),(19.4,2.2)),[0.1, 0.3, 0.5, 0.7, 0.9],1.22,1.0,3.0,'rect')
    W(((19.4,12.7),(3.0,12.7)),[0.1, 0.3, 0.5, 0.7, 0.9],1.22,1.0,3.0,'rect')
    W(((3.0,12.7),(3.0,2.2)),[0.167, 0.5, 0.833],1.22,1.0,3.0,'rect')
    W(((19.4,2.2),(19.4,12.7)),[0.167, 0.5, 0.833],1.22,1.0,3.0,'rect')
    W(((3.0,2.2),(19.4,2.2)),[0.1, 0.3, 0.5, 0.7, 0.9],1.22,3.9,5.6,'rect')
    W(((19.4,12.7),(3.0,12.7)),[0.1, 0.3, 0.5, 0.7, 0.9],1.22,3.9,5.6,'rect')
    W(((3.0,12.7),(3.0,2.2)),[0.167, 0.5, 0.833],1.22,3.9,5.6,'rect')
    W(((19.4,2.2),(19.4,12.7)),[0.167, 0.5, 0.833],1.22,3.9,5.6,'rect')
    s.win(((-5.1,-13.9),(3.0,-13.9)),0.5,1.35,0.2,2.9,'door')
    for u in (-4.4,-2.2,0,2.2,4.4): s.column(u-1.05,-14.75,0,6.7,r=0.30)
    s.box(-5.3,3.2,-15.2,-13.85,6.65,7.35,mat='trim'); s.pyramid(-1.05,-14.5,4.45,0.85,7.35,9.3,mat='wall')
    for u in (-11,-9.4,-7.8,-6.2): s.column(u,-7.65,0,4.35,r=0.20)
    s.box(-12.1,-4.9,-8.05,-6.85,4.3,4.85,mat='trim'); s.pyramid(-8.5,-7.45,3.7,0.75,4.85,5.9,mat='roof')
    # materials/refinement + stage-5 fix round (judge-addison-a HELD)
    s.chimney(-1.0,-5.0,9.0,11.0,w=0.65,mat='wall'); s.band(-5.1,3.0,-13.9,2.2,6.55,7.0,mat='trim',off=0.12)
    s.box(-3.4,1.3,-14.35,-13.9,0,6.7,mat='wall'); s.win(((-3.4,-14.35),(1.3,-14.35)),0.5,1.5,0.15,3.1,'door')
    for t in (0.22,0.78): s.win(((-3.4,-14.35),(1.3,-14.35)),t,1.1,4.3,6.4,'rect')
    s.band(-11.9,-5.1,-6.9,5.9,0,0.55,mat='trim',off=0.07); s.band(3.0,19.4,2.2,12.7,0,0.55,mat='trim',off=0.07)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.0m/ridge 10.2m from 2.5 stories; Overture height 10.8m.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
