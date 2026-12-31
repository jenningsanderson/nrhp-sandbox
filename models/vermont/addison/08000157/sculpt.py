#!/usr/bin/env python3
"""Bottum Farm (08000157), New Haven, Addison County, VT.
Evidence: Bottum farmhouse: 2.5-story 3x4-bay gable-front Greek Revival, returns, corner pilasters, wide divided cornice, asphalt roof, mortared stone foundation, narrow clapboard (Sec.7).
Evidence: Central gable-end entrance and south entrance, both hipped entry porches; 6/6 sash with moulded crowns and louvered shutters; exterior brick chimney north eave wall.
Evidence: 1.5-story wing and ell attached west/north, plus six outbuildings (smithy, carriage/dairy barns, granary, garage, well house) are separate footprints, not modelled.
Match: reassigned within NRHP polygon: chosen 2de08f99 14.6x10m h9.4 is farmhouse main block; larger 6ddc64b5 is dairy barn, smaller are outbuildings. Chosen 2de08f99-17bf-4c9e-9658-b5cc6cbebc5c score 30.0 dist 187.4m.
Footprint problem: complex farm: main farmhouse only; wing/ell/outbuildings separate footprints not modelled
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -84.0 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement (candidate)."""
import sys
from pathlib import Path
REF="08000157"; NAME='Bottum Farm'; GERS="2de08f99-17bf-4c9e-9658-b5cc6cbebc5c"
ANG=-84.0; EAVE=6.5; TOTAL=10.2
WALL=[0.97, 0.97, 0.95]; ROOF=[0.38, 0.38, 0.39]; ACCENT=[0.28, 0.50, 0.38]; TEXTURE="clapboard"
ANCHOR=(-73.15833065000001, 44.1445579)
FOOTPRINTS=[
 {'gersId': '2de08f99-17bf-4c9e-9658-b5cc6cbebc5c', 'version': 1, 'outline': [[-73.1583834, 44.1444879], [-73.1582594, 44.1444969], [-73.1582774, 44.1446279], [-73.1584024, 44.1446189], [-73.1583834, 44.1444879]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000adce20f4224a52c078955a947e12464037d208ec204a52c0cbefd9df7e1246408a2c8837214a52c06a4bc22a83124640e8e6d143234a52c016f142df82124640adce20f4224a52c078955a947e124640",-73.15833065000001,44.1445579)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # massing/footprint lock
    s.walls(-7.3,7.3,-5.0,5.0,0,6.5)
    s.roof_gable(-7.3,7.3,-5.0,5.0,6.5,9.6,axis='u')
    # identity/openings
    W(((-7.3,-5.0),(7.3,-5.0)),[0.125, 0.375, 0.625, 0.875],1.22,1.1,3.1,'rect')
    W(((7.3,5.0),(-7.3,5.0)),[0.125, 0.375, 0.625, 0.875],1.22,1.1,3.1,'rect')
    W(((-7.3,5.0),(-7.3,-5.0)),[0.167, 0.5, 0.833],1.22,1.1,3.1,'rect')
    W(((7.3,-5.0),(7.3,5.0)),[0.167, 0.5, 0.833],1.22,1.1,3.1,'rect')
    W(((-7.3,-5.0),(7.3,-5.0)),[0.125, 0.375, 0.625, 0.875],1.22,4.2,6.0,'rect')
    W(((7.3,5.0),(-7.3,5.0)),[0.125, 0.375, 0.625, 0.875],1.22,4.2,6.0,'rect')
    W(((-7.3,5.0),(-7.3,-5.0)),[0.167, 0.5, 0.833],1.22,4.2,6.0,'rect')
    W(((7.3,-5.0),(7.3,5.0)),[0.167, 0.5, 0.833],1.22,4.2,6.0,'rect')
    s.win(((7.3,-5.0),(7.3,5.0)),0.5,1.35,0.2,2.9,'door')
    s.box(7.3,8.8,-1.5,1.5,0,0.25,mat='trim'); s.pyramid(8.05,0,1.65,1.65,3.05,4.0,mat='roof')
    for v in (-1.25,1.25): s.column(8.65,v,0,3.05,r=0.19)
    s.win(((7.3,-5.0),(7.3,5.0)),0.5,0.8,7.2,8.2)
    # materials/refinement + stage-5 fix round (judge-addison-a HELD)
    s.chimney(0,5.35,0,10.2,w=0.75,mat='wall')
    s.band(-7.3,7.3,-5.0,5.0,5.95,6.5,mat='trim',off=0.16); s.band(-7.3,7.3,-5.0,5.0,0,0.55,mat='trim',off=0.07)
    s.win(((-7.3,-5.0),(7.3,-5.0)),0.375,1.3,0.15,2.9,'door'); s.pyramid(-1.8,-5.75,1.5,1.0,3.0,3.85,mat='roof')
    for u in (-3.0,-0.6): s.column(u,-6.35,0,3.0,r=0.17)
    for v in (-4.8,4.8):
        for u in (-7.1,7.1): s.box(u-0.3,u+0.3,v-0.3,v+0.3,0,6.5,mat='trim')
    for u in (-5.5,-1.8,1.8,5.5): s.box(u-0.8,u+0.8,-5.22,-5.0,3.12,3.34,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.5m/ridge 9.6m from 2.5 stories; Overture height 9.4m.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
