#!/usr/bin/env python3
"""Brooksville Advent Church (02001380), New Haven, Addison County, VT.
Evidence: 1857 Brooksville Advent Church 40x28ft, 1-story 1x3-bay gable-front Greek Revival, white clapboard, asphalt roof, marble/limestone slab foundation (Sec.7).
Evidence: East front 8ft six-panel door with pilasters/full entablature/transom; north three and south two 7ft 6/6 windows with peaked lintels; rear solid wall.
Evidence: Two-tier belfry over entrance: flush-board base, louvered second tier with corner pilasters, entablature, slightly hipped roof, no bell. Photos PDF not digitized; Sec.7 primary.
Match: confident (point-in-footprint, score 90). Chosen bd9f7541-0494-4257-b7dd-6ceb4f494ce6 score 90.0 dist 0.0m.
Footprint problem: none
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 6.5 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement (candidate)."""
import sys
from pathlib import Path
REF="02001380"; NAME='Brooksville Advent Church'; GERS="bd9f7541-0494-4257-b7dd-6ceb4f494ce6"
ANG=6.5; EAVE=4.9; TOTAL=12.2
WALL=[0.97, 0.97, 0.95]; ROOF=[0.38, 0.38, 0.39]; ACCENT=[0.32, 0.44, 0.52]; TEXTURE="clapboard"
ANCHOR=(-73.1726145, 44.06469025)
FOOTPRINTS=[
 {'gersId': 'bd9f7541-0494-4257-b7dd-6ceb4f494ce6', 'version': 4, 'outline': [[-73.172523, 44.064654], [-73.172536, 44.06474], [-73.172706, 44.064726], [-73.172693, 44.064641], [-73.172523, 44.064654]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000b3b3e89d0a4b52c01dc70f95460846407d586fd40a4b52c01c5f7b6649084640ac74779d0d4b52c0b7990af148084640e1cff0660d4b52c0897d022846084640b3b3e89d0a4b52c01dc70f9546084640",-73.1726145,44.06469025)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # massing/footprint lock
    s.walls(-6.9,6.9,-4.8,4.8,0,4.9)
    s.roof_gable(-6.9,6.9,-4.8,4.8,4.9,7.9,axis='u')
    # identity/openings
    W(((-6.9,-4.8),(6.9,-4.8)),[0.167, 0.5, 0.833],1.25,0.95,4.55,'rect')
    W(((6.9,4.8),(-6.9,4.8)),[0.25, 0.75],1.25,0.95,4.55,'rect')
    s.win(((6.9,-4.8),(6.9,4.8)),0.5,1.55,0.15,2.55,'door')
    s.box(5.4,6.9,-1.2,1.2,7.4,9.4,mat='wall'); s.box(5.6,6.8,-1.0,1.0,9.4,11.1,mat='wall')
    for seg in [((6.8,-1.0),(6.8,1.0)),((5.6,1.0),(5.6,-1.0)),((5.6,-1.0),(6.8,-1.0)),((6.8,1.0),(5.6,1.0))]: s.win(seg,0.5,0.95,9.7,10.85,'arch')
    s.band(5.5,6.9,-1.1,1.1,10.9,11.2,mat='trim',off=0.10); s.pyramid(6.2,0,1.05,1.05,11.2,12.2,mat='roof')
    for v in (-4.8,4.8):
        for u in (-6.9,6.9): s.box(u-0.22,u+0.22,v-0.22,v+0.22,0,4.9,mat='trim')
    # materials/refinement + stage-5 fix round (judge-addison-a HELD)
    s.band(-6.9,6.9,-4.8,4.8,4.5,4.9,mat='trim',off=0.12); s.band(-6.9,6.9,-4.8,4.8,0,0.45,mat='trim',off=0.06)
    s.steps(((6.9,-4.8),(6.9,4.8)),0.5,w=1.8,top=0.35,n=1)
    for u in (-4.6,0,4.6): s.pyramid(u,-4.9,0.8,0.14,4.55,4.85,mat='trim')
    for u in (-3.45,3.45): s.pyramid(u,4.9,0.8,0.14,4.55,4.85,mat='trim')
    for v in (-1.25,1.25): s.box(6.85,7.15,v-0.2,v+0.2,0,3.5,mat='trim')
    s.box(6.85,7.2,-1.6,1.6,3.5,3.9,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.9m/ridge 7.9m/belfry 11.4m from photos/Sec.7; Overture height null.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
