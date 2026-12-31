#!/usr/bin/env python3
"""Spencer-Shippee-Lillbridge House (11000207), East Greenwich, Kent County, RI.
Evidence: Large 2.5-storey gable-roofed timber-frame house, five bays wide, three bays deep, large central brick chimney, vernacular Georgian, faces northwest (Section 7).
Evidence: Clapboard, plain cornerboards, low stone foundation; symmetrical front/gable ends; pedimented front doorway fluted pilasters, leaded sidelights, 8-panel door (1930s Colonial Revival); molded window caps/sills, 6/6 sash, paired 6/6 attic windows in gable ends.
Evidence: Small off-centre 2-storey rear ell (mid-19th c.); moderately deep eaves, slender cornice returns. Complex: wagon shed, horse barn, milk/pump/screen houses are contributing outbuildings - main house only modelled, flagged.
Match: REASSIGNED: rejected top candidate c8b56993 score 38.1 dist 1.9m area 52m2 (10x10m diamond, far too small for documented large 5x3-bay house; an outbuilding). Chosen 27a54bf0 score 30.5 dist 9.5m area 175.2m2, nearest defensible <=25m flagged assumptive; joined-block outline fits main house + rear ell. Identity: assumptive, size-convergent.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 50 deg. Stage-5: front re-framed to the long elevation (see build); identity still assumptive, not cleared.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement (candidate)."""
import sys
from pathlib import Path
REF="11000207"; NAME="Spencer-Shippee-Lillbridge House"; GERS="27a54bf0-40fb-49c3-acb3-4184b6c50837"
ANG=50; EAVE=6.2; TOTAL=9.6
WALL=[0.9, 0.87, 0.8]; ROOF=[0.34, 0.32, 0.3]; ACCENT=[0.3, 0.24, 0.2]; TEXTURE="clapboard"
ANCHOR=(-71.46361761, 41.6569817)
FOOTPRINTS=[
 {'gersId': '27a54bf0-40fb-49c3-acb3-4184b6c50837', 'version': 1, 'outline': [[-71.4636542, 41.6568975], [-71.4635763, 41.6569642], [-71.4635485, 41.6569462], [-71.4634808, 41.6570042], [-71.4635908, 41.6570758], [-71.4636585, 41.6570178], [-71.4636193, 41.6569923], [-71.4636405, 41.6569741], [-71.4636753, 41.6569967], [-71.4637319, 41.6569482], [-71.4636542, 41.6568975]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b000000cb69aa82acdd51c07ea99f3715d44440d8eced3babdd51c047d2246717d4444008e753c7aadd51c0a11d26d016d44440bb945faba9dd51c0d62ab0b618d444407f2ebf78abdd51c01cff4f0f1bd44440cb80b394acdd51c0e7f1c52819d44440d8d248f0abdd51c0a61cdd5218d4444078263449acdd51c0d6e830ba17d44440a25d2adbacdd51c03b0ac67718d444402a2790c8addd51c04215ede016d44440cb69aa82acdd51c07ea99f3715d44440",-71.46361761,41.6569817)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Re-framed stage-5: long elevation (11.9 m, u=9.4 face) is the 5-bay front,
    # 8.5 m depth is the 3-bay end; joined block behind (u<0.9) is the rear ell.
    s.walls(0.9,9.4,-6.9,5.0,0,6.2); s.roof_gable(0.9,9.4,-6.9,5.0,6.2,9.6,axis="v")
    # rear ell shrunk/stepped inside its footprint block so it reads subordinate
    s.walls(-7.4,0.9,-3.2,4.3,0,5.4); s.roof_gable(-7.4,0.9,-3.2,4.3,5.4,7.9,axis="u")
    # 5-bay front (regular rhythm), centre door
    for v in (-5.7,-3.35,1.45,3.85):
        s.win(((9.4,-6.9),(9.4,5.0)),(v+6.9)/11.9,1.0,1.2,3.3); s.win(((9.4,-6.9),(9.4,5.0)),(v+6.9)/11.9,1.0,3.9,5.9)
    s.win(((9.4,-6.9),(9.4,5.0)),(-0.95+6.9)/11.9,1.0,3.9,5.9)
    s.win(((9.4,-6.9),(9.4,5.0)),(-0.95+6.9)/11.9,1.15,0.15,2.9,"door")
    for dv in (-1.95,0.05):  # leaded sidelights flanking door (centres -1.95/+0.05 rel. frame)
        s.win(((9.4,-6.9),(9.4,5.0)),(dv+6.9)/11.9,0.42,0.7,2.9)
    for dv in (-2.45,0.55):  # fluted pilasters: paired narrow strips + capitals
        s.box(9.4,9.58,dv-0.16,dv+0.16,0.15,3.2,mat="trim"); s.box(9.4,9.66,dv-0.24,dv+0.24,3.2,3.42,mat="trim")
    s.box(9.35,9.75,-2.75,0.85,3.42,3.62,mat="trim")
    s.roof_gable(9.3,9.85,-2.85,0.95,3.62,4.25,axis="u",over=0.06)  # pediment
    s.steps(((9.4,-6.9),(9.4,5.0)),(-0.95+6.9)/11.9,w=1.9,top=0.45,n=3)
    # 3-bay gable ends + paired attic windows
    for vface in (5.0,-6.9):
        for u in (2.8,5.15,7.5):
            s.win(((0.9,vface),(9.4,vface)),(u-0.9)/8.5,1.0,1.2,3.3); s.win(((0.9,vface),(9.4,vface)),(u-0.9)/8.5,1.0,3.9,5.9)
        s.win(((0.9,vface),(9.4,vface)),(4.55-0.9)/8.5,0.75,6.9,8.3); s.win(((0.9,vface),(9.4,vface)),(5.75-0.9)/8.5,0.75,6.9,8.3)
    # rear face exposed beside ell + ell openings
    s.win(((0.9,-6.9),(0.9,5.0)),(-5.6+6.9)/11.9,1.0,1.2,3.3); s.win(((0.9,-6.9),(0.9,5.0)),(-5.6+6.9)/11.9,1.0,3.9,5.9)
    for u in (-5.6,-2.6):
        s.win(((-7.4,4.3),(0.9,4.3)),(u+7.4)/8.3,0.95,1.2,3.2); s.win(((-7.4,4.3),(0.9,4.3)),(u+7.4)/8.3,0.95,3.8,5.2)
        s.win(((-7.4,-3.2),(0.9,-3.2)),(u+7.4)/8.3,0.95,1.2,3.2); s.win(((-7.4,-3.2),(0.9,-3.2)),(u+7.4)/8.3,0.95,3.8,5.2)
    s.win(((-7.4,-3.2),(-7.4,4.3)),0.5,1.05,0.15,2.7,"door")
    s.chimney(5.15,-0.95,8.6,10.4,w=1.5,mat="accent")
    s.band(0.9,9.4,-6.9,5.0,0,0.55,mat="accent",off=0.07); s.band(-7.4,0.9,-3.2,4.3,0,0.55,mat="accent",off=0.07)
    s.band(0.9,9.4,-6.9,5.0,5.9,6.2,mat="trim",off=0.1)
    for v in (-6.9,5.0):  # plain cornerboards
        s.box(9.28,9.52,v-0.14,v+0.14,0.55,5.9,mat="trim")
    for v in (-5.7,-3.35,-0.95,1.45,3.85): s.box(9.34,9.56,v-0.65,v+0.65,5.9,6.08,mat="trim")
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.2m/ridge 9.6m from 2.5 storeys, 5x3 bays in nomination; no Overture height.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
