#!/usr/bin/env python3
"""Houston Coal Company Store (US 52, Kimball).
Evidence: c.1923 one-story brick company store, L plan with short projecting end wings, hipped tile-shingle roofs with broad eaves, nine-bay south facade, center double door with fanlight under low pediment extending beyond roofline, three round-arch windows each side, larger round-arch windows in projecting end bays, concrete porch across facade between end bays, round-arch windows east side, rear L delivery arcade with four pairs double doors behind round arches and concrete platform, solar windows on ridge. Section 7 + Photos viewed (symmetrical arched facade, hip tile roof).
MATCH: Top candidate score 61.3, exact name, dist 3.7 m, 832.9 m2 oversize/merged with porch, platform and L wing. Accepted, flagged merged/oversize.
Frame u at -15 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Gaps/inference labelled in README."""
import math, sys
from pathlib import Path
REF="92000331"; NAME='Houston Coal Company Store'; GERS="669f4274-9488-48ca-b005-45d625fd80c0"
ANG=-15; EAVE=4.9; TOTAL=7.6
WALL=[0.66, 0.42, 0.3, 1]; ROOF=[0.42, 0.2, 0.14, 1]; ACCENT=[0.15, 0.18, 0.2, 1]; TEXTURE="brick"  # stage-5 contrast
ANCHOR=(-81.50877515, 37.42997555)
FOOTPRINTS=[
 {'gersId': '669f4274-9488-48ca-b005-45d625fd80c0', 'version': 2, 'outline': [[-81.5084865, 37.4299404], [-81.5085985, 37.430066], [-81.5087961, 37.4299547], [-81.5089242, 37.4300983], [-81.5090429, 37.4300315], [-81.5088027, 37.4297624], [-81.5084865, 37.4299404]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import Builder, UVSculptor, footprint_from_wkb, install_panelization, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000700000048fdf50a8b6054c0559d7a4908b74240dc12b9e08c6054c08e8f16670cb742404575841d906054c079a16fc108b7424026c9ce36926054c058480a760db74240b4f0ab28946054c0fa5fae450bb7424075273339906054c076864e7402b7424048fdf50a8b6054c0559d7a4908b74240",-81.50877515,37.42997555)
T,_th=uv_transform(ANG)
install_panelization(Builder,[True,2.2])
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)

    s.walls(-17,17,-6,6,0,4.9)
    s.roof_hip(-17,17,-6,6,4.9,7.6,inset=6.0,over=0.75)
    for uc in (-15.5,15.5):
        s.walls(uc-2.5,uc+2.5,6,8.6,0,4.9)
        s.roof_hip(uc-2.5,uc+2.5,5.5,8.6,4.9,6.7,inset=1.8,over=0.55)
    s.walls(8,17,-20,-6,0,4.7)
    s.roof_hip(8,17,-20,-6,4.7,7.0,inset=4.2,over=0.65)
    s.box(-13,13,6,8.8,0,0.55,mat='trim')

        # openings/features

    W(((-13,6),(13,6)),[0.08,0.22,0.36,0.64,0.78,0.92],1.25,1.2,4.15,'arch')
    W(((-13,6),(13,6)),[0.5],1.9,0.55,4.3,'arch')
    for uc in (-15.5,15.5):
        W(((uc-2.5,8.6),(uc+2.5,8.6)),[0.5],1.55,1.0,4.3,'arch')
    # east side round-arch windows + two secondary entrances (stage 5);
    # rear L delivery arcade: four pairs of double doors behind arches
    W(((17,-6),(17,6)),[0.14,0.5,0.86],1.25,1.2,4.15,'arch')
    W(((17,-6),(17,6)),[0.32,0.68],1.2,0.55,3.7,'arch')
    W(((17,-20),(17,-6)),[0.16,0.38,0.62,0.86],1.9,0.4,4.0,'arch')
    s.box(17,19.3,-20,-6,0,0.5,mat='trim')  # delivery platform
    # secondary entrances off the porch into the projecting end wings
    W(((-13,6),(-13,8.6)),[0.5],1.1,0.55,3.6,'door')
    W(((13,8.6),(13,6)),[0.5],1.1,0.55,3.6,'door')
    W(((-17,-6),(8,-6)),[0.2,0.45,0.7,0.9],1.2,1.2,4.1,'arch')

        # materials/refinement

    s.band(-17,17,-6,8.6,4.55,4.9,mat='trim',off=0.09)
    # stage-5 fix: real low-pitched pediment volume over the centre double
    # door, facade wall rising beyond the roofline (was a degenerate prism)
    s.box(-4.2,4.2,5.0,6.25,4.55,5.05,mat='wall')
    s.roof_gable(-4.2,4.2,4.2,6.25,5.05,7.05,axis='v',over=0.2,mat='roof',gable='wall')
    s.box(-4.45,4.45,6.1,6.38,4.95,5.25,mat='trim')  # pediment cornice
    W(((-4.2,6.25),(4.2,6.25)),[0.5],1.6,4.0,5.6,'disc')  # fanlight transom
    s.box(-2.2,2.2,6.23,6.4,5.75,6.2,mat='trim')  # name panel; lettering not modelled
    # bracketed awnings over the east secondary entrances
    for v in (-2.16,2.16):
        s.box(17,18.35,v-1.05,v+1.05,3.85,4.05,mat='roof')
        for dv in (-0.85,0.85): s.box(17,17.55,v+dv-0.1,v+dv+0.1,3.25,3.85,mat='trim')
    for u in range(-12,13,4): s.column(u,8.45,0.55,4.35,r=0.13)
    s.box(-13.2,13.2,5.9,8.95,4.35,4.6,mat='roof')
    for u in (-8,0,8): s.box(u-1.4,u+1.4,-0.7,0.7,7.35,7.75,mat='accent')
    s.steps(((-13,8.8),(13,8.8)),0.5,w=3.4,top=0.55,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.9 m / total 7.6 m hip ridge from one tall story + photo; Overture height 4.78 m is eave-like.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=1,texture_from_stage=1,wall_color_from_stage=1))
if __name__=="__main__":
    main()
