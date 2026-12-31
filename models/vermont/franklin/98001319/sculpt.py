#!/usr/bin/env python3
"""District School No. 8 School (98001319), Georgia, Franklin County, VT.
Evidence: 1891 vernacular Italianate brick school, 3x3-bay 1.5-story main block and 3x1-bay one-story ell, stone/concrete foundation (Section 7).
Evidence: East gable front three segmental 2/2 triple-hung windows, demi-lune attic window/plaque, moulded cornice/frieze.
Evidence: Ell doors/window with segmental lintels/hoods, exterior stove chimney west; photos confirm brick school/ell/chimney.
Match: confident: footprint 4.6m, main + ell plan. Chosen cce9b75a-25be-48cf-accb-9edadec8eb79 score 35.4 dist 4.6m.
Footprint problem: merged main/ell footprint; modelled as two masses
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -11.2 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1 massing, stage-2 identity/openings, stage-3 materials/refinement
(judged HELD, stage-4 gate), stage-5 fix of the judge's largest discrepancy
(candidate; awaiting independent re-judge, no self-score)."""
import sys
from pathlib import Path
REF="98001319"; NAME='District School No. 8 School'; GERS="cce9b75a-25be-48cf-accb-9edadec8eb79"
ANG=-11.2; EAVE=5.0; TOTAL=9.05
WALL=[0.52, 0.27, 0.2]; ROOF=[0.3, 0.3, 0.32]; ACCENT=[0.14, 0.17, 0.2]; TEXTURE="brick"
ANCHOR=(-73.1174037875, 44.7308017)
FOOTPRINTS=[
 {'gersId': 'cce9b75a-25be-48cf-accb-9edadec8eb79', 'version': 1, 'outline': [[-73.1173384, 44.7307865], [-73.1173189, 44.7308559], [-73.1174574, 44.7308755], [-73.1174764, 44.730808], [-73.1174537, 44.7308048], [-73.1174677, 44.7307545], [-73.1173657, 44.73074], [-73.1173521, 44.7307884], [-73.1173384, 44.7307865]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000900000028a4eb78824752c0dded7a698a5d4640f9ac2127824752c0594ba6af8c5d464016eb0a6c844752c04df910548d5d46405103bcbb844752c0ddd3d51d8b5d4640d412865c844752c042e1fd028b5d464087753e97844752c0d2730b5d895d464004cb6ceb824752c084f068e3885d46407ce761b2824752c0e9256b798a5d464028a4eb78824752c0dded7a698a5d4640",-73.1174037875,44.7308017)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect",mat="accent"):
        for t in ts: s.win(seg,t,w,h0,h1,kind,mat=mat)
    def P(seg,t,w,h0,h1,mat="trim",off=0.1):
        s.B.poly(s.T(*seg[0]),s.T(*seg[1]),t,w,[(-.5,h0),(.5,h0),(.5,h1),(-.5,h1)],mat,off)
    # stage-5: east gable front (tall segmental windows, demi-lune, plaque), ell, chimney
    s.walls(-5.8,5.4,-0.4,7.2,0,5.0,mat="wall"); s.roof_gable(-5.8,5.4,-0.4,7.2,5.0,8.4,axis="v",over=0.4)
    s.walls(-3.9,4.3,-6.1,-0.4,0,3.8,mat="wall"); s.roof_gable(-3.9,4.3,-6.1,-0.4,3.8,5.95,axis="u",over=0.35)
    s.box(-6.0,5.6,-6.3,7.4,0,0.55,mat="trim")  # stone/concrete foundation
    east=((-5.8,7.2),(5.4,7.2))
    W(east,[0.18,0.5,0.82],1.45,1.15,4.55,kind="arch")  # three tall segmental triple-hung windows
    s.win(east,0.5,1.7,5.65,7.35,"disc")  # demi-lune attic window
    P(east,0.5,1.9,4.72,5.28,mat="trim",off=0.12)  # plaque
    for seg in [((-5.8,-0.4),(5.4,-0.4))]:
        W(seg,[0.18,0.5,0.82],1.25,1.15,4.4,kind="arch")
    for seg in [((-5.8,7.2),(-5.8,-0.4)),((5.4,-0.4),(5.4,7.2))]:
        W(seg,[0.22,0.5,0.78],1.2,1.15,4.4,kind="arch")
    s.band(-5.8,5.4,-0.4,7.2,4.62,5.0,mat="trim",off=0.12)  # moulded cornice/frieze
    s.brackets(((-5.8,7.27),(5.4,7.27)),4.62,n=14)
    # ell with segmental-lintel doors/windows and hoods
    ell=((-3.9,-6.1),(4.3,-6.1))
    s.win(ell,0.2,1.25,0.25,3.15,"door"); W(ell,[0.52,0.84],1.15,1.05,3.35,kind="arch")
    for t in (0.2,0.52,0.84): P(ell,t,1.6,3.42,3.68,mat="trim",off=0.13)  # segmental hoods
    W(((4.3,-6.1),(4.3,-0.4)),[0.5],1.1,1.05,3.3,kind="arch"); W(((-3.9,-0.4),(-3.9,-6.1)),[0.5],1.1,1.05,3.3,kind="arch")
    s.win(((-5.8,-0.4),(5.4,-0.4)),0.82,1.2,0.25,3.0,"door")
    # exterior stove chimney, west: shouldered stack at true chimney scale
    s.box(5.15,6.25,-0.35,1.05,0,4.9,mat="wall"); s.box(5.35,6.05,-0.15,0.85,4.9,8.75,mat="wall")
    s.box(5.22,6.18,-0.28,0.98,8.75,9.05,mat="trim")
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 5.0m/ridge 8.4m; Overture height 8.3m agrees.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
