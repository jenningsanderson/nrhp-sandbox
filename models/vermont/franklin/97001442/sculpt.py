#!/usr/bin/env python3
"""Kemp--Shepard House (97001442), Georgia, Franklin County, VT.
Evidence: c.1830 Greek Revival brick sidehall farmhouse, 1.5-story 3x3-bay main block, 3x1-bay east ell and older clapboard rear wing (Section 7).
Evidence: Red brick veneer, black glazed brick cornice/diamond, standing-seam roofs, central chimneys each section.
Evidence: Sidehall entry with sidelights/pilasters, 12/12 and 8/8 windows, ell porch; photos confirm brick house/ell/porch.
Match: reassigned from full Overture extract at corrected coordinates; NRHP point displaced. Chosen d9768479-3e7b-42c6-9f3e-7bcd4ff80948 score 0.0 dist 189.9m.
Footprint problem: merged house/ell/wing footprint; three masses modelled, colours of wing simplified to brick palette
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 80.7 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1 massing, stage-2 identity/openings, stage-3 materials/refinement
(judged HELD, stage-4 gate), stage-5 fix of the judge's largest discrepancy
(candidate; awaiting independent re-judge, no self-score)."""
import sys
from pathlib import Path
REF="97001442"; NAME='Kemp--Shepard House'; GERS="d9768479-3e7b-42c6-9f3e-7bcd4ff80948"
ANG=80.7; EAVE=5.2; TOTAL=9.35
WALL=[0.54, 0.28, 0.21]; ROOF=[0.58, 0.6, 0.62]; ACCENT=[0.14, 0.17, 0.2]; TEXTURE="brick"
ANCHOR=(-73.09168155833333, 44.683324391666666)
FOOTPRINTS=[
 {'gersId': 'd9768479-3e7b-42c6-9f3e-7bcd4ff80948', 'version': 2, 'outline': [[-73.0916151, 44.6834198], [-73.091712, 44.6834321], [-73.0917229, 44.6833885], [-73.0917609, 44.6833911], [-73.0917703, 44.6833501], [-73.0917375, 44.6833463], [-73.0917629, 44.6832353], [-73.0916569, 44.683223], [-73.0916513, 44.6832475], [-73.0915823, 44.6832396], [-73.0915672, 44.6833055], [-73.0916394, 44.6833139], [-73.0916151, 44.6834198]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d00000077949405dd4552c02d38cd4c7a574640a629029cde4552c0af44fbb37a574640d5f2b9c9de4552c033fb3c46795746404c231c69df4552c051700c5c795746409f4f8990df4552c0f29b1d04785746404694f606df4552c0da2b3de4775746401d9f7f71df4552c0837c1a4174574640fafce6b4dd4552c00070ecd973574640b2086a9ddd4552c071c971a7745746401ed9017cdc4552c083aa2c6574574640b958ac3cdc4552c0a6d6fb8d765746409b81806bdd4552c07cb372d47657464077949405dd4552c02d38cd4c7a574640",-73.09168155833333,44.683324391666666)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect",mat="accent"):
        for t in ts: s.win(seg,t,w,h0,h1,kind,mat=mat)
    def P(seg,t,w,h0,h1,mat="trim",off=0.1):
        s.B.poly(s.T(*seg[0]),s.T(*seg[1]),t,w,[(-.5,h0),(.5,h0),(.5,h1),(-.5,h1)],mat,off)
    # stage-5: sidehall entry, black-glazed diamond/cornice, clapboard rear wing
    s.walls(-10.8,6.5,-3.7,4.8,0,5.2,mat="wall"); s.roof_gable(-10.8,6.5,-3.7,4.8,5.2,8.2,axis="u",over=0.4)
    s.walls(6.5,11.4,-3.5,7.4,0,4.4,mat="wall"); s.roof_gable(6.5,11.4,-3.5,7.4,4.4,7.0,axis="v",over=0.35)
    s.walls(-8.0,-0.6,-9.3,-3.7,0,4.8,mat="trim"); s.roof_gable(-8.0,-0.6,-9.3,-3.7,4.8,7.6,axis="u",over=0.35)  # clapboard rear wing
    front=((-10.8,-3.7),(6.5,-3.7)); rear=((6.5,4.8),(-10.8,4.8))
    W(front,[0.16,0.42,0.68],1.1,1.0,3.25); W(front,[0.16,0.42,0.68,0.9],1.05,3.95,5.05)
    W(rear,[0.16,0.42,0.68,0.9],1.1,1.0,3.25); W(rear,[0.16,0.42,0.68,0.9],1.05,3.95,5.05)
    W(((-10.8,4.8),(-10.8,-3.7)),[0.25,0.55,0.85],1.05,1.0,3.25)
    s.win(front,0.9,1.3,0.25,3.15,"door")  # sidehall entry
    W(front,[0.825,0.975],0.4,0.75,2.95)  # sidelights
    for t in (0.79,1.0): P(front,min(t,0.995),0.34,0.3,3.45,mat="trim",off=0.12)  # pilasters
    P(front,0.9,2.9,3.3,3.62,mat="trim",off=0.12)  # entablature
    s.steps(front,0.9,w=2.6,top=0.45,n=3)
    s.band(-10.8,6.5,-3.7,4.8,4.82,5.2,mat="roof",off=0.12)  # black glazed brick cornice
    gable=((-10.8,-3.7),(-10.8,4.8))
    s.win(gable,0.5,1.25,5.55,7.35,"disc")  # black-glazed diamond in the gable
    W(gable,[0.28,0.72],1.0,1.0,3.2)
    W(((6.5,-3.5),(11.4,-3.5)),[0.5],1.05,1.0,3.1); W(((11.4,7.4),(6.5,7.4)),[0.25,0.6,0.9],1.05,1.0,3.1)
    W(((11.4,-3.5),(11.4,7.4)),[0.22,0.5,0.78],1.05,1.0,3.1)
    # ell porch with deck, columns, rail and hip roof
    s.box(5.0,11.6,-5.65,-3.4,0,0.32,mat="trim"); s.roof_hip(5.0,11.6,-5.65,-3.4,2.85,3.8,0.95)
    for u in (5.45,8.3,11.15): s.column(u,-5.35,0.32,2.85,r=0.13)
    s.rail(((5.0,-5.5),(11.6,-5.5)),0.38,1.2,n=14)
    W(((-8.0,-9.3),(-0.6,-9.3)),[0.2,0.5,0.8],1.05,1.0,3.0); W(((-8.0,-9.3),(-0.6,-9.3)),[0.2,0.5,0.8],1.0,3.85,4.65)
    W(((-8.0,-3.7),(-8.0,-9.3)),[0.3,0.7],1.0,1.0,3.0)
    s.chimney(-2.1,0.55,7.55,9.35,w=0.85,mat="wall")
    s.chimney(8.95,2.0,6.35,8.15,w=0.8,mat="wall")  # seated on ell ridge (was floating)
    s.chimney(-4.3,-6.5,6.95,8.75,w=0.8,mat="roof")
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 5.2m/ridge 8.2m; Overture height 3.2m is ML under-read.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
