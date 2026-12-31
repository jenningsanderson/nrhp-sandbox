#!/usr/bin/env python3
"""Perry, Commodore Oliver, Farm (82000020), South Kingstown, Washington County, RI.
Evidence: Farmhouse: picturesque 1.5-storey gambrel-roof shingle-clad dwelling, massive stone centre chimney, three-room main block, one-storey gable ell complex extending northerly from west side (1860s section, 1920s/1950s north wing, c.1971 solarium south of 1860s ell with sliding plate-glass walls). Barn/guest house west, caretaker house and outbuildings nearby not modelled.
Evidence: North and south main sides each central entrance flanked by asymmetrically spaced windows; south doorway five-light transom originally main; north plain doorway + gabled dormer through eaves are 1950s. Site/floor plans and photos viewed: main house east of barn, caretaker south-west, gambrel mass with centre chimney.
Match: Matches candidates polygon-overlap-only (scores 30/25.2). Chosen by reassignment 03c6394f v2, area ~349 m2, footprint shape = south main block + north ell complex, at published 41.41889,-71.53056, converging with site plan (barn abc36cb9 west, caretaker e949ab8f/8a985715 southwest rejected as outbuildings). Partial-complex, held.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 2 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement; stage-7 second fix iteration (candidate)."""
import sys
from pathlib import Path
REF="82000020"; NAME="Perry, Commodore Oliver, Farm"; GERS="03c6394f-aec9-4e99-8554-67c586b42125"
ANG=2; EAVE=3.6; TOTAL=7.2
WALL=[0.58, 0.51, 0.42]; ROOF=[0.36, 0.32, 0.28]; ACCENT=[0.50, 0.46, 0.40]; TEXTURE="shingle"  # weathered shingle cladding / darker shingle roof+glass / stone chimney
ANCHOR=(-71.53068416818182, 41.41906462272727)
FOOTPRINTS=[
 {'gersId': '03c6394f-aec9-4e99-8554-67c586b42125', 'version': 2, 'outline': [[-71.5305967, 41.4190392], [-71.5306394, 41.41904], [-71.530639, 41.4190526], [-71.530677, 41.4190533], [-71.5306774, 41.4190407], [-71.5307119, 41.4190413], [-71.5307087, 41.419143], [-71.5306856, 41.4191426], [-71.5306827, 41.4192342], [-71.530785, 41.4192359], [-71.5307877, 41.4191502], [-71.5308088, 41.4191506], [-71.5308107, 41.4190906], [-71.530775, 41.4190899], [-71.5307786, 41.4189741], [-71.5307178, 41.418973], [-71.5307181, 41.4189613], [-71.5306041, 41.4189593], [-71.5306037, 41.418971], [-71.5305251, 41.4189696], [-71.5305225, 41.419054], [-71.5305962, 41.4190553], [-71.5305967, 41.4190392]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000170000006577dc4bf5e151c0fade9513a3b54440053ef5fef5e151c0a1db4b1aa3b54440dbbe47fdf5e151c0e226fe83a3b5444052efa99cf6e151c0f463dd89a3b544407c6e579ef6e151c0b2182b20a3b5444046860b2ff7e151c030963325a3b54440f98c9f21f7e151c075ac527aa6b54440521dbcc0f6e151c022aef776a6b54440644392b4f6e151c0af2e5d77a9b54440450da661f8e151c091e79f85a9b544409f27f96cf8e151c0518eb8b6a6b54440751b79c5f8e151c0a58c13baa6b544407b3771cdf8e151c0cf87c2c2a4b5444034a2b437f8e151c0be4ae3bca4b54440ab1ace46f8e151c07eaf7cf1a0b54440ed99ca47f7e151c0197442e8a0b544404cb90c49f7e151c013e51c86a0b54440e827e66af5e151c072ed5575a0b54440bea83869f5e151c0787c7bd7a0b54440428d8c1ff4e151c05402bdcba0b54440b3d2a414f4e151c006a1bc8fa3b544407198c349f5e151c0945ba49aa3b544406577dc4bf5e151c0fade9513a3b54440",-71.53068416818182,41.41906462272727)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.6)
    s.B.c=T(5.25,-6.0)  # stage-5: openings proud; outward from main-block centre
    # stage-1 massing: clear 1.5-storey gambrel main block (steep lower slope),
    # one-storey ell complex subordinate to the west/north
    s.band(-2.0,12.5,-11.0,-1.0,0,3.4,mat='wall',off=0.015)
    s.roof_shed_v(-2.0,12.5,-11.35,-8.8,3.4,6.15,mat='roof'); s.roof_shed_v(-2.0,12.5,-3.2,-0.65,6.15,3.4,mat='roof')  # gambrel lower slopes
    s.roof_gable(-2.0,12.5,-8.8,-3.2,6.15,7.85,axis='u',over=0.24,gable='wall')  # gambrel upper slope
    from sculpt_lib import P as _P
    for _u in (-2.0,12.5):  # gambrel gable-end profiles
        _prof=[(-11.0,3.4),(-8.8,6.15),(-6.0,7.85),(-3.2,6.15),(-1.0,3.4)]
        for _i in range(3): s.B.g.triangle('wall',_P(T(_u,_prof[0][0]),_prof[0][1]),_P(T(_u,_prof[_i+1][0]),_prof[_i+1][1]),_P(T(_u,_prof[_i+2][0]),_prof[_i+2][1]))
    s.band(-10.0,-2.5,-1.0,6.5,0,2.55,mat='wall',off=0.015); s.roof_gable(-10.0,-2.5,-1.0,6.5,2.55,3.65,axis='u',over=0.22)  # stage-7: 1860s ell subordinated  # 1860s ell, gable parallel to gambrel
    s.band(-9.5,-4.0,6.5,16.5,0,2.55,mat='wall',off=0.015); s.roof_gable(-9.5,-4.0,6.5,16.5,2.55,3.55,axis='v',over=0.22)  # stage-7: north ell/garage subordinated below gambrel  # 1920s/1950s north wing, perpendicular
    s.band(-10.0,-2.5,-7.0,-1.0,0,0.7,mat='accent',off=0.02)  # solarium stone base, south of 1860s ell
    s.roof_shed_v(-10.0,-2.5,-7.2,-0.8,2.45,3.0,mat='roof')  # stage-7: solarium roof lowered in sequence  # solarium shed roof
    s.box(4.1,6.4,-6.95,-5.05,5.6,8.7,mat='accent'); s.box(3.96,6.54,-7.09,-4.91,8.7,8.88,mat='accent'); s.box(4.45,6.05,-6.6,-5.4,8.88,9.05,mat='accent')  # stage-7: stepped chimney cap, no slab  # massive stone centre chimney
    # stage-2 identity/openings
    s.win(((4.65,-11.0),(5.85,-11.0)),0.5,1.12,0.15,2.65,'door')  # central south entrance, five-light transom
    s.box(4.55,5.95,-11.16,-11.0,2.65,3.05,mat='trim')
    for _u in (4.83,5.11,5.39,5.67): s.box(_u,_u+0.07,-11.2,-11.14,2.68,3.02,mat='roof')  # stage-7: five-light transom mullions
    for u in (0.2,2.6,8.4,11.2): s.win(((u-0.55,-11.0),(u+0.55,-11.0)),0.5,1.0,0.95,2.85,mat='roof')  # asymmetric flanking windows
    s.win(((4.65,-1.0),(5.85,-1.0)),0.5,1.12,0.15,2.65,'door')  # central north entrance
    for u in (0.8,9.6,11.4): s.win(((u-0.55,-1.0),(u+0.55,-1.0)),0.5,1.0,0.95,2.85,mat='roof')
    s.dormer(5.25,-1.15,'N',3.15,w=1.6,h=1.8,depth=1.9)  # stage-7: north dormer enlarged  # 1950s gabled dormer through eaves over north door
    for v in (-8.6,-6.0,-3.4):  # gambrel gable-end windows, east
        s.win(((12.5,v-0.5),(12.5,v+0.5)),0.5,0.9,0.95,2.8,mat='roof')
    s.win(((12.5,-6.55),(12.5,-5.45)),0.5,0.9,4.3,5.9,mat='roof')
    for v in (1.2,4.6): s.win(((-10.0,v-0.55),(-10.0,v+0.55)),0.5,1.0,0.9,2.3,mat='roof')  # ell west
    for v in (8.6,11.2): s.win(((-9.5,v-0.55),(-9.5,v+0.55)),0.5,1.0,0.9,2.3,mat='roof')  # north wing west
    s.win(((-7.3,16.5),(-6.2,16.5)),0.5,1.0,0.9,2.3,mat='roof')
    s.box(-4.16,-4.0,12.3,15.7,0.25,2.35,mat='trim')  # garage overhead door, east face of north wing
    for v in (12.9,13.9,14.9): s.box(-4.22,-4.14,v,v+0.62,1.85,2.2,mat='roof')
    for u in (-8.9,-6.9,-4.9,-3.2):  # solarium sliding plate-glass walls, south
        s.box(u,u+1.72,-7.08,-6.94,0.7,2.4,mat='roof'); s.box(u+1.72,u+1.86,-7.12,-6.9,0.7,2.46,mat='trim')
    for v in (-5.6,-3.6,-1.8): s.box(-10.08,-9.94,v,v+1.55,0.7,2.4,mat='roof')  # solarium west glass
    for _u,_v in ((-8.2,-4.6),(-5.4,-4.2),(-3.6,-5.2)): s.cyl(_u,_v,0.48,2.7,3.02,mat='trim',seg=10)  # bubble skylights
    # stage-3 materials/refinement
    s.band(-2.0,12.5,-11.0,-1.0,0,0.55,mat='accent',off=0.035); s.band(-10.0,-2.5,-1.0,6.5,0,0.5,mat='accent',off=0.03); s.band(-9.5,-4.0,6.5,16.5,0,0.5,mat='accent',off=0.03)  # stone foundations
    s.steps(((4.65,-11.0),(5.85,-11.0)),0.5,w=1.8,top=0.4,n=2); s.steps(((4.65,-1.0),(5.85,-1.0)),0.5,w=1.8,top=0.4,n=2)
    s.box(-10.05,-2.45,-7.18,-7.02,2.38,2.56,mat='trim'); s.box(-10.05,-2.45,-7.14,-7.0,1.5,1.6,mat='trim')  # stage-7: solarium fascia + glazing rail (sequence legible)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 3.6m/total 7.2m from documented storeys/form and nomination photos; Overture height 3.350026845932007.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    # stage-7 (texture/colour from stage-5): explicit documented wall base colour (near-white texture x
    # baseColorFactor) so walls do not render as default beige
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=7,texture_from_stage=5,wall_color_from_stage=5,wall_color=WALL+[1]))
if __name__=="__main__":
    main()
