#!/usr/bin/env python3
"""Lampson School (01001363), New Haven, Addison County, VT.
Evidence: c.1868 Italianate 2-story wood school, tri-gabled ell: main block with cross gable projecting east, 12/12 slate gable roofs, clapboard, stone foundation (Sec.7).
Evidence: Round-topped 6/6 windows with hood moulding; doors flanking cross gable with windows above; gable-end windows.
Evidence: Mottled purple slate roof, two stepped brick chimneys at cross-gable intersection, 17ft rooftop belltower rebuilt 1997 with flared hip scalloped-slate roof.
Match: matched (score 34.2, 5.8m, T-plan footprint matches tri-gabled ell). Chosen b7d9f011-d692-47a5-9007-6551d0fc431f score 34.2 dist 5.8m.
Footprint problem: none; T footprint is main block + cross gable
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 80.3 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement (candidate)."""
import sys
from pathlib import Path
REF="01001363"; NAME='Lampson School'; GERS="b7d9f011-d692-47a5-9007-6551d0fc431f"
ANG=80.3; EAVE=6.8; TOTAL=15.4
WALL=[0.97, 0.97, 0.95]; ROOF=[0.46, 0.42, 0.49]; ACCENT=[0.32, 0.44, 0.52]; TEXTURE="clapboard"
ANCHOR=(-73.109417125, 44.09177115)
FOOTPRINTS=[
 {'gersId': 'b7d9f011-d692-47a5-9007-6551d0fc431f', 'version': 1, 'outline': [[-73.1093854, 44.0918335], [-73.1095083, 44.0918486], [-73.1095416, 44.0917083], [-73.1094213, 44.0916936], [-73.1094109, 44.0917372], [-73.1093486, 44.0917295], [-73.1093306, 44.0918056], [-73.1093903, 44.0918129], [-73.1093854, 44.0918335]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000090000003bea9e2b004752c0af963b33c10b4640ffc8192f024752c07997e6b1c10b46404c63c5ba024752c0c9a2fa18bd0b4640173f32c2004752c052a0aa9dbc0b4640dc549396004752c0cee9680bbe0b464042374591ff4652c00a4ad1cabd0b4640efdcc545ff4652c07acb3049c00b4640fa3f2c40004752c0eb6c6d86c00b46403bea9e2b004752c0af963b33c10b4640",-73.109417125,44.09177115)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # massing/footprint lock
    s.walls(-8.5,7.2,-1.1,8.6,0,6.8)
    s.roof_gable(-8.5,7.2,-1.1,8.6,6.8,10.4,axis='u')
    s.walls(-3.6,4.9,-6.2,-1.1,0,6.8)
    s.roof_gable(-3.6,4.9,-6.2,-1.1,6.8,10.0,axis='v')
    # identity/openings
    W(((-8.5,-1.1),(7.2,-1.1)),[0.125, 0.375, 0.625, 0.875],1.25,1.0,3.3,'arch')
    W(((7.2,8.6),(-8.5,8.6)),[0.125, 0.375, 0.625, 0.875],1.22,1.1,3.2,'rect')
    W(((-8.5,8.6),(-8.5,-1.1)),[0.25, 0.75],1.22,1.1,3.2,'rect')
    W(((7.2,-1.1),(7.2,8.6)),[0.25, 0.75],1.22,1.1,3.2,'rect')
    W(((-8.5,-1.1),(7.2,-1.1)),[0.125, 0.375, 0.625, 0.875],1.25,4.2,6.45,'arch')
    W(((7.2,8.6),(-8.5,8.6)),[0.125, 0.375, 0.625, 0.875],1.22,4.3,6.3,'arch')
    W(((-8.5,8.6),(-8.5,-1.1)),[0.25, 0.75],1.22,4.3,6.3,'arch')
    W(((7.2,-1.1),(7.2,8.6)),[0.25, 0.75],1.22,4.3,6.3,'arch')
    W(((-3.6,-6.2),(4.9,-6.2)),[0.25, 0.75],1.22,1.1,3.2,'rect')
    W(((4.9,-1.1),(-3.6,-1.1)),[0.25, 0.75],1.22,1.1,3.2,'rect')
    W(((-3.6,-1.1),(-3.6,-6.2)),[0.25, 0.75],1.22,1.1,3.2,'rect')
    W(((4.9,-6.2),(4.9,-1.1)),[0.25, 0.75],1.22,1.1,3.2,'rect')
    W(((-3.6,-6.2),(4.9,-6.2)),[0.25, 0.75],1.22,4.3,6.3,'arch')
    W(((4.9,-1.1),(-3.6,-1.1)),[0.25, 0.75],1.22,4.3,6.3,'arch')
    W(((-3.6,-1.1),(-3.6,-6.2)),[0.25, 0.75],1.22,4.3,6.3,'arch')
    W(((4.9,-6.2),(4.9,-1.1)),[0.25, 0.75],1.22,4.3,6.3,'arch')
    s.win(((-8.5,-1.1),(7.2,-1.1)),0.5,1.35,0.2,2.9,'door')
    s.box(-0.5,1.8,-2.5,-0.2,9.9,12.1,mat='wall')
    for seg in [((-0.5,-2.5),(1.8,-2.5)),((1.8,-0.2),(-0.5,-0.2)),((-0.5,-0.2),(-0.5,-2.5)),((1.8,-2.5),(1.8,-0.2))]: s.win(seg,0.5,1.05,10.35,11.8,'arch')
    s.pyramid(0.65,-1.35,1.95,1.95,12.1,13.1,mat='roof'); s.pyramid(0.65,-1.35,1.25,1.25,13.1,15.0,mat='roof'); s.cone(0.65,-1.35,0.16,15.0,15.4,mat='accent',seg=8)
    for u in (-2.8,4.1): s.win(((-8.5,-1.1),(7.2,-1.1)),(u+8.5)/15.7,1.15,0.25,2.9,'door')
    # materials/refinement + stage-5 fix round (judge-addison-a HELD)
    for v in (2.2,5.2): s.chimney(0.65,v,9.2,11.4,w=0.62,mat='wall')
    s.band(-8.5,7.2,-1.1,8.6,6.35,6.8,mat='trim',off=0.11); s.band(-8.5,7.2,-1.1,8.6,0,0.6,mat='trim',off=0.07)
    for u in (-2.8,4.1): s.box(u-0.85,u+0.85,-1.35,-1.05,2.95,3.25,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.8m/ridge 10.4m/belltower 15.6m; Overture height 13.9m.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
