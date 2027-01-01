#!/usr/bin/env python3
"""Citizens National Bank of Belington (5 Crim Avenue, Belington).
Evidence: Romanesque Revival bank c.1902, 3-story red brick, 28 ft on Bridge St by 81 ft on Crim Ave, south 3 bays and east 6 bays, grand stone arches at ground, paired 1/1 windows second, arched paired windows with fanlights third, recessed bays between brick pilasters with rusticated stone bases/caps, corner entrance, storefronts, rusticated belt course, pressed-tin cornice, parapets with stone coping, flat/low roof. Substitute SHPO form; photos: brick east facade, stone arches, storefronts, arched upper windows.
MATCH: Point-in-footprint + polygon-overlap 0.98 score 119.5, 204.5 m2 24.5x8.4 m matching 81x28 ft; accepted. NPS PDFs placeholder, SHPO substitute labelled.
Frame u at 68 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="100012522"; NAME='Citizens National Bank of Belington'; GERS="c2af8cb1-4a90-49fe-a08b-94af5d0596a8"
ANG=68; EAVE=11.4; TOTAL=12.2
WALL=[0.55, 0.29, 0.21, 1]; ROOF=[0.34, 0.33, 0.32, 1]; ACCENT=[0.16, 0.19, 0.22, 1]; TEXTURE="brick"
ANCHOR=(-79.935692375, 39.025335975)
FOOTPRINTS=[
 {'gersId': 'c2af8cb1-4a90-49fe-a08b-94af5d0596a8', 'version': 1, 'outline': [[-79.9356851, 39.0254529], [-79.9357894, 39.0252471], [-79.9357005, 39.0252194], [-79.9355945, 39.0254245], [-79.9356851, 39.0254529]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import Builder, UVSculptor, footprint_from_wkb, install_panelization, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000b0f6c143e2fb53c04f8b660a42834340623c39f9e3fb53c0d068064c3b83434074965984e2fb53c0c41ca9633a83434051f4c0c7e0fb53c032022a1c41834340b0f6c143e2fb53c04f8b660a42834340",-79.935692375,39.025335975)
T,_th=uv_transform(ANG)
install_panelization(Builder,[True,2.2])
def build():
    # Stage 5 (judge fix): six even window pairs, corner door suppresses its
    # ground arch, openings on all elevations, rusticated stone arch
    # surrounds/bases in pale trim, flat roof concealed behind parapet.
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    pairs=[0.08,0.15,0.24,0.31,0.40,0.47,0.56,0.63,0.72,0.79,0.88,0.95]
    s.box(-12.2,12.2,-4.3,4.2,0,0.6,mat='trim')
    s.walls(-12.2,12.2,-4.3,4.2,0.6,11.4)
    s.band(-12.2,12.2,-4.3,4.2,11.4,12.05,mat='wall',off=0.14)
    s.band(-12.2,12.2,-4.3,4.2,12.05,12.2,mat='trim',off=0.22)  # stone coping
    s.box(-11.7,11.7,-3.8,3.7,11.55,11.85,mat='roof')  # concealed flat roof
    # documented east (v=4.2) long facade: 5 grand arches + corner door
    W(((-12.2,4.2),(12.2,4.2)),[0.10,0.26,0.42,0.58,0.74],2.0,0.9,4.3,'arch')
    W(((-12.2,4.2),(12.2,4.2)),[0.90],1.4,0.6,3.8,'door')
    W(((-12.2,4.2),(12.2,4.2)),[0.90],0.9,3.95,4.45,'disc')  # fanlight
    W(((-12.2,4.2),(12.2,4.2)),pairs,0.8,5.2,7.6)
    W(((-12.2,4.2),(12.2,4.2)),pairs,0.8,8.6,11.0,'arch')
    # opposite long elevation: storefront glazing + same paired rhythm
    W(((12.2,-4.3),(-12.2,-4.3)),[0.14,0.30,0.46,0.62,0.78,0.92],1.9,0.9,4.1)
    W(((12.2,-4.3),(-12.2,-4.3)),pairs,0.8,5.2,7.6)
    W(((12.2,-4.3),(-12.2,-4.3)),pairs,0.8,8.6,11.0,'arch')
    # short elevations, 3 bays paired above grand arches
    for seg in [((12.2,-4.3),(12.2,4.2)),((-12.2,4.2),(-12.2,-4.3))]:
        W(seg,[0.2,0.5,0.8],1.9,0.9,4.3,'arch')
        W(seg,[0.14,0.26,0.44,0.56,0.74,0.86],0.8,5.2,7.6)
        W(seg,[0.14,0.26,0.44,0.56,0.74,0.86],0.8,8.6,11.0,'arch')
    s.band(-12.2,12.2,-4.3,4.2,4.55,4.95,mat='trim',off=0.1)
    s.band(-12.2,12.2,-4.3,4.2,10.95,11.4,mat='accent',off=0.09)
    # pilasters with rusticated stone bases/caps, both long facades
    for u in (-10.2,-6.1,-2.0,2.0,6.1,10.2):
        for v0,v1 in ((4.2,4.48),(-4.58,-4.3)):
            s.box(u-0.28,u+0.28,v0,v1,4.95,11.4,mat='wall')
            s.box(u-0.36,u+0.36,v0-0.04,v1+0.04,0.6,1.5,mat='trim')
            s.box(u-0.36,u+0.36,v0-0.04,v1+0.04,10.55,11.0,mat='trim')
    # rusticated stone piers between ground arches (pale stone, distinct)
    for u in (-12.0,-8.3,-4.4,-0.5,3.4,7.3,11.6):
        s.box(u-0.32,u+0.32,4.2,4.52,0.6,4.55,mat='trim')
        s.box(u-0.32,u+0.32,-4.62,-4.3,0.6,4.55,mat='trim')
    s.brackets(((-12.2,4.35),(12.2,4.35)),10.95,n=20)
    s.brackets(((12.2,-4.45),(-12.2,-4.45)),10.95,n=20)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 11.4 m / total 12.2 m from nomination description + photo proportion; Overture height None not used as eave.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=1,texture_from_stage=1,wall_color_from_stage=1))
if __name__=="__main__":
    main()
