#!/usr/bin/env python3
"""Spaulding, Zachariah, Farm (93001175), Ludlow, Windsor County, VT.
Evidence: 1798 Georgian plan farmhouse clapboard, rectangular three-by-five-bay 2.5-story, stone/concrete foundation, green asphalt roof, ell north (Section 7).
Evidence: West gable facing road repeated windows south wall; 1.5-story ell six-over-nine gable window.
Evidence: c.1840 early barn + c.1870 addition, milkhouse, shed separate, not modelled. Photos viewed.
Match: reassigned within polygon: 53724071 (215m2, 22.4x9.6m rect) farmhouse+ell; top 49.9m2 candidate is milkhouse, h9 candidates are barns, rejected. Chosen 53724071-d900-4ad2-b399-1656033b5360 score 30.0 dist 44.0m.
Footprint problem: assumptive-flagged reassignment; ell merged in rectangle, flagged
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 88.1 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1 massing, stage-2 identity/openings,
stage-3 candidate judged HELD; stage-5 fix round applied
(pending independent re-judge, no self-score)."""
import sys
from pathlib import Path
REF="93001175"; NAME='Spaulding, Zachariah, Farm'; GERS="53724071-d900-4ad2-b399-1656033b5360"
ANG=88.1; EAVE=6.2; TOTAL=9.4
WALL=[0.92, 0.9, 0.85]; ROOF=[0.36, 0.44, 0.38]; ACCENT=[0.55, 0.3, 0.22]; TEXTURE="clapboard"
ANCHOR=(-72.69149254999999, 43.3811194)
FOOTPRINTS=[
 {'gersId': '53724071-d900-4ad2-b399-1656033b5360', 'version': 4, 'outline': [[-72.6915468, 43.3812221], [-72.6915562, 43.3810196], [-72.6914383, 43.3810167], [-72.6914289, 43.3812192], [-72.6915468, 43.3812221]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000d269824d422c52c09801c2e2cbb045402596ef74422c52c048911040c5b04540eb6c6d86402c52c06cddbc27c5b045409840005f402c52c0bb4d6ecacbb04540d269824d422c52c09801c2e2cbb04540",-72.69149254999999,43.3811194)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # massing (footprint-rooted)
    s.walls(-11.2,11.2,-4.8,4.8,0,6.2)
    s.roof_gable(-11.2,11.2,-4.8,4.8,6.2,9.4,axis='u')
    # openings / identity features
    W(((-11.2,-4.8),(11.2,-4.8)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,1.0,3.1)
    W(((11.2,4.8),(-11.2,4.8)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,1.0,3.1)
    W(((-11.2,4.8),(-11.2,-4.8)),[0.167, 0.5, 0.833],1.05,1.0,3.1)
    W(((11.2,-4.8),(11.2,4.8)),[0.167, 0.5, 0.833],1.05,1.0,3.1)
    W(((-11.2,-4.8),(11.2,-4.8)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,4.1,5.9)
    W(((11.2,4.8),(-11.2,4.8)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,4.1,5.9)
    W(((-11.2,4.8),(-11.2,-4.8)),[0.167, 0.5, 0.833],1.05,4.1,5.9)
    W(((11.2,-4.8),(11.2,4.8)),[0.167, 0.5, 0.833],1.05,4.1,5.9)
    s.win(((-11.2,-4.8),(2.0,-4.8)),0.5,1.3,0.25,2.9,'door')
    s.chimney(-4.6,0,8.7,10.5,w=0.95,mat='accent')
    # materials / refinement
    s.band(-11.2,11.2,-4.8,4.8,5.7,6.2,mat='trim',off=0.09)

    # stage-5 fix: house/ell partition, south entrance, gable windows
    for v in (-4.8,4.8): s.box(1.82,2.18,v-0.18,v+0.18,0,6.2,mat='trim')
    s.box(2.0,11.2,-4.92,4.92,0,4.55,mat='trim')
    s.roof_gable(2.0,11.2,-4.8,4.8,4.55,7.15,axis='u',gable='trim')
    for t in (0.18,0.42,0.66,0.88):
        s.win(((2.0,-4.95),(11.2,-4.95)),t,0.92,1.0,2.95)
        s.win(((11.2,4.95),(2.0,4.95)),t,0.92,1.0,2.95)
    s.win(((11.24,-4.8),(11.24,4.8)),0.5,1.05,3.6,5.5)
    s.win(((11.24,-4.8),(11.24,4.8)),0.5,0.95,1.0,2.95)
    for u in (-5.65,-3.55): s.box(u-0.14,u+0.14,-5.08,-4.76,0,3.3,mat='trim')
    s.box(-5.95,-3.25,-5.12,-4.74,3.3,3.65,mat='trim')
    s.win(((-11.2,-4.84),(2.0,-4.84)),0.5,1.35,2.9,3.7,'arch')
    for t in (0.3,0.7):
        for h0,h1 in ((1.0,3.1),(4.1,5.9)):
            s.win(((-11.24,4.8),(-11.24,-4.8)),t,0.95,h0,h1)
    s.band(-11.2,2.0,-4.8,4.8,0,0.6,mat='accent',off=0.1)
    for u,v in ((-11.2,-4.8),(2.0,-4.8),(-11.2,4.8),(2.0,4.8)):
        s.box(u-0.15,u+0.15,v-0.15,v+0.15,0,6.2,mat='trim')
    s.steps(((-6.6,-5.3),(-2.6,-5.3)),0.5,w=2.2,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.2m/ridge 9.4m; no Overture height.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
