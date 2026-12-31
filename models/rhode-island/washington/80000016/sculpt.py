#!/usr/bin/env python3
"""District Schoolhouse No. 2 (80000016), Charlestown, Washington County, RI.
Evidence: 1838 school moved 1973 to Cross Mills, faces south on Old Post Road, set back <=40 ft; 20.5 ft wide x 26 ft deep (6.25x7.92 m), clapboard, wood-shingle gable roof, rock-faced granite foundation, no cellar.
Evidence: Front (south gable) central window flanked by two doorways with three-pane transoms, four-panel doors, granite stoop/step blocks; three 6/6 windows each side, none in rear; single short slim brick chimney through peak near front; plain fascia/flat-board enframements; white walls, black doors/sash/shutters (single board-and-batten shutter per window).
Evidence: Photo 1 (view from southeast) viewed: confirms gable-front form, two doors, side windows with shutters, chimney near front.
Match: Candidate 091dc2fc score 90.0, point-in-footprint, dist 0.0 m, but area ~481 m2 is ~10x the documented 49.5 m2 school: a merged ML footprint covering the library/schoolhouse/archive cluster west of Cross Mills Public Library (school west of library; 2013 archive next to school). Explicitly NOT modelled at footprint size: documented 6.25x7.92 m school inset in the southwestern part of the merged footprint, identity/position provisional, held. Rejected ed1c0de5 rectangle 64 m west (139 m2, likely the 2013 archive/museum) as too large and newer. Mapillary panorama search 300 m: 0 returned, no imagery used.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -12 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement (candidate)."""
import sys
from pathlib import Path
REF="80000016"; NAME="District Schoolhouse No. 2"; GERS="091dc2fc-8ef0-45e3-a103-75661084d4a0"
ANG=-12; EAVE=3.4; TOTAL=5.6
WALL=[0.96, 0.95, 0.92]; ROOF=[0.36, 0.29, 0.24]; ACCENT=[0.07, 0.07, 0.08]  # white clapboard / wood shingle+brick / black sash+shutters
TEXTURE="clapboard"
ANCHOR=(-71.65047815, 41.38535696428572)
FOOTPRINTS=[
 {'gersId': '091dc2fc-8ef0-45e3-a103-75661084d4a0', 'version': 2, 'outline': [[-71.6505425, 41.3853828], [-71.6505316, 41.3853177], [-71.6505843, 41.3853293], [-71.6506145, 41.3852517], [-71.6503644, 41.3851968], [-71.6503342, 41.3852744], [-71.6503873, 41.3852861], [-71.65035, 41.3853819], [-71.6503632, 41.3853847], [-71.6503732, 41.3854449], [-71.6505016, 41.3854328], [-71.6505086, 41.3854746], [-71.6506266, 41.3854635], [-71.6506121, 41.3853763], [-71.6505425, 41.3853828]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000f0000001e8a027da2e951c070383d3954b14440eec04a4fa2e951c0f408241752b14440a1f2542ca3e951c065d8727852b144406bf3ffaaa3e951c03c1d7eed4fb14440e41e01929fe951c00e43f5204eb144401a1e56139fe951c036fee9ab50b14440f6ce0df29fe951c03c8d0f0e51b14440083d9b559fe951c0347cb03154b1444067a1f88c9fe951c07c702d4954b14440790ceab69fe951c07bf42b4256b14440b97f76d1a1e951c02167abdc55b1444012b1d2eea1e951c02738503b57b14440173ac0dda3e951c09e2633de56b1444071f8eea0a3e951c0a593b60254b144401e8a027da2e951c070383d3954b14440",-71.65047815,41.38535696428572)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.B.c=T(-7.0,-10.55)  # stage-5: opening planes proud of the school walls; outward reference is the inset school centre, not the merged-cluster footprint centroid (east side windows were offset inside)
    # stage-1 massing (documented 6.25x7.92m school inset; NOT inflated to merged footprint)
    s.band(-10.1,-3.9,-14.5,-6.6,0,3.4,mat='wall',off=0.015); s.roof_gable(-10.1,-3.9,-14.5,-6.6,3.4,5.6,axis='v',over=0.18)
    s.box(-7.21,-6.79,-12.81,-12.39,4.6,6.05,mat='roof'); s.box(-7.26,-6.74,-12.86,-12.34,6.05,6.18,mat='roof')  # slim brick chimney through peak near front, small cap
    # stage-2 identity/openings
    s.win(((-9.7,-14.5),(-8.5,-14.5)),0.5,0.95,0.15,2.3,'door'); s.win(((-5.5,-14.5),(-4.3,-14.5)),0.5,0.95,0.15,2.3,'door')
    s.box(-9.52,-8.68,-14.63,-14.5,0.18,2.28,mat='accent'); s.box(-5.32,-4.48,-14.63,-14.5,0.18,2.28,mat='accent')  # both black four-panel doors equally legible, three-pane transoms above (door kind)
    s.win(((-7.6,-14.5),(-6.4,-14.5)),0.5,1.0,1.0,2.65)
    s.box(-6.32,-5.92,-14.62,-14.5,1.0,2.65,mat='accent')  # single black shutter, front window
    for v in (-12.8,-10.55,-8.3):  # three evenly spaced 6/6 windows each side; rear blank
        s.win(((-3.9,v-0.55),(-3.9,v+0.55)),0.5,0.95,1.0,2.65); s.win(((-10.1,v-0.55),(-10.1,v+0.55)),0.5,0.95,1.0,2.65)
    s.steps(((-9.7,-14.5),(-8.5,-14.5)),0.5,w=1.4,top=0.3,n=2); s.steps(((-5.5,-14.5),(-4.3,-14.5)),0.5,w=1.4,top=0.3,n=2)
    # stage-3 materials/refinement
    s.band(-10.1,-3.9,-14.5,-6.6,0,0.45,mat='roof',off=0.03); s.band(-10.1,-3.9,-14.5,-6.6,3.25,3.45,mat='wall',off=0.04)  # rock-faced granite foundation band; white fascia
    for v in (-12.8,-10.55,-8.3):
        s.box(-3.88,-3.76,v+0.56,v+0.98,1.0,2.65,mat='accent'); s.box(-10.24,-10.12,v-0.98,v-0.56,1.0,2.65,mat='accent')  # single board-and-batten shutter per side window
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 3.4m/total 5.6m from documented storeys/form and nomination photos; Overture height 4.983022689819336.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    # stage-5: explicit documented wall base colour (near-white texture x
    # baseColorFactor) so walls do not render as default beige
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5,wall_color=WALL+[1]))
if __name__=="__main__":
    main()
