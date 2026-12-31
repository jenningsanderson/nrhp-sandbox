#!/usr/bin/env python3
"""Gate of the Hills (91001648), Bethel, Windsor County, VT.
Evidence: Gate of the Hills: eaves-front 2.5-story 3x3-bay main block + 1.5-story 3x2-bay east wing, wood-shingled, asphalt gable roofs, stone foundation (Section 7).
Evidence: Full-length recessed front porch square posts shingled apron, three gabled dormers front slope (central larger quadruple sash), second-story west balcony.
Evidence: Two rectangular brick chimneys north slope quarter points; shed/garage rear separate. Photos viewed.
Match: confident (named, point-in-footprint, score 115). Chosen c7d15b35-657d-497a-b18a-3a4a5f7871c4 score 115.0 dist 0.0m.
Footprint problem: footprint T-plan main+wing; porch/dormers modelled, flagged
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -64.1 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1 massing, stage-2 identity/openings,
stage-3 candidate judged HELD; stage-5 fix round applied
(pending independent re-judge, no self-score)."""
import sys
from pathlib import Path
REF="91001648"; NAME='Gate of the Hills'; GERS="c7d15b35-657d-497a-b18a-3a4a5f7871c4"
ANG=-64.1; EAVE=6.8; TOTAL=10.2
WALL=[0.62, 0.54, 0.46]; ROOF=[0.34, 0.33, 0.32]; ACCENT=[0.55, 0.3, 0.22]; TEXTURE="shingle"
ANCHOR=(-72.6302614, 43.820926725)
FOOTPRINTS=[
 {'gersId': 'c7d15b35-657d-497a-b18a-3a4a5f7871c4', 'version': 1, 'outline': [[-72.6304527, 43.8209417], [-72.630364, 43.8208088], [-72.6301824, 43.820872], [-72.6302136, 43.8209187], [-72.6301711, 43.8209335], [-72.6301982, 43.8209741], [-72.6302394, 43.8209597], [-72.6302698, 43.8210053], [-72.6304527, 43.8209417]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000320b4856592852c019b61c9e14e94540d9243fe2572852c06f22444310e94540f2a08fe8542852c0df196d5512e94540a55f6c6b552852c061962cdd13e9454099582ab9542852c06d58535914e94540e0bfd42a552852c0782ee7ad15e94540a4e9a2d7552852c0c06a1b3515e9454003aa2457562852c0ddaba0b316e94540320b4856592852c019b61c9e14e94540",-72.6302614,43.820926725)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # massing (footprint-rooted)
    s.walls(-8.2,8.2,-13.1,3.2,0,6.8)
    s.roof_gable(-8.2,8.2,-13.1,3.2,6.8,10.2,axis='u')
    s.walls(-2.5,2.5,3.2,6.9,0,4.6)
    s.roof_gable(-2.5,2.5,3.2,6.9,4.6,7.2,axis='v')
    # openings / identity features
    W(((-8.2,-13.1),(8.2,-13.1)),[0.167, 0.5, 0.833],1.05,1.0,3.2)
    W(((8.2,3.2),(-8.2,3.2)),[0.167, 0.5, 0.833],1.05,1.0,3.2)
    W(((-8.2,3.2),(-8.2,-13.1)),[0.167, 0.5, 0.833],1.05,1.0,3.2)
    W(((8.2,-13.1),(8.2,3.2)),[0.167, 0.5, 0.833],1.05,1.0,3.2)
    W(((-8.2,-13.1),(8.2,-13.1)),[0.167, 0.5, 0.833],1.05,4.2,6.4)
    W(((8.2,3.2),(-8.2,3.2)),[0.167, 0.5, 0.833],1.05,4.2,6.4)
    W(((-8.2,3.2),(-8.2,-13.1)),[0.167, 0.5, 0.833],1.05,4.2,6.4)
    W(((8.2,-13.1),(8.2,3.2)),[0.167, 0.5, 0.833],1.05,4.2,6.4)
    W(((-2.5,3.2),(2.5,3.2)),[0.167, 0.5, 0.833],1.05,1.0,2.9)
    W(((2.5,6.9),(-2.5,6.9)),[0.167, 0.5, 0.833],1.05,1.0,2.9)
    W(((-2.5,6.9),(-2.5,3.2)),[0.25, 0.75],1.05,1.0,2.9)
    W(((2.5,3.2),(2.5,6.9)),[0.25, 0.75],1.05,1.0,2.9)
    W(((-2.5,3.2),(2.5,3.2)),[0.167, 0.5, 0.833],1.05,3.6,4.4)
    W(((2.5,6.9),(-2.5,6.9)),[0.167, 0.5, 0.833],1.05,3.6,4.4)
    W(((-2.5,6.9),(-2.5,3.2)),[0.25, 0.75],1.05,3.6,4.4)
    W(((2.5,3.2),(2.5,6.9)),[0.25, 0.75],1.05,3.6,4.4)
    s.win(((-8.2,-13.1),(8.2,-13.1)),0.5,1.25,0.25,2.85,'door')
    s.box(-8.2,8.2,-15.0,-13.1,3.4,3.7,mat='roof')
    for u in (-7.5,-2.5,2.5,7.5): s.box(u-0.17,u+0.17,-14.97,-14.63,0,3.4,mat='trim')
    for u in (-5,0,5): s.dormer(u,-12.9,'S',6.9,w=2.5 if u==0 else 1.9,h=2.5,depth=2.1)
    for u in (-4.5,4.5): s.chimney(u,-5,9.6,11.4,w=0.8,mat='accent')
    # materials / refinement
    s.band(-8.2,8.2,-13.1,3.2,6.3,6.8,mat='trim',off=0.1)

    # stage-5 fix: steep roof, large dormers, porch apron, west balcony
    s.roof_gable(-8.2,8.2,-13.1,3.2,5.85,11.3,axis='u',over=0.34)
    for du in (-0.82,-0.28,0.28,0.82):
        s.win(((-1.25,-12.94),(1.25,-12.94)),0.5+du/2.5,0.42,7.25,9.15)
    s.box(-8.2,8.2,-15.08,-14.88,0,1.05,mat='wall')
    s.rail(((-8.0,-14.95),(8.0,-14.95)),1.05,1.85,n=24)
    s.box(-8.2,8.2,-15.0,-13.1,3.18,3.42,mat='trim')
    s.box(-10.1,-8.2,-10.5,-4.5,4.15,4.42,mat='trim')
    for v in (-10.2,-7.5,-4.8): s.column(-9.85,v,0,4.15,r=0.13)
    s.rail(((-10.0,-10.4),(-10.0,-4.6)),4.42,5.3,n=10)
    s.win(((-8.24,3.2),(-8.24,-13.1)),0.42,1.15,4.45,6.7,'door')
    s.band(-8.2,8.2,-13.1,3.2,0,0.65,mat='accent',off=0.1)
    s.band(-2.5,2.5,3.2,6.9,0,0.55,mat='accent',off=0.09)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.8m/ridge 10.2m; Overture height 12.8m over-read.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
