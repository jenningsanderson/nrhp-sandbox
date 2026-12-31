#!/usr/bin/env python3
"""William Waterman House (80000080), Coventry, Kent County, RI.
Evidence: Late-18th-c. two-and-one-half-storey five-bay centre-chimney gable dwelling facing east, timber frame vertical plank + clapboards, granite-block foundation front/sides (photo 1 from southeast).
Evidence: Small one-storey two-bay ell south side with lean-to shed rear, end chimney in photo; central doorway pedimented portico on slender columns, paired Doric pilasters (outer fluted), semicircular fanlight, barrel-vault portico ceiling.
Evidence: 12/12 sash facade/north (centre second-storey 12/8 over portico pediment), 9/9 rear/south, projecting window frames, narrow lintels first floor, second-storey caps project from cornice.
Match: Chosen candidate 0 (5a9f1220) score 54.1 dist 15.9m polygon-overlap 1.00 area 200.6m2: main+ south ell plan converges. Rejected polygon-overlap outbuildings/1926 house candidates 1-4 north/east. Footprint step at east ell/main junction approximate, flagged.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 0 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement (candidate)."""
import sys
from pathlib import Path
REF="80000080"; NAME="William Waterman House"; GERS="5a9f1220-7fe3-431b-b9af-24ac567d7157"
ANG=0; EAVE=6.3; TOTAL=9.1
# stage-5 accent=brick; granite/fieldstone foundation uses roof-grey
WALL=[0.92, 0.9, 0.84]; ROOF=[0.3, 0.28, 0.26]; ACCENT=[0.5, 0.3, 0.24]; TEXTURE="clapboard"
ANCHOR=(-71.69683880000001, 41.703697549999994)
FOOTPRINTS=[
 {'gersId': '5a9f1220-7fe3-431b-b9af-24ac567d7157', 'version': 4, 'outline': [[-71.6968016, 41.7036051], [-71.6968189, 41.7037164], [-71.6967754, 41.7037202], [-71.6967848, 41.7037808], [-71.6969394, 41.7037674], [-71.6969127, 41.7035954], [-71.6968016, 41.7036051]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000070000003bf3bc6598ec51c03fe65ebb0fda444005af4cae98ec51c055d4056113da444012ead8f797ec51c06d44e68013da44406516461f98ec51c0bfc63f7d15da4440cf92b6a79aec51c0d77ed70c15da4440b1aab9379aec51c0da4e006a0fda44403bf3bc6598ec51c03fe65ebb0fda4440",-71.69683880000001,41.703697549999994)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)

    # stage-1 massing
    # stage-5 modest clip toward footprint diagonals (photo/nomination are
    # rectangular, so diagonal footprint edges are not followed literally)
    s.walls(-7.8,4.9,-3.5,8.9,0,6.3); s.roof_gable(-7.8,4.9,-3.5,8.9,6.3,9.1,axis="v")
    s.walls(-5.8,2.4,-10.9,-3.5,0,3.4); s.roof_gable(-5.8,2.4,-10.9,-3.5,3.4,5.35,axis="v")
    s.walls(-7.5,-5.8,-10.2,-4.2,0,2.3); s.roof_shed_u(-7.5,-5.8,-10.2,-4.2,2.3,3.15)  # ell lean-to rear shed
    s.chimney(-1.5,2.75,7.6,10.1,w=1.3,mat="accent"); s.chimney(-1.8,-10.4,4.4,6.6,w=0.8,mat="accent")
    # stage-2 identity/openings
    for v in (-2.2,0.3,5.3,7.8):
        s.win(((5.0,v-0.75),(5.0,v+0.75)),0.5,0.95,1.1,3.3); s.win(((5.0,v-0.75),(5.0,v+0.75)),0.5,0.95,4.1,6.15)
    s.win(((5.0,2.05),(5.0,3.55)),0.5,1.1,0.15,3.1,"door"); s.win(((5.0,2.05),(5.0,3.55)),0.5,0.95,4.35,6.15)
    for v in (-9.2,-6.2): s.win(((2.4,v-0.7),(2.4,v+0.7)),0.5,0.9,1.0,2.8)
    for u in (-5.5,-1.5,2.5):
        s.win(((u-0.75,9.0),(u+0.75,9.0)),0.5,0.9,1.1,3.3); s.win(((u-0.75,9.0),(u+0.75,9.0)),0.5,0.9,4.1,6.0)
    for v in (-1.0,2.75,6.5): s.win(((-8.0,v-0.7),(-8.0,v+0.7)),0.5,0.9,1.1,3.3)
    s.win(((5.0,2.15),(5.0,3.45)),0.5,1.05,3.15,3.9,"arch")
    # stage-3 materials/refinement
    s.band(-7.8,4.9,-3.5,8.9,6.02,6.32,mat="trim",off=0.1); s.band(-7.8,4.9,-3.5,8.9,0,0.7,mat="roof",off=0.08)
    for v in (1.85,3.75): s.column(6.15,v,0.25,3.55,r=0.11)
    s.box(4.95,6.45,1.55,4.05,3.55,3.82,mat="trim"); s.pyramid(5.7,2.8,0.8,1.3,3.82,4.45)
    s.steps(((5.0,2.05),(5.0,3.55)),0.5,w=1.7,top=0.3,n=2)
    for v in (-2.2,0.3,2.8,5.3,7.8): s.box(4.88,5.06,v-0.65,v+0.65,3.3,3.48,mat="trim")
    # stage-5 paired Doric pilasters + south-wall windows
    for v in (1.72,1.88,3.72,3.88): s.box(4.9,5.08,v,v+0.13,0.15,3.55,mat="trim")
    s.win(((3.6,-3.5),(4.7,-3.5)),0.5,0.9,1.1,3.3); s.win(((3.6,-3.5),(4.7,-3.5)),0.5,0.9,4.1,6.0)
    for u in (-4.2,-1.6,0.9): s.win(((u-0.65,-10.9),(u+0.65,-10.9)),0.5,0.9,1.0,2.8)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.3m/total 9.1m from documented storeys/form and nomination photos; Overture height 4.064227104187012.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
