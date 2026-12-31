#!/usr/bin/env python3
"""Addison Town Hall (100007574), Addison, Addison County, VT.
Evidence: 1872 Addison Town Hall and School, 2-story town meeting hall/school grades 1-9 next to Baptist Church at Routes 17/22A (substitute).
Evidence: Historic Government Buildings MPS: peaked lintelboards, wooden cornice brackets, wall pilasters, entablature with modillion/dentils, keystoned arched windows.
Evidence: Footprint 16.6x11.2m named Addison Town Hall; clapboard gable form inferred from MPS type and footprint, flagged.
Match: confident (point-in-footprint, named Addison Town Hall, score 115). Chosen 8534a6c1-913f-4a3b-a8c9-fc4b529f0f73 score 115.0 dist 0.0m.
Footprint problem: none for footprint; nomination not digitized, form from MPS substitute
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -4.2 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement (candidate)."""
import sys
from pathlib import Path
REF="100007574"; NAME='Addison Town Hall'; GERS="8534a6c1-913f-4a3b-a8c9-fc4b529f0f73"
ANG=-4.2; EAVE=7.0; TOTAL=11.9
WALL=[0.97, 0.97, 0.95]; ROOF=[0.38, 0.38, 0.39]; ACCENT=[0.32, 0.44, 0.52]; TEXTURE="clapboard"
ANCHOR=(-73.30279469999999, 44.08887015)
FOOTPRINTS=[
 {'gersId': '8534a6c1-913f-4a3b-a8c9-fc4b529f0f73', 'version': 2, 'outline': [[-73.302686, 44.0889148], [-73.3028931, 44.0889258], [-73.3029034, 44.0888255], [-73.3026963, 44.0888145], [-73.302686, 44.0889148]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000040bd19355f5352c0b010678f610b4640c8abbd99625352c0a462adeb610b46403936f1c4625352c082c64ca25e0b4640b1474d605f5352c08e7406465e0b464040bd19355f5352c0b010678f610b4640",-73.30279469999999,44.08887015)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # massing/footprint lock
    s.walls(-8.3,8.3,-5.6,5.6,0,7.0)
    s.roof_gable(-8.3,8.3,-5.6,5.6,7.0,10.2,axis='u')
    # identity/openings
    W(((-8.3,-5.6),(8.3,-5.6)),[0.125, 0.375, 0.625, 0.875],1.30,1.0,3.4,'arch')
    W(((8.3,5.6),(-8.3,5.6)),[0.125, 0.375, 0.625, 0.875],1.22,1.1,3.3,'arch')
    W(((-8.3,5.6),(-8.3,-5.6)),[0.167, 0.5, 0.833],1.22,1.1,3.3,'arch')
    W(((8.3,-5.6),(8.3,5.6)),[0.167, 0.5, 0.833],1.22,1.1,3.3,'arch')
    W(((-8.3,-5.6),(8.3,-5.6)),[0.125, 0.375, 0.625, 0.875],1.30,4.35,6.7,'arch')
    W(((8.3,5.6),(-8.3,5.6)),[0.125, 0.375, 0.625, 0.875],1.22,4.4,6.6,'arch')
    W(((-8.3,5.6),(-8.3,-5.6)),[0.167, 0.5, 0.833],1.22,4.4,6.6,'arch')
    W(((8.3,-5.6),(8.3,5.6)),[0.167, 0.5, 0.833],1.22,4.4,6.6,'arch')
    s.win(((8.3,-5.6),(8.3,5.6)),0.5,1.35,0.2,2.9,'door')
    s.box(6.1,7.7,-1.1,1.1,9.9,11.0,mat='wall'); s.pyramid(6.9,0,1.05,1.05,11.0,11.9,mat='roof')
    s.brackets(((8.3,-5.6),(8.3,5.6)),6.85,n=12); s.brackets(((-8.3,-5.6),(8.3,-5.6)),6.85,n=18); s.brackets(((-8.3,5.6),(8.3,5.6)),6.85,n=18)
    # materials/refinement + stage-5 fix round (judge-addison-a HELD)
    s.band(-8.3,8.3,-5.6,5.6,6.45,7.0,mat='trim',off=0.17); s.band(-8.3,8.3,-5.6,5.6,0,0.55,mat='trim',off=0.07)
    s.steps(((8.3,-5.6),(8.3,5.6)),0.5,w=2.2,top=0.5,n=2)
    for u in (-8.1,-4.15,0,4.15,8.1):
        s.box(u-0.26,u+0.26,-5.85,-5.5,0,6.5,mat='trim'); s.box(u-0.26,u+0.26,5.5,5.85,0,6.5,mat='trim')
    for u in (-6.2,-2.1,2.1,6.2): s.pyramid(u,-5.72,0.85,0.16,3.42,3.78,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.0m/ridge 10.2m/cupola 12.6m from 2 stories; Overture height 14.7m ML over-read.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
