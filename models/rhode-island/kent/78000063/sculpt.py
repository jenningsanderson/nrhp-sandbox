#!/usr/bin/env python3
"""Caleb Greene House (78000063), Warwick, Kent County, RI.
Evidence: 1800 two-and-one-half-storey gable-roofed timber frame, four-bay facade, large brick centre chimney, faces south onto Centerville Rd set right on sidewalk (photo 1 from southeast).
Evidence: One-storey gable ell east, two-storey gable ell west end of north/rear side, mid-20th-c. auditorium ell off rear of east ell connecting to modern three-bay garage (NE ell not visible from street).
Evidence: Front entrance fluted pilasters, cushion-frieze entablature, dentil/modillion pediment; splayed lintel caps first floor/ends, second-floor front windows abut eaves with cornice mitered round frames; clapboard main/east, shingled NW/NE ells.
Match: Chosen candidate 0 (c60a276f) score 31.6 dist 8.4m area 312.0m2: southernmost complex footprint on Centerville frontage (south edge ~6m from NPS point), 9m four-bay main block + east projection + long north arm = ells/auditorium/garage merged. Rejected candidate 1 (af21583a, 13.2x23.1m rectangle set ~10m farther north) as the mid-century brick commercial building east / set-back neighbour, and Warwick Annex west. Complex/merged footprint flagged; identity assumptive but convergent. 2026 Warwick HDC minutes confirm house still extant, demolition not approved.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 6 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement (candidate)."""
import sys
from pathlib import Path
REF="78000063"; NAME="Caleb Greene House"; GERS="c60a276f-760b-450e-b122-3d4e059577e9"
ANG=6; EAVE=6.4; TOTAL=9.2
# stage-5 accent=brick; granite/fieldstone foundation uses roof-grey
WALL=[0.36, 0.3, 0.24]; ROOF=[0.27, 0.25, 0.24]; ACCENT=[0.46, 0.27, 0.2]; TEXTURE="clapboard"
ANCHOR=(-71.4605987625, 41.6989201875)
FOOTPRINTS=[
 {'gersId': 'c60a276f-760b-450e-b122-3d4e059577e9', 'version': 2, 'outline': [[-71.4606032, 41.6989105], [-71.4606798, 41.6989047], [-71.4606613, 41.6987699], [-71.4605541, 41.6987781], [-71.4605657, 41.6988631], [-71.4605169, 41.698868], [-71.460566, 41.6991375], [-71.4606431, 41.6991297], [-71.4606032, 41.6989105]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000b51bd8857add51c05e2a36e675d9444061bb20c77bdd51c0a6c28eb575d944401a8288797bdd51c0f0f6c54a71d944407a62e7b779dd51c09c548f8f71d9444033ca8ee879dd51c0ca70975874d944405730e01b79dd51c0471cb28174d9444092e9d0e979dd51c01ff46c567dd944403268322d7bdd51c0c694fe147dd94440b51bd8857add51c05e2a36e675d94440",-71.4605987625,41.6989201875)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)

    # stage-1 massing
    s.walls(-6.9,2.1,-16.0,-6.6,0,6.4); s.roof_gable(-6.9,2.1,-16.0,-6.6,6.4,9.2,axis="u")
    s.walls(2.1,6.2,-10.5,-6.4,0,3.3); s.roof_gable(2.1,6.2,-10.5,-6.4,3.3,5.3,axis="u")
    s.walls(-6.9,-1.2,-6.6,-1.0,0,5.8); s.roof_gable(-6.9,-1.2,-6.6,-1.0,5.8,8.2,axis="v")
    # stage-5: link block inside footprint connecting east ell to auditorium arm (was a gap)
    s.walls(2.1,5.6,-6.6,-1.0,0,3.2); s.roof_gable(2.1,5.6,-6.6,-1.0,3.2,4.9,axis="v")
    s.walls(-1.2,5.2,-1.0,15.0,0,4.2); s.roof_gable(-1.2,5.2,-1.0,15.0,4.2,6.4,axis="v")
    s.walls(-1.2,5.2,15.0,23.6,0,3.4); s.roof_gable(-1.2,5.2,15.0,23.6,3.4,5.2,axis="v")
    s.chimney(-1.6,-11.3,7.4,10.2,w=1.25,mat="accent")
    # stage-2 identity/openings
    for u in (-5.7,-3.9,0.2):
        s.win(((u-0.8,-16.0),(u+0.8,-16.0)),0.5,0.95,1.0,3.0); s.win(((u-0.8,-16.0),(u+0.8,-16.0)),0.5,0.95,3.9,6.25)
    s.win(((-2.6,-16.0),(-0.9,-16.0)),0.5,1.15,0.15,3.0,"door")
    s.win(((-2.55,-16.0),(-0.95,-16.0)),0.5,1.0,4.1,6.25)
    for u in (3.2,5.0): s.win(((u-0.7,-10.5),(u+0.7,-10.5)),0.5,0.95,0.9,2.7)
    for v in (-14.0,-11.0,-8.5):
        s.win(((-6.9,v-0.8),(-6.9,v+0.8)),0.5,0.9,1.0,3.0); s.win(((-6.9,v-0.8),(-6.9,v+0.8)),0.5,0.9,3.9,6.0)
    for v in (3.0,8.0,13.0): s.win(((5.2,v-0.9),(5.2,v+0.9)),0.5,1.0,1.1,3.3)
    for u in (0.2,2.0,3.8): s.win(((u-0.75,23.6),(u+0.75,23.6)),0.5,1.25,0.1,2.7,"door")
    s.box(-2.85,-0.65,-16.35,-15.95,3.05,3.35,mat="trim"); s.pyramid(-1.75,-16.15,1.15,0.35,3.35,3.95)
    # stage-3 materials/refinement
    s.band(-6.9,2.1,-16.0,-6.6,6.15,6.42,mat="trim",off=0.1); s.band(-6.9,2.1,-16.0,-6.6,0,0.55,mat="roof",off=0.07)
    for u in (-5.7,-3.9,-1.75,0.2):
        s.box(u-0.68,u+0.68,-16.16,-15.98,3.0,3.18,mat="trim"); s.box(u-0.68,u+0.68,-16.16,-15.98,6.25,6.42,mat="trim")
    s.steps(((-2.6,-16.0),(-0.9,-16.0)),0.5,w=1.7,top=0.3,n=2)
    # stage-5 fix: NW ell retained -- rechecked footprint polygon, its rectangle
    # lies inside the west block of the merged footprint (not outside it);
    # pilasters/dentils, rear windows, differentiated garage doors added.
    for u in (-2.95,-2.78,-0.72,-0.55): s.box(u,u+0.13,-16.22,-16.02,0.15,3.05,mat="trim")
    for i in range(9): s.box(-2.8+i*0.26,-2.68+i*0.26,-16.34,-16.2,2.92,3.06,mat="trim")
    for u in (-5.5,-3.5): s.win(((u-0.7,-1.0),(u+0.7,-1.0)),0.5,0.9,1.0,3.0)
    for v in (3.0,8.0,13.0): s.win(((-1.2,v-0.9),(-1.2,v+0.9)),0.5,1.0,1.1,3.3)
    for v in (-5.2,-3.2): s.win(((5.6,v-0.7),(5.6,v+0.7)),0.5,0.9,0.9,2.7)
    s.band(-1.2,5.2,14.85,15.15,0,4.2,mat="trim",off=0.05)
    for u in (0.2,2.0,3.8):
        for h in (0.75,1.45,2.15): s.box(u-0.72,u+0.72,23.58,23.68,h,h+0.09,mat="trim")
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.4m/total 9.2m from documented storeys/form and nomination photos; Overture height 3.221173048019409.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
