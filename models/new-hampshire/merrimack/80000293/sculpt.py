#!/usr/bin/env python3
"""Bradford Town Hall (80000293), W. Main St., Bradford.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (text+photos). 1863 two-and-half-storey frame town hall, five bays, three chimneys; three central bays form projecting pavilion, 9/6 sash first storey, 9/9 second, pavilion cornice returns suggesting pediment, bull's-eye window with four keystones in gable, double six-panel front doors flanked by pilasters under later pediment, Doric corner pilasters, frieze band, 12/12 and 12/8 sash elsewhere; 1906 stage addition, fire escapes. Photo 1 (north front) viewed: white clapboard, dark shingle roof.
MATCH: confident reassignment: REJECTED top candidate 054d577d 127m2/3.9m and fabba4fe 162m2/9.2m (small neighbouring blocks west, too small for 5-bay 2.5-storey hall); chosen named 'Bradford Town Hall' 510m2, score 34.4, dist 30.6m, exact name + pavilion protrusion on north edge of outline + institutional scale converge. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0deg from east, v = u+90deg. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="80000293"; NAME="Bradford Town Hall"; GERS="9ef575ce-0148-4b3c-9961-ea356f2e8313"
ANG=0; EAVE=7.0; TOTAL=10.6
WALL=[0.93, 0.92, 0.88, 1]; ROOF=[0.3, 0.3, 0.32, 1]; ACCENT=[0.35, 0.33, 0.3, 1]; TEXTURE="clapboard"
ANCHOR=(-71.9605873, 43.26927214166667)
FOOTPRINTS=[
 {'gersId': '9ef575ce-0148-4b3c-9961-ea356f2e8313', 'version': 1, 'outline': [[-71.9605427, 43.2693849], [-71.9606593, 43.2693872], [-71.9606607, 43.2693497], [-71.9607225, 43.2693509], [-71.9607295, 43.2691692], [-71.9606709, 43.269168], [-71.9606717, 43.2691454], [-71.9604736, 43.2691414], [-71.9604699, 43.2692378], [-71.9604534, 43.2692375], [-71.9604493, 43.2693459], [-71.9605441, 43.2693478], [-71.9605427, 43.2693849]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d00000057ba168879fd51c0a3c453347ba245404a0625717bfd51c002fb9e477ba245405c4304777bfd51c0fd570c0d7aa245400282397a7cfd51c0f7521d177aa245405bb395977cfd51c0958be72274a24540026ecca17bfd51c09b90d61874a24540566c27a57bfd51c0366f415b73a24540f82a436678fd51c0f57fb33973a24540b752be5678fd51c06aec5c6276a245404095891178fd51c0acadd85f76a24540d43d570078fd51c0e5e72bed79a2454069f7f58d79fd51c0f11f1cfd79a2454057ba168879fd51c0a3c453347ba24540",-71.9605873,43.26927214166667)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
# stage1 massing
    s.walls(-11.0,11.2,-6.0,8.5,0,7.0)  # main hall block, front north +v
    s.roof_gable(-11.0,11.2,-6.0,8.5,7.0,10.2,axis='u',over=0.4)
    s.walls(-5.9,3.6,8.5,12.6,0,7.4)  # projecting 3-bay pavilion
    s.roof_gable(-5.9,3.6,8.5,12.6,7.4,10.6,axis='v',over=0.4)  # pedimented front gable
    s.walls(-6.8,9.2,-14.4,-6.0,0,5.6)  # 1906 stage/rear addition
    s.roof_gable(-6.8,9.2,-14.4,-6.0,5.6,8.2,axis='u',over=0.35)
    # stage2 openings
    F=((-5.9,12.6),(3.6,12.6)); FL=((-11.0,8.5),(-5.9,8.5)); FR=((3.6,8.5),(11.2,8.5))
    s.win(F,0.5,1.9,0.25,3.0,'door')
    for u in (-4.2,-1.15,1.9):
        if abs(u+1.15)>0.1: s.win(F,(u+5.9)/9.5,1.05,1.1,3.7)
        s.win(F,(u+5.9)/9.5,1.05,4.4,6.9)
    s.win(F,0.5,1.35,8.15,9.5,'disc')  # bull's-eye with keystones
    for seg in (FL,FR):
        s.win(seg,0.5,1.15,1.1,3.9); s.win(seg,0.5,1.15,4.4,6.9)
    for v in (-3.5,0.5,4.5):
        s.win(((-11.0,-6.0),(-11.0,8.5)),(v+6)/14.5,1.05,1.2,3.8); s.win(((-11.0,-6.0),(-11.0,8.5)),(v+6)/14.5,1.05,4.5,6.8)
        s.win(((11.2,8.5),(11.2,-6.0)),(8.5-v)/14.5,1.05,1.2,3.8); s.win(((11.2,8.5),(11.2,-6.0)),(8.5-v)/14.5,1.05,4.5,6.8)
    for u in (-3,1,5): s.win(((-6.8,-14.4),(9.2,-14.4)),(u+6.8)/16,1.0,1.3,3.6)
    # stage3 refinement
    s.box(-2.75,0.45,12.6,13.15,3.25,3.5,mat='trim')  # entry pediment slab
    s.box(-2.5,0.2,12.6,12.78,3.5,3.95,mat='trim')
    for u in (-2.45,0.15): s.box(u-0.18,u+0.18,12.55,12.75,0.2,3.25,mat='trim')  # door pilasters
    s.band(-11.0,11.2,-6.0,8.5,6.55,7.0,mat='trim',off=0.1)  # frieze band
    s.band(-5.9,3.6,8.5,12.6,6.95,7.4,mat='trim',off=0.1)
    for u,v in ((-10.8,8.3),(11.0,8.3),(-5.7,12.4),(3.4,12.4)): s.box(u-0.22,u+0.22,v-0.22,v+0.22,0,6.6,mat='trim')  # Doric corner pilasters
    s.chimney(-7.5,1.2,8.6,11.0,w=0.85,mat='accent'); s.chimney(7.5,1.2,8.6,11.0,w=0.85,mat='accent'); s.chimney(-1.15,6.0,9.2,11.4,w=0.8,mat='accent')
    s.steps(F,0.5,w=2.8,top=0.25,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.0m/total 10.6m: 2.5 storeys + steep gable from Photo 1 proportion; no Overture height.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
