#!/usr/bin/env python3
"""McKenstry Manor (78000255), Bethel, Windsor County, VT.
Evidence: Two-story post-and-beam manor, hip roof, low fieldstone foundation, main rectangle five bays wide/three deep (Section 7).
Evidence: Asbestos shingles over clapboard; central Georgian doorway semicircular headlight, broken pediment, pilasters, 4/4 sidelights; Palladian window above.
Evidence: 1783 original house is present 1.5-story ell/woodshed, not separable in footprint. Photos viewed.
Match: weak polygon-assumptive: sole candidate inside NRHP polygon (162m2, 17.9x9m rect matching 5x3-bay manor). Chosen 4fc8e64b-1fce-4221-80d1-3dcaf3a340ac score 30.0 dist 256.7m.
Footprint problem: assumptive (score 30, dist 256m polygon offset); ell excluded, flagged
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 12.5 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1 massing, stage-2 identity/openings,
stage-3 candidate judged HELD; stage-5 fix round applied
(pending independent re-judge, no self-score)."""
import sys
from pathlib import Path
REF="78000255"; NAME='McKenstry Manor'; GERS="4fc8e64b-1fce-4221-80d1-3dcaf3a340ac"
ANG=12.5; EAVE=6.2; TOTAL=9.2
WALL=[0.82, 0.8, 0.74]; ROOF=[0.34, 0.33, 0.32]; ACCENT=[0.18, 0.22, 0.26]; TEXTURE="clapboard"
ANCHOR=(-72.65098895, 43.86473865)
FOOTPRINTS=[
 {'gersId': '4fc8e64b-1fce-4221-80d1-3dcaf3a340ac', 'version': 1, 'outline': [[-72.6510852, 43.8646819], [-72.6508682, 43.8647159], [-72.6508922, 43.8647959], [-72.6511102, 43.8647609], [-72.6510852, 43.8646819]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000373a4261ab2952c0b9f880e5adee4540694018d3a72952c0656ab702afee45402d0ec237a82952c0811bcea1b1ee4540e4c51dcaab2952c0052e347cb0ee4540373a4261ab2952c0b9f880e5adee4540",-72.65098895,43.86473865)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # massing (footprint-rooted)
    s.walls(-9.0,8.9,-4.5,4.5,0,6.2)
    s.roof_hip(-9.0,8.9,-4.5,4.5,6.2,9.2,2.9)
    # openings / identity features
    W(((-9.0,-4.5),(8.9,-4.5)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,1.0,3.0)
    W(((8.9,4.5),(-9.0,4.5)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,1.0,3.0)
    W(((-9.0,4.5),(-9.0,-4.5)),[0.167, 0.5, 0.833],1.05,1.0,3.0)
    W(((8.9,-4.5),(8.9,4.5)),[0.167, 0.5, 0.833],1.05,1.0,3.0)
    W(((-9.0,-4.5),(8.9,-4.5)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,3.9,5.9)
    W(((8.9,4.5),(-9.0,4.5)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,3.9,5.9)
    W(((-9.0,4.5),(-9.0,-4.5)),[0.167, 0.5, 0.833],1.05,3.9,5.9)
    W(((8.9,-4.5),(8.9,4.5)),[0.167, 0.5, 0.833],1.05,3.9,5.9)
    s.win(((-9.0,-4.5),(8.9,-4.5)),0.5,1.25,0.25,2.85,'door')
    s.win(((-9.0,-4.5),(8.9,-4.5)),0.5,1.6,3.9,5.9,'arch')
    for u in (-6,6): s.chimney(u,0,8.2,10.5,w=1.05,mat='roof')
    # materials / refinement
    s.band(-9.0,8.9,-4.5,4.5,5.7,6.2,mat='trim',off=0.09)

    # stage-5 fix: Georgian doorway, Palladian window, foundation, ell
    for u in (-1.05,1.05): s.box(u-0.15,u+0.15,-4.78,-4.46,0,3.35,mat='trim')
    s.win(((-9.0,-4.52),(8.9,-4.52)),0.5,1.15,2.9,3.75,'arch')
    for du in (-1.55,1.55):
        s.win(((-9.0,-4.52),(8.9,-4.52)),0.5+du/17.9,0.42,0.45,2.75)
    for sgn in (-1,1):
        for i in range(3):
            s.box(sgn*(0.25+i*0.42)-0.24,sgn*(0.25+i*0.42)+0.24,-4.82,-4.48,3.85+i*0.22,4.12+i*0.22,mat='trim')
    for du in (-1.35,1.35):
        s.win(((-9.0,-4.52),(8.9,-4.52)),0.5+du/17.9,0.8,3.9,5.7)
        s.box(du-0.62,du-0.42,-4.66,-4.44,3.85,5.95,mat='trim')
        s.box(du+0.42,du+0.62,-4.66,-4.44,3.85,5.95,mat='trim')
    s.band(-9.0,8.9,-4.5,4.5,0,0.7,mat='roof',off=0.1)
    for u in (-7.2,-3.6,3.55,7.1):
        for h0,h1 in ((1.0,3.0),(3.9,5.9)):
            for du in (-0.82,0.82): s.box(u+du-0.17,u+du+0.17,-4.6,-4.5,h0,h1,mat='accent')
    s.walls(-14.6,-9.0,-1.2,4.5,0,3.6,mat='trim')
    s.roof_gable(-14.6,-9.0,-1.2,4.5,3.6,5.7,axis='u',gable='trim')
    for t in (0.25,0.55,0.85): s.win(((-14.6,-1.2),(-9.0,-1.2)),t,0.9,1.0,2.8)
    s.win(((-14.6,-1.2),(-14.6,4.5)),0.5,1.0,0.2,2.6,'door')
    s.walls(-17.2,-14.6,0.4,4.5,0,2.7,mat='trim')
    s.roof_shed_u(-17.2,-14.6,0.4,4.5,2.7,3.6)
    s.steps(((-2.0,-4.7),(2.0,-4.7)),0.5,w=2.2,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.2m/hip 9.2m; Overture height 5.8m under-read.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
