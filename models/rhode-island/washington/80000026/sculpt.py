#!/usr/bin/env python3
"""Stanton, Joseph, House (80000026), Charlestown, Washington County, RI.
Evidence: Pre-1739 Wilcox Tavern: large 2.5-storey timber frame, gable roof ridge east-west (footprint diagonal to road), granite foundation, centre-chimney five-room plan, five bays wide x two generous bays deep, weathered shingling, massive central fieldstone chimney rebuilt above roof in brick.
Evidence: Greek Revival front doorway with sidelights, panelled pilasters, strong entablature; 6/9 sash, plain board surrounds, second-floor windows abutting ~8-inch fascia; two windows each end gable (east first-floor widened pair); rambling 1930s rear/lateral restaurant extensions not in chosen footprint. Photo 1 viewed: south+east facades, shingled east gable, restaurant ell at right, tavern sign (lettering not modelled).
Match: Candidate 26d0b496 score 28.7, dist 11.3 m, area ~117 m2 rectangle converging with five-bay main block; nearest-footprint assumptive match (score <34), held. Rejected de9863e7 (57.6 m2, 28.7 m) as shed/small outbuilding west. Extensions/monument not modelled: partial.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -42 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement (candidate)."""
import sys
from pathlib import Path
REF="80000026"; NAME="Stanton, Joseph, House"; GERS="26d0b496-0e67-48e3-b724-dcce1d6ac8f8"
ANG=-42; EAVE=6.0; TOTAL=8.8
WALL=[0.66, 0.60, 0.50]; ROOF=[0.30, 0.27, 0.24]; ACCENT=[0.48, 0.26, 0.19]; TEXTURE="shingle"  # weathered shingle (lighter south front) / dark shingle roof+gable ends+glass / brick chimney
ANCHOR=(-71.704362, 41.357020500000004)
FOOTPRINTS=[
 {'gersId': '26d0b496-0e67-48e3-b724-dcce1d6ac8f8', 'version': 4, 'outline': [[-71.704278, 41.356991], [-71.704314, 41.35708], [-71.704446, 41.35705], [-71.70441, 41.356961], [-71.704278, 41.356991]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000b55208e412ed51c0b1fb8ee1b1ad44405b07077b13ed51c0210725ccb4ad444013f3aca415ed51c0b6847cd0b3ad44406c3eae0d15ed51c04679e6e5b0ad4440b55208e412ed51c0b1fb8ee1b1ad4440",-71.704362,41.357020500000004)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4)
    s.B.c=T(0,0)  # stage-5: openings proud of segmented walls, outward from house centre
    # stage-1 massing
    s.band(-7.0,7.0,-3.6,3.6,0,6.0,mat='wall',off=0.015); s.roof_gable(-7.0,7.0,-3.6,3.6,6.0,8.8,axis='u',over=0.26,gable='roof')
    for _u in (-7.04,7.04):  # darker weathered-shingle gable ends (Photo 1 east gable)
        for _v0,_v1 in ((-3.6,-1.2),(-1.2,1.2),(1.2,3.6)): s.seg((_u,_v0),(_u,_v1),0,6.0,'roof',off=0.01)
    # massive central chimney through the ridge: fieldstone below roofline, brick above
    s.box(-1.15,1.15,-0.85,0.85,5.6,8.55,mat='roof'); s.box(-1.05,1.05,-0.78,0.78,8.55,10.0,mat='accent')
    s.box(-1.18,1.18,-0.9,0.9,9.92,10.12,mat='roof'); s.box(-0.55,0.55,-0.4,0.4,10.12,10.3,mat='roof')
    # stage-2 identity/openings
    for u in (-5.4,-2.7,2.7,5.4):  # five-bay south front, 6/9 sash, upper heads at fascia
        s.win(((u-0.6,-3.6),(u+0.6,-3.6)),0.5,1.05,1.0,3.15,mat='roof'); s.win(((u-0.6,-3.6),(u+0.6,-3.6)),0.5,1.05,4.0,5.92,mat='roof')
    s.win(((-0.65,-3.6),(0.65,-3.6)),0.5,1.15,0.15,2.9,'door'); s.win(((-0.6,-3.6),(0.6,-3.6)),0.5,1.05,4.0,5.92,mat='roof')
    s.box(-0.5,0.5,-3.74,-3.6,0.18,2.85,mat='trim')  # light panelled Greek Revival door
    for u in (-0.98,0.98): s.win(((u-0.22,-3.6),(u+0.22,-3.6)),0.5,0.38,0.7,2.85,mat='roof')  # sidelights
    for u in (-5.4,-2.7,0,2.7,5.4):
        s.win(((u-0.6,3.6),(u+0.6,3.6)),0.5,1.05,1.0,3.15,mat='roof'); s.win(((u-0.6,3.6),(u+0.6,3.6)),0.5,1.05,4.0,5.92,mat='roof')
    for v in (-1.7,1.7):  # two windows each end gable; east first-floor pair widened
        s.win(((7.04,v-0.7),(7.04,v+0.7)),0.5,1.3,1.0,3.15,mat='roof'); s.win(((7.04,v-0.55),(7.04,v+0.55)),0.5,0.95,4.25,5.9,mat='roof')
        s.win(((-7.04,v-0.55),(-7.04,v+0.55)),0.5,0.95,1.0,3.15,mat='roof'); s.win(((-7.04,v-0.55),(-7.04,v+0.55)),0.5,0.95,4.25,5.9,mat='roof')
    # stage-3 materials/refinement
    s.band(-7.0,7.0,-3.6,3.6,0,0.65,mat='roof',off=0.035); s.band(-7.0,7.0,-3.6,3.6,5.85,6.08,mat='trim',off=0.04)  # granite foundation; fascia
    for u in (-1.42,1.18): s.box(u,u+0.26,-3.84,-3.6,0.15,3.2,mat='trim')  # panelled pilasters
    s.box(-1.62,1.62,-3.92,-3.58,3.2,3.58,mat='trim'); s.steps(((-0.65,-3.6),(0.65,-3.6)),0.5,w=1.9,top=0.35,n=2)  # strong entablature
    s.cyl(-8.9,-6.4,0.07,0,3.5,mat='trim',seg=8); s.box(-9.85,-7.95,-6.54,-6.26,2.25,3.35,mat='trim'); s.box(-9.7,-8.1,-6.58,-6.54,2.42,3.18,mat='accent')  # tavern sign structure, lettering not modelled
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.0m/total 8.8m from documented storeys/form and nomination photos; Overture height None.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    # stage-5: explicit documented wall base colour (near-white texture x
    # baseColorFactor) so walls do not render as default beige
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5,wall_color=WALL+[1]))
if __name__=="__main__":
    main()
