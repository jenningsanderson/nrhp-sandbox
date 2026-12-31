#!/usr/bin/env python3
"""Beaver Meadow School (13000374), Norwich, Windsor County, VT.
Evidence: Colonial Revival school, 3x5-bay gable-front main block, one-story shed addition across west side + smaller rear shed, stone/concrete foundations (Section 7).
Evidence: Wood belfry: square clapboarded base, open section, low hipped asphalt roof; plain trim/frieze, metal roof, weatherboard.
Evidence: Rear elevation two large 6/6 school windows flanking central exterior brick chimney bisecting gable peak. Photos in Text PDF viewed.
Match: confident (named, 3.3m, score 61.7). Chosen 3200df7c-910e-4d73-bfda-4b5cb4837356 score 61.7 dist 3.3m.
Footprint problem: none major: L-plan footprint matches main+shed
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 69.3 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement (candidate),
stage-5 fix round (judge HELD; pending re-judge)."""
import sys
from pathlib import Path
REF="13000374"; NAME='Beaver Meadow School'; GERS="3200df7c-910e-4d73-bfda-4b5cb4837356"
ANG=69.3; EAVE=3.6; TOTAL=6.4
WALL=[0.92, 0.9, 0.85]; ROOF=[0.45, 0.47, 0.46]; ACCENT=[0.16, 0.2, 0.24]; TEXTURE="clapboard"
ANCHOR=(-72.3715499, 43.76457775714285)
FOOTPRINTS=[
 {'gersId': '3200df7c-910e-4d73-bfda-4b5cb4837356', 'version': 1, 'outline': [[-72.3715205, 43.7646428], [-72.3715733, 43.7646571], [-72.3716384, 43.7645319], [-72.3715805, 43.7645162], [-72.3715218, 43.7645003], [-72.3714755, 43.7645893], [-72.3715393, 43.7646067], [-72.3715205, 43.7646428]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000008000000ca52ebfdc61752c0998fb5d0dfe1454046e460dbc71752c0bd93aa48e0e14540047c6decc81752c0d79f692edce1454034d593f9c71752c09021b6aadbe1454011305f03c71752c01f245525dbe14540faf02c41c61752c08e2feb0fdee1454070abc54cc71752c0b866e1a1dee14540ca52ebfdc61752c0998fb5d0dfe14540",-72.3715499,43.76457775714285)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # stage-1 massing/footprint lock
    s.walls(-7.3,7.6,-0.1,4.9,0,3.6)
    s.roof_gable(-7.3,7.6,-0.1,4.9,3.6,6.4,axis='u')
    s.walls(-7.2,3.3,-5.1,-0.1,0,2.8)
    s.roof_shed_v(-7.2,3.3,-5.1,-0.1,2.65,3.55)
    # stage-2 identity/openings
    W(((-7.3,-0.1),(7.6,-0.1)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,1.1,3.2)
    W(((7.6,4.9),(-7.3,4.9)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,1.1,3.2)
    W(((-7.3,4.9),(-7.3,-0.1)),[0.167, 0.5, 0.833],1.05,1.1,3.2)
    W(((7.6,-0.1),(7.6,4.9)),[0.167, 0.5, 0.833],1.05,1.1,3.2)
    W(((-7.2,-5.1),(3.3,-5.1)),[0.125, 0.375, 0.625, 0.875],1.05,1.0,2.6)
    W(((3.3,-0.1),(-7.2,-0.1)),[0.125, 0.375, 0.625, 0.875],1.05,1.0,2.6)
    W(((-7.2,-0.1),(-7.2,-5.1)),[0.25, 0.75],1.05,1.0,2.6)
    W(((3.3,-5.1),(3.3,-0.1)),[0.25, 0.75],1.05,1.0,2.6)
    s.win(((7.6,-0.1),(7.6,4.9)),0.5,1.25,0.25,2.85,'door')
    s.box(5.6,7.6,1.4,3.4,6.0,6.55,mat='wall')
    # stage-3 materials/refinement
    s.band(-7.3,7.6,-0.1,4.9,3.2,3.6,mat='trim',off=0.07)
    def tri(mat,a,b,c):  # pediment/gable triangle in u/v/h coords
        s.B.g.triangle(mat,P(T(a[0],a[1]),a[2]),P(T(b[0],b[1]),b[2]),P(T(c[0],c[1]),c[2]))
    # stage-5: open belfry section; rear windows + exterior chimney; shed roof
    for u in (5.8,7.4):
        for v in (1.6,3.2): s.column(u,v,6.55,7.95,r=0.12)
    for seg in (((5.6,1.4),(7.6,1.4)),((5.6,3.4),(7.6,3.4)),
                ((5.6,1.4),(5.6,3.4)),((7.6,1.4),(7.6,3.4))):
        s.win(seg,0.5,0.95,6.7,7.85,'arch')  # open section
    s.pyramid(6.6,2.4,1.35,1.35,7.95,9.1,mat='roof')  # low hipped cap
    s.box(-8.1,-7.15,1.95,2.85,0,7.5,mat='roof')  # exterior brick chimney, gable centre
    s.box(-8.25,-7.0,1.8,3.0,7.35,7.65,mat='trim')
    for t in (0.2,0.8):  # large 6/6 rear windows flanking chimney
        s.win(((-7.3,4.9),(-7.3,-0.1)),t,1.35,1.0,3.3)
    s.band(-7.2,3.3,-5.1,-0.1,2.45,2.7,mat='trim',off=0.07)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 3.6m/ridge 6.4m, belfry 8.8m; Overture height 6.7m.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
