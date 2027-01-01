#!/usr/bin/env python3
""" Inskeep, P. W., House (W.VA 55, Moorefield).
Evidence: Inventory Section7/10: 1876 brick common bond, stone foundation, standing-seam metal, Gothic steep front-facing gable + Italianate label mouldings + Greek Revival trabeated entrance entablature/pilasters/over-sidelights, prosperous farmhouse. Plan sketch OCR illegible; bay/story count inferred 2-story 3-bay front-gable wing + side block from footprint/photo, labelled inference. Footprint 277m2 complex.
MATCH: Top candidate score 39.7, dist 0.3m, area 277.5m2, name None, evidence ['dist 0.3m']; flag: plan/bays inferred; complex footprint.
Frame u at 79 deg from east, v 90 deg CCW, front read on -v (inference where nomination orientation not tied to footprint); anchor = footprint ring vertex-mean, never NRHP point. No procedural generator; explicit dimensions from evidence. Gaps labelled. Stage-5 fix after independent judge HELD (fixer did not judge); held pending independent re-judge."""
import math, sys
from pathlib import Path
REF="85001597"; NAME='Inskeep, P. W., House'; GERS="e53fea8e-f139-4983-957f-6600d73268ca"
ANG=79; EAVE=7.0; TOTAL=10.9
WALL=[0.58, 0.33, 0.27, 1]; ROOF=[0.47, 0.48, 0.49, 1]; ACCENT=[0.2, 0.24, 0.28, 1]; TEXTURE="brick"
ANCHOR=(-78.95651772222222, 39.0704026)
FOOTPRINTS=[
 {'gersId': 'e53fea8e-f139-4983-957f-6600d73268ca', 'version': 4, 'outline': [[-78.9565777, 39.0703742], [-78.9566191, 39.0703802], [-78.9566303, 39.0703339], [-78.9564127, 39.0703022], [-78.9563713, 39.0704731], [-78.9564516, 39.0704848], [-78.9564616, 39.0704434], [-78.9565575, 39.0704574], [-78.9565777, 39.0703742]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import Builder, UVSculptor, footprint_from_wkb, install_panelization, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000090000004e65ac9138bd53c0b8bd930502894340a74e513f39bd53c09aa4e8370289434036374b6e39bd53c06b2684b300894340a9fe9cdd35bd53c01eeb98a9ff8843405015f82f35bd53c0b6df3543058943403d8dc58036bd53c0bc6e5ba5058943404ff8b6aa36bd53c00a9c114a0489434096cff23c38bd53c06f6182bf048943404e65ac9138bd53c0b8bd930502894340",-78.95651772222222,39.0704026)
T,_th=uv_transform(ANG)
install_panelization(Builder,[True,2.2])
def build():
    # Stage 5 (judge fix): plan re-read from photo - steep Gothic front
    # gable wing (1 bay, gable to front, axis v) beside lower side block
    # with porch across its front only; roofs no longer intersect chaotically
    # (stepped eaves/ridges, valley break pilaster); Italianate label
    # mouldings over front sash, Greek Revival entablature + pilasters at
    # the trabeated entrance. Bays still inferred - held.
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # --- massing: front-gable wing left, side block right ---
    s.walls(-7.76,-1.6,-9.11,5.2,0,7.0)
    s.roof_gable(-7.76,-1.6,-9.11,5.2,7.0,10.4,axis='v',over=0.35)  # steep front gable
    s.walls(-1.6,9.1,-6.6,7.17,0,6.6)
    s.roof_gable(-1.6,9.1,-6.6,7.17,6.6,9.0,axis='u',over=0.35)     # lower side roof
    s.box(-1.78,-1.42,-9.2,7.25,0,7.0,mat='wall')  # valley break / junction pier
    # porch across side-block front only
    s.box(-1.2,8.8,-8.6,-6.6,0,0.45,mat='trim')
    s.box(-1.35,8.95,-8.75,-6.5,3.75,4.05,mat='trim')  # entablature
    s.roof_shed_v(-1.35,8.95,-8.75,-6.5,4.05,4.6,over=0.1)
    # --- openings/features ---
    W(((-1.6,-9.11),(-7.76,-9.11)),[0.5],1.15,1.0,3.5)          # gable wing front
    W(((-1.6,-9.11),(-7.76,-9.11)),[0.5],1.15,4.3,6.6)
    W(((-1.6,-9.11),(-7.76,-9.11)),[0.5],0.95,7.4,9.0,'gothic') # Gothic attic pair
    W(((9.1,-6.6),(-1.6,-6.6)),[0.22,0.78],1.1,4.2,6.3)         # side block upper
    W(((9.1,-6.6),(-1.6,-6.6)),[0.78],1.1,1.0,3.4)
    W(((-7.76,5.2),(-1.6,5.2)),[0.3,0.7],1.0,1.0,3.5)
    W(((-1.6,7.17),(9.1,7.17)),[0.2,0.5,0.8],1.0,1.0,3.4)
    W(((9.1,7.17),(9.1,-6.6)),[0.25,0.5,0.75],1.0,1.0,3.4)
    W(((9.1,7.17),(9.1,-6.6)),[0.25,0.5,0.75],1.0,4.2,6.3)
    W(((-7.76,-9.11),(-7.76,5.2)),[0.25,0.55,0.85],1.0,1.0,3.5)
    W(((-7.76,-9.11),(-7.76,5.2)),[0.25,0.55,0.85],1.0,4.3,6.6)
    # trabeated entrance with pilasters + entablature, under porch
    W(((9.1,-6.6),(-1.6,-6.6)),[0.3],1.6,0.35,2.95,'door')
    for u in (0.55,2.95):
        s.box(u,u+0.32,-6.85,-6.6,0.35,3.35,mat='trim')  # pilaster
    s.box(0.4,3.42,-6.9,-6.55,3.35,3.65,mat='trim')      # entrance entablature
    W(((9.1,-6.6),(-1.6,-6.6)),[0.3],1.0,3.05,3.3,'arch')  # over-sidelight transom
    # Italianate label mouldings (hoods) over front sash
    for cu,v,h in ((-4.68,-9.11,3.62),(-4.68,-9.11,6.72),(6.75,-6.6,3.52),
                   (0.75,-6.6,6.42),(6.75,-6.6,6.42)):
        s.box(cu-0.85,cu+0.85,v-0.22,v,h,h+0.24,mat='trim')
        s.box(cu-0.95,cu-0.78,v-0.2,v,h-0.55,h,mat='trim')
        s.box(cu+0.78,cu+0.95,v-0.2,v,h-0.55,h,mat='trim')
    for u in (-0.85,2.2,5.25,8.45):
        s.column(u,-8.35,0.45,3.75,r=0.16,mat='trim')
    s.steps(((8.8,-8.6),(-1.2,-8.6)),0.35,w=2.6,top=0.45,n=3)
    s.chimney(-4.68,-1.0,8.2,10.9,w=0.95,mat='wall')
    s.chimney(5.4,0.3,7.4,9.7,w=0.95,mat='wall')
    # --- materials/refinement ---
    s.band(-7.76,-1.6,-9.11,5.2,6.58,7.0,mat='trim',off=0.07)
    s.band(-7.76,-1.6,-9.11,5.2,0,0.85,mat='trim',off=0.05)
    s.band(-1.6,9.1,-6.6,7.17,6.18,6.6,mat='trim',off=0.07)
    s.band(-1.6,9.1,-6.6,7.17,0,0.85,mat='trim',off=0.05)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'2 stories + steep front gable (Gothic).',photo_credit="NRHP nomination Text/Photos PDFs (see README; substitutes labelled)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=1,texture_from_stage=1,wall_color_from_stage=1))
if __name__=="__main__":
    main()
