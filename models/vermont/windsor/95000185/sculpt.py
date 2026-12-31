#!/usr/bin/env python3
"""Beaver Meadow Union Chapel (95000185), Norwich, Windsor County, VT.
Evidence: 1915 1.5-story frame chapel, gable-end orientation, steeply pitched roof, truncated bell tower, free of stylistic trim (Section 7).
Evidence: Short open bell tower straddles ridge above entry; brick chimney east elevation Latin-cross brick pattern.
Evidence: No lancet windows/pilasters/portico. Photos viewed.
Match: confident (named, 8.3m, score 56.7). Chosen 0f10865c-c73a-4370-86f6-d7bb2dfdd6b7 score 56.7 dist 8.3m.
Footprint problem: footprint step modelled as single block; tower at ridge front, flagged
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -39.7 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1 massing, stage-2 identity/openings,
stage-3 candidate judged HELD; stage-5 fix round applied
(pending independent re-judge, no self-score)."""
import sys
from pathlib import Path
REF="95000185"; NAME='Beaver Meadow Union Chapel'; GERS="0f10865c-c73a-4370-86f6-d7bb2dfdd6b7"
ANG=-39.7; EAVE=4.4; TOTAL=8.0
WALL=[0.92, 0.9, 0.85]; ROOF=[0.34, 0.33, 0.32]; ACCENT=[0.55, 0.3, 0.22]; TEXTURE="clapboard"
ANCHOR=(-72.37384551666666, 43.764432633333335)
FOOTPRINTS=[
 {'gersId': '0f10865c-c73a-4370-86f6-d7bb2dfdd6b7', 'version': 1, 'outline': [[-72.3739108, 43.764397], [-72.3738254, 43.7643454], [-72.3737306, 43.7644273], [-72.373859, 43.7645048], [-72.3738951, 43.7644736], [-72.3738522, 43.7644477], [-72.3739108, 43.764397]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000c2679027ee1752c08c14cac2d7e1454081da5ec1ec1752c08decef11d6e14540ed20c033eb1752c0b5d5f6c0d8e145402d944c4eed1752c048d1144bdbe145409ea8b6e5ed1752c0e4535b45dae145406922c731ed1752c04f80176cd9e14540c2679027ee1752c08c14cac2d7e14540",-72.37384551666666,43.764432633333335)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # massing (footprint-rooted)
    s.walls(-6.0,7.5,-6.4,5.4,0,4.4)
    s.roof_gable(-6.0,7.5,-6.4,5.4,4.4,8.0,axis='u')
    # openings / identity features
    W(((-6.0,-6.4),(7.5,-6.4)),[0.167, 0.5, 0.833],1.05,1.2,3.9)
    W(((7.5,5.4),(-6.0,5.4)),[0.167, 0.5, 0.833],1.05,1.2,3.9)
    W(((-6.0,5.4),(-6.0,-6.4)),[0.125, 0.375, 0.625, 0.875],1.05,1.2,3.9)
    W(((7.5,-6.4),(7.5,5.4)),[0.125, 0.375, 0.625, 0.875],1.05,1.2,3.9)
    s.win(((7.5,-6.4),(7.5,5.4)),0.5,1.25,0.25,2.85,'door')
    s.box(7.35,8.15,3.1,4.1,0,8.4,mat='accent'); s.box(7.22,8.28,2.97,4.23,8.1,8.5,mat='trim')
    # materials / refinement
    s.band(-6.0,7.5,-6.4,5.4,4.0,4.4,mat='trim',off=0.08)

    # stage-5 fix: rear wing, open bell tower, east chimney, tall sash
    s.walls(-9.4,-6.0,-3.2,3.2,0,3.4,mat='trim')
    s.roof_gable(-9.4,-6.0,-3.2,3.2,3.4,5.5,axis='u',gable='trim')
    for t in (0.3,0.7):
        s.win(((-9.4,-3.22),(-6.0,-3.22)),t,0.9,1.0,2.8)
        s.win(((-6.0,3.22),(-9.4,3.22)),t,0.9,1.0,2.8)
    s.win(((-9.42,-3.2),(-9.42,3.2)),0.5,1.0,0.2,2.6,'door')
    for du in (-0.95,0.95):
        for dv in (-0.95,0.95):
            s.box(6.5+du-0.13,6.5+du+0.13,dv-0.13,dv+0.13,7.3,9.7,mat='trim')
    for i in range(5):
        h=7.75+i*0.38
        s.box(5.55,7.45,-1.08,-0.92,h,h+0.16,mat='accent')
        s.box(5.55,7.45,0.92,1.08,h,h+0.16,mat='accent')
        s.box(5.42,5.58,-0.95,0.95,h,h+0.16,mat='accent')
        s.box(7.42,7.58,-0.95,0.95,h,h+0.16,mat='accent')
    s.box(5.35,7.65,-1.25,1.25,9.7,10.0,mat='trim')
    s.pyramid(6.5,0,1.35,1.35,10.0,11.7,mat='roof')
    s.cone(6.5,0,0.16,11.7,12.7,mat='accent',seg=8)
    s.box(8.12,8.24,3.48,3.72,4.6,7.4,mat='trim')
    s.box(8.12,8.24,3.15,4.05,6.35,6.62,mat='trim')
    for t in (0.25,0.42,0.58,0.75):
        s.win(((-6.0,-6.42),(7.5,-6.42)),t,0.88,1.15,4.0)
        s.win(((7.5,5.42),(-6.0,5.42)),t,0.88,1.15,4.0)
    s.win(((7.52,-6.4),(7.52,5.4)),0.5,1.7,0.2,3.3,'door')
    s.win(((7.54,-6.4),(7.54,5.4)),0.5,0.95,5.6,6.9,'disc')
    s.steps(((7.75,-1.8),(7.75,1.8)),0.5,w=2.6,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.4m/ridge 8.0m, tower 11.0m; Overture height 8.9m.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
