#!/usr/bin/env python3
"""Mayo Building (83003222), Northfield, Washington County, VT.
Evidence: Mayo Building: four-story flat-roofed brick commercial block, ten-bay main west facade with upper-story brick piers inset at sill level with granite, five two-bay panels, symmetrical first-story storefronts (Section 7).
Evidence: 1/1 sash, segmental-arched third/fourth story openings with granite keystones/imposts, stylized attenuated brackets at cornice aligned with piers.
Evidence: Eight-bay East Street north elevation, display window/storefront entablature first story, half-size upper-wall windows intermediate bays; four-story wood shed addition rear simplified.
Match: confident (point-in-footprint, score 90). Chosen 4cf897f3-8e9e-4d86-a29a-587d39f09f01 score 90.0 dist 0.0m.
Footprint problem: footprint includes rear shed addition; modelled as single brick block
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -19.5 deg.
No procedural generator; explicit dimensions from evidence above. Stage-5 fix round addressing the independent stage-3 judge's largest discrepancy (see JUDGE.md); pending independent re-judge, no score claimed."""
import sys
from pathlib import Path
REF="83003222"; NAME='Mayo Building'; GERS="4cf897f3-8e9e-4d86-a29a-587d39f09f01"
ANG=-19.5; EAVE=15.2; TOTAL=15.8
WALL=[0.55, 0.3, 0.22]; ROOF=[0.34, 0.33, 0.32]; ACCENT=[0.18, 0.22, 0.26]; TEXTURE="brick"
ANCHOR=(-72.6557871, 44.14854896)
FOOTPRINTS=[
 {'gersId': '4cf897f3-8e9e-4d86-a29a-587d39f09f01', 'version': 1, 'outline': [[-72.6556203, 44.1486195], [-72.6558898, 44.1486885], [-72.6559873, 44.148529], [-72.6557308, 44.1484634], [-72.6557073, 44.1484444], [-72.6556203, 44.1486195]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder
PANEL=[True,1.8]; install_panelization(Builder,PANEL)  # panelized walls/openings: painter renderers mis-sort single-quad walls over windows
PTS=footprint_from_wkb("01030000000100000006000000ffc5d8aef52952c02106baf605134640eb313619fa2952c049658a3908134640d90528b2fb2952c0f9c08eff02134640b73e517ef72952c094d343d900134640e74fc01bf72952c01ea3e13900134640ffc5d8aef52952c02106baf605134640",-72.6557871,44.14854896)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.8)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # stage-1 massing/footprint lock
    s.walls(-14.3,10,-8.8,11.8,0,15.2)
    s.box(-14.3,10,-8.8,11.8,15.2,15.8,mat='roof')
    # stage-2 identity/openings
    W(((-14.3,-8.8),(10,-8.8)),[0.05, 0.15, 0.25, 0.35, 0.45, 0.55, 0.65, 0.75, 0.85, 0.95],1.05,0.8,4.0)
    W(((10,11.8),(-14.3,11.8)),[0.05, 0.15, 0.25, 0.35, 0.45, 0.55, 0.65, 0.75, 0.85, 0.95],1.05,0.8,4.0)
    W(((-14.3,11.8),(-14.3,-8.8)),[0.062, 0.188, 0.312, 0.438, 0.562, 0.688, 0.812, 0.938],1.05,0.8,4.0)
    W(((10,-8.8),(10,11.8)),[0.062, 0.188, 0.312, 0.438, 0.562, 0.688, 0.812, 0.938],1.05,0.8,4.0)
    W(((-14.3,-8.8),(10,-8.8)),[0.05, 0.15, 0.25, 0.35, 0.45, 0.55, 0.65, 0.75, 0.85, 0.95],1.05,5.4,8.2)
    W(((10,11.8),(-14.3,11.8)),[0.05, 0.15, 0.25, 0.35, 0.45, 0.55, 0.65, 0.75, 0.85, 0.95],1.05,5.4,8.2)
    W(((-14.3,11.8),(-14.3,-8.8)),[0.062, 0.188, 0.312, 0.438, 0.562, 0.688, 0.812, 0.938],1.05,5.4,8.2)
    W(((10,-8.8),(10,11.8)),[0.062, 0.188, 0.312, 0.438, 0.562, 0.688, 0.812, 0.938],1.05,5.4,8.2)
    W(((-14.3,-8.8),(10,-8.8)),[0.05, 0.15, 0.25, 0.35, 0.45, 0.55, 0.65, 0.75, 0.85, 0.95],1.05,9.4,12.0)
    W(((10,-8.8),(10,11.8)),[0.062, 0.188, 0.312, 0.438, 0.562, 0.688, 0.812, 0.938],1.05,9.4,12.0)
    W(((-14.3,-8.8),(10,-8.8)),[0.05, 0.15, 0.25, 0.35, 0.45, 0.55, 0.65, 0.75, 0.85, 0.95],1.05,13.0,14.8)
    W(((10,-8.8),(10,11.8)),[0.062, 0.188, 0.312, 0.438, 0.562, 0.688, 0.812, 0.938],1.05,13.0,14.8)
    s.win(((-14.3,11.8),(-14.3,-8.8)),0.5,1.25,0.25,2.85,'door')
    s.box(-15.6,-14.3,-8.8,11.8,4.3,4.8,mat='trim')
    for t in (0.18,0.82): s.win(((-14.3,11.8),(-14.3,-8.8)),t,2.6,0.4,4.1,'door')
    # stage-3 materials/refinement
    s.band(-14.3,10,-8.8,11.8,14.6,15.2,mat='trim',off=0.14); s.band(-14.3,10,-8.8,11.8,8.6,9.0,mat='trim',off=0.09)
    s.chimney(4,6,15.8,17.6,w=1.0,mat='wall')

    # stage-5: brick piers w/ granite insets, cornice brackets, storefront entablature/columns, rear shed
    for v in (-6.35,-3.9,-1.45,1.0,3.45,5.9,8.35,10.8):
        s.box(-14.62,-14.28,v-0.34,v+0.34,4.8,14.6,mat='wall')  # west piers
        for h in (5.2,9.2,12.8): s.box(-14.78,-14.55,v-0.26,v+0.26,h,h+0.5,mat='trim')  # granite insets
    s.brackets(((-14.75,-8.8),(-14.75,11.8)),14.55,n=16); s.brackets(((-14.3,12.05),(10,12.05)),14.55,n=16)  # cornice brackets
    for v in (-7.5,-4.5,-1.5,1.5,4.5,7.5,10.5): s.column(-15.35,v,0,4.3,r=0.17,mat='trim')  # storefront columns
    s.box(-15.75,-14.25,-8.8,11.8,4.3,4.95,mat='trim')  # storefront entablature
    for t in (0.14,0.38,0.62,0.86): s.win(((-14.3,11.8),(-14.3,-8.8)),t,2.9,0.5,4.15)  # display windows
    for t in (0.1,0.3,0.5,0.7,0.9):  # segmental arches w/ keystones, floors 3-4 west + north
        s.win(((-14.3,11.8),(-14.3,-8.8)),t,1.25,9.4,12.0,'arch'); s.win(((-14.3,11.8),(-14.3,-8.8)),t,1.25,13.0,14.8,'arch')
        s.win(((-14.3,11.8),(10,11.8)),t,1.25,9.4,12.0,'arch')
    s.walls(6.5,10,-8.8,11.8,0,12.2,mat='trim'); s.box(6.3,10.2,-9.0,12.0,12.2,12.7,mat='roof')  # rear shed addition, distinct
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 15.2m flat from 4 stories; Overture height 17.0m.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
