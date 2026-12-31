#!/usr/bin/env python3
"""Woodruff Stake House (50 South Main, Woodruff).
Evidence: Woodruff Stake House (1900-1901), temple-form brick building facing west: two-story central section with gable end to street, flanking one-story wings, symmetrical facade, segmental arches over windows, fieldstone foundation, mirrored door/window in wings (doors enclosed 1950s, Victorian porches removed), rear open porch. Photos pp.1-6 viewed. WPA outhouse NE not modelled.
MATCH: Top candidate ec24c179 score 39.5, dist 0.5 m, 111 m2 T-plan (west central stem + east N-S bar) convergent with temple-form central section + flanking wings; margin 14.9 over 233 m2 neighbour 15.4 m away. Accepted.
Frame u at 0 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="00001586"; NAME='Woodruff Stake House'; GERS="ec24c179-096d-453a-96de-0a7136fe39ad"
ANG=0; EAVE=6.0; TOTAL=8.2
WALL=[0.54, 0.29, 0.23, 1]; ROOF=[0.34, 0.31, 0.29, 1]; ACCENT=[0.15, 0.19, 0.23, 1]; TEXTURE="brick"
ANCHOR=(-111.16259818750001, 41.522900199999995)
FOOTPRINTS=[
 {'gersId': 'ec24c179-096d-453a-96de-0a7136fe39ad', 'version': 5, 'outline': [[-111.1626037, 41.5228732], [-111.1626037, 41.5228432], [-111.1625256, 41.5228432], [-111.1625257, 41.5229612], [-111.1626037, 41.5229612], [-111.1626037, 41.5229232], [-111.1626597, 41.5229232], [-111.1626597, 41.5228732], [-111.1626037, 41.5228732]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import Builder, UVSculptor, footprint_from_wkb, install_panelization, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000090000005a6d591968ca5bc039fa4e82edc244405a6d591968ca5bc0ce77a686ecc24440d130c6d166ca5bc0ce77a686ecc244409c9031d266ca5bc0d8898164f0c244405a6d591968ca5bc0d8898164f0c244405a6d591968ca5bc0eb28bd25efc2444024f83a0469ca5bc0eb28bd25efc2444024f83a0469ca5bc039fa4e82edc244405a6d591968ca5bc039fa4e82edc24440",-111.16259818750001,41.522900199999995)
T,_th=uv_transform(ANG)
install_panelization(Builder,[True,2.2])  # <=2.2 m wall/opening panels: bay rhythm, no single-quad mis-sort
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)

    s.box(-5.3,6.2,-3.2,2.7,0,0.5,mat='trim'); s.box(-0.7,6.2,-6.5,6.9,0,0.5,mat='trim')  # fieldstone plinth, T-plan
    s.walls(-5.1,6.0,-3.0,2.5,0.5,6.0)  # two-story central section, gable west
    s.walls(-0.5,6.0,2.5,6.7,0.5,3.2)  # north wing
    s.walls(-0.5,6.0,-6.3,-3.0,0.5,3.2)  # south wing
    s.roof_gable(-5.1,6.0,-3.0,2.5,6.0,8.2,axis='u',over=0.4)
    s.roof_gable(-0.5,6.0,2.5,6.7,3.2,4.7,axis='u',over=0.35)
    s.roof_gable(-0.5,6.0,-6.3,-3.0,3.2,4.7,axis='u',over=0.35)
    # openings/features

    # symmetrical temple-form west facade: paired rectangular windows, central gable section
    W(((-5.1,-3.0),(-5.1,2.5)),[0.38,0.62],0.85,0.9,2.9,'arch'); W(((-5.1,-3.0),(-5.1,2.5)),[0.38,0.62],0.85,3.8,5.6,'arch')
    W(((-5.1,-3.0),(-5.1,2.5)),[0.5],0.65,6.25,7.05,'arch')  # gable light
    # mirrored wing bays: enclosed door toward centre + segmental-arched window outward, each wing
    W(((-0.5,2.5),(-0.5,6.7)),[0.22],1.05,0.5,2.75,'door'); W(((-0.5,2.5),(-0.5,6.7)),[0.68],0.95,0.85,2.7,'arch')
    W(((-0.5,-6.3),(-0.5,-3.0)),[0.78],1.05,0.5,2.75,'door'); W(((-0.5,-6.3),(-0.5,-3.0)),[0.32],0.95,0.85,2.7,'arch')
    W(((-5.1,2.5),(6.0,2.5)),[0.55,0.8],0.95,1.0,2.8,'arch'); W(((-5.1,2.5),(6.0,2.5)),[0.3],0.95,3.9,5.6,'arch')
    W(((-5.1,-3.0),(6.0,-3.0)),[0.55,0.8],0.95,1.0,2.8,'arch'); W(((-5.1,-3.0),(6.0,-3.0)),[0.3],0.95,3.9,5.6,'arch')
    W(((6.0,-6.3),(6.0,6.7)),[0.2,0.5,0.8],0.95,0.9,2.7,'arch')
    # materials/refinement

    s.band(-5.1,6.0,-3.0,2.5,5.75,6.0,mat='trim',off=0.07)
    s.chimney(4.5,-4.65,3.9,5.7,0.65,mat='wall')  # evidenced in photo on south wing ridge, seated on roof
    s.steps(((-5.1,-3.0),(-5.1,2.5)),0.5,w=1.6,top=0.5,n=3)
    s.box(6.0,7.3,-2.2,1.8,0.35,0.55,mat='trim'); s.roof_shed_u(6.0,7.45,-2.3,1.9,2.95,2.55,over=0.12)  # rear porch, subordinate
    s.column(7.15,-1.95,0.55,2.6,0.1); s.column(7.15,1.55,0.55,2.6,0.1)
    s.brackets(((-5.4,-3.0),(-5.4,2.5)),5.9,n=6)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.0 m / total 8.2 m from nomination description + photo proportion; Overture height None not used as eave.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    # near-white wall texture + baseColorFactor=WALL: wall colour reads with/without texture sampling
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=1,texture_from_stage=1,wall_color_from_stage=1))
if __name__=="__main__":
    main()
