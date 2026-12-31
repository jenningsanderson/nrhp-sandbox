#!/usr/bin/env python3
"""District School No. 1 (80000323), Panton, Addison County, VT.
Evidence: District School No.1 Panton: 1-story stone schoolhouse 25x31ft, 2x2 bays, rubble foundation, gable end west on Lake Road, asphalt shingle roof, gable returns (Sec.7).
Evidence: Rubble Black River limestone walls, diamond-shaped stone at each gable peak, half-story privy east side largely gone.
Match: assumptive-reassigned: NRHP point 186m from chosen 802cba74 whose 73.4m2 area matches documented 25x31ft (72m2); identity flagged. Chosen 802cba74-db9a-44ae-bdd6-eeb532fdb1a8 score 0.0 dist 186.3m.
Footprint problem: weak match: point error/identity assumptive for judge
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -1.9 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement, stage-5 judge fix (candidate)."""
import sys
from pathlib import Path
REF="80000323"; NAME='District School No. 1'; GERS="802cba74-db9a-44ae-bdd6-eeb532fdb1a8"
ANG=-1.9; EAVE=3.4; TOTAL=6.0
WALL=[0.62, 0.55, 0.47]; ROOF=[0.34, 0.33, 0.32]; ACCENT=[0.16, 0.2, 0.24]; TEXTURE="ashlar"
ANCHOR=(-73.366456625, 44.126083275)
FOOTPRINTS=[
 {'gersId': '802cba74-db9a-44ae-bdd6-eeb532fdb1a8', 'version': 4, 'outline': [[-73.366512, 44.1260461], [-73.3664048, 44.1260435], [-73.3664013, 44.1261205], [-73.3665084, 44.126123], [-73.366512, 44.1260461]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000dc65bfee745752c0e9a45247221046403c461e2d735752c0cb2f833122104640902d701e735752c0766d6fb72410464065eda5df745752c0ff2268cc24104640dc65bfee745752c0e9a4524722104640",-73.366456625,44.126083275)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # stage-1 massing/footprint lock
    s.walls(-4.7,4.7,-3.8,3.8,0,3.4)  # stage-5: documented 25x31ft
    s.roof_gable(-4.7,4.7,-3.8,3.8,3.4,6.0,axis='u')
    # stage-2 identity/openings
    W(((-4.7,-3.8),(4.7,-3.8)),[0.25, 0.75],1.05,1.1,2.9,'rect')
    W(((4.7,3.8),(-4.7,3.8)),[0.25, 0.75],1.05,1.1,2.9,'rect')
    W(((-4.7,3.8),(-4.7,-3.8)),[0.25, 0.75],1.05,1.1,2.9,'rect')
    W(((4.7,-3.8),(4.7,3.8)),[0.25, 0.75],1.05,1.1,2.9,'rect')
    s.win(((-4.7,3.8),(-4.7,-3.8)),0.5,1.35,0.2,2.9,'door')
    pass  # stage-5: discs replaced by diamond gable stones below
    # stage-5: largely-gone privy as low ruined stone stub walls only
    s.walls(4.7,6.0,-1.2,1.2,0,0.55,mat='wall')
    # stage-3 materials/refinement
    s.band(-4.7,4.7,-3.8,3.8,0,0.5,mat='accent',off=0.08)
    def POLY(seg,t,w,pts,mat='accent'): s.B.poly(s.T(*seg[0]),s.T(*seg[1]),t,w,pts,mat,0.10)

    # stage-5 fix: diamond-shaped gable stones, gable returns
    for seg in [((-4.7,3.8),(-4.7,-3.8)),((4.7,-3.8),(4.7,3.8))]:
        POLY(seg,0.5,1.05,[(0,4.05),(.5,4.7),(0,5.35),(-.5,4.7)],'trim')
        POLY(seg,0.5,0.7,[(0,4.25),(.5,4.7),(0,5.15),(-.5,4.7)],'accent')
        POLY(seg,0.5,2.2,[(-.5,3.32),(.5,3.32),(.5,3.55),(-.5,3.55)],'trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 3.4m/ridge 6.0m; Overture height 3.07m is eave ML.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
