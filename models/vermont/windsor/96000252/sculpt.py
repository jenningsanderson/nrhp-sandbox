#!/usr/bin/env python3
"""Reading Town Hall (96000252), Reading, Windsor County, VT.
Evidence: 1911 Colonial Revival town hall, large shingled barn-like 2.5-story 3x7-bay rectangular c.80x48ft, gambrel bellcast roof gable front east (Section 7).
Evidence: East main entrance double doors double pilasters full entablature gold lettering above; shingle first two stories staggered, half-story random pattern flared overhang.
Evidence: Single gable-end windows center east/west half story. Photos viewed.
Match: confident (named, 8.5m, score 56.5); footprint 23.4x14.8m matches 80x48ft. Chosen e023b83f-3aa1-4eb3-9339-daeebd173fc4 score 56.5 dist 8.5m.
Footprint problem: gambrel approximated gable + flared band, flagged
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -3.5 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1 massing, stage-2 identity/openings,
stage-3 candidate judged HELD; stage-5 fix round applied
(pending independent re-judge, no self-score)."""
import sys
from pathlib import Path
REF="96000252"; NAME='Reading Town Hall'; GERS="e023b83f-3aa1-4eb3-9339-daeebd173fc4"
ANG=-3.5; EAVE=7.4; TOTAL=11.4
WALL=[0.62, 0.54, 0.46]; ROOF=[0.34, 0.33, 0.32]; ACCENT=[0.2, 0.24, 0.28]; TEXTURE="shingle"
ANCHOR=(-72.53746447500001, 43.4556296)
FOOTPRINTS=[
 {'gersId': 'e023b83f-3aa1-4eb3-9339-daeebd173fc4', 'version': 2, 'outline': [[-72.5373146, 43.4556896], [-72.5376031, 43.4557025], [-72.5376143, 43.4555696], [-72.5373259, 43.4555567], [-72.5373146, 43.4556896]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000074aac65c632252c04c906c0954ba45409b2ed516682252c04c1aa37554ba45402a17cf45682252c0a186ca1a50ba4540cdf22b8c632252c0a2fc93ae4fba454074aac65c632252c04c906c0954ba4540",-72.53746447500001,43.4556296)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # massing (footprint-rooted)
    s.walls(-11.7,11.7,-7.4,7.4,0,7.4)
    s.roof_gable(-11.7,11.7,-7.4,7.4,7.4,11.4,axis='u')
    # openings / identity features
    W(((-11.7,-7.4),(11.7,-7.4)),[0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929],1.05,1.0,3.6)
    W(((11.7,7.4),(-11.7,7.4)),[0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929],1.05,1.0,3.6)
    W(((-11.7,7.4),(-11.7,-7.4)),[0.167, 0.5, 0.833],1.05,1.0,3.6)
    W(((11.7,-7.4),(11.7,7.4)),[0.167, 0.5, 0.833],1.05,1.0,3.6)
    W(((-11.7,-7.4),(11.7,-7.4)),[0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929],1.05,4.8,7.0)
    W(((11.7,7.4),(-11.7,7.4)),[0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929],1.05,4.8,7.0)
    W(((-11.7,7.4),(-11.7,-7.4)),[0.167, 0.5, 0.833],1.05,4.8,7.0)
    W(((11.7,-7.4),(11.7,7.4)),[0.167, 0.5, 0.833],1.05,4.8,7.0)
    s.win(((11.7,-7.4),(11.7,7.4)),0.5,1.25,0.25,2.85,'door')
    s.win(((11.7,-7.4),(11.7,7.4)),0.5,2.0,0.3,4.4,'door')
    s.win(((11.7,-7.4),(11.7,7.4)),0.5,1.2,8.2,10.0)
    # materials / refinement
    s.band(-11.7,11.7,-7.4,7.4,7.0,7.6,mat='trim',off=0.12)

    # stage-5 fix: gambrel bellcast, flared half-story, east entablature
    s.band(-11.7,11.7,-7.4,7.4,6.55,7.55,mat='wall',off=0.3)
    s.roof_gable(-11.7,11.7,-7.4,7.4,7.35,9.75,axis='u',over=0.32)
    s.roof_gable(-11.7,11.7,-4.35,4.35,9.75,11.45,axis='u',over=0.2)
    for v in (-5.0,-2.5,0.0,2.5,5.0):
        s.box(11.68,11.94,v-0.17,v+0.17,0,4.55,mat='trim')
    s.box(11.66,12.02,-3.1,3.1,4.55,5.15,mat='trim')
    s.box(11.7,11.9,-2.7,2.7,5.15,5.72,mat='accent')
    for i in range(7):
        s.box(11.88,11.98,-2.25+i*0.72,-1.85+i*0.72,5.3,5.58,mat='trim')
    s.win(((11.74,-7.4),(11.74,7.4)),0.5,2.1,0.25,4.45,'door')
    s.win(((-11.74,7.4),(-11.74,-7.4)),0.5,1.15,8.1,9.9)
    for h in (1.6,3.1,4.6):
        s.band(-11.7,11.7,-7.4,7.4,h,h+0.16,mat='trim',off=0.07)
    s.steps(((11.95,-2.4),(11.95,2.4)),0.5,w=3.2,top=0.55,n=4)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.4m/gambrel top 11.4m; Overture height 6.0m under-read.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
