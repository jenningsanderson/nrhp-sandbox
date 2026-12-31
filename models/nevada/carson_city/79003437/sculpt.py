#!/usr/bin/env python3
"""Ormsby-Rosser House (304 S. Minnesota St., Carson City).
Evidence: Ormsby-Rosser House, 304 S Minnesota (1862-63, N wing 1870). NPS Text Section 7 + Photos viewed. 1.5-story brick, faces E, original rectangular E-W axis + lean-to rear kitchen, 1.5-story N wing projecting 13 ft, pressed brick painted common bond, paired 6/6 first-level windows segmental heads/hood molds/brick bracket sills, E/N gable windows 8/8 with lancet panes + diamond light + label hood, granite foundation. Porch removed 1950s; S bay replaced by 1960 addition; rear carport/room recent - flagged, simplified.
MATCH: Top score 90, point-in-footprint, margin 52.9; adjacent 95b474a7 N is duplicate-adjacent fragment, rejected. Footprint 269 m2.
Frame u at 0 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="79003437"; NAME="Ormsby-Rosser House"; GERS="81ae5b28-4d3c-4a9e-b39c-ee1bc24484f8"
ANG=0; EAVE=4.6; TOTAL=7.6
WALL=[0.7, 0.46, 0.38, 1]; ROOF=[0.42, 0.38, 0.34, 1]; ACCENT=[0.28, 0.22, 0.18, 1]; TEXTURE="brick"
ANCHOR=(-119.770629,39.162176)
FOOTPRINTS=[
 {'gersId': '81ae5b28-4d3c-4a9e-b39c-ee1bc24484f8', 'version': 2, 'outline': [[-119.770699, 39.162276], [-119.770699, 39.162076], [-119.770559, 39.162076], [-119.770559, 39.162276], [-119.770699, 39.162276]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000d503e62153f15dc07d76c075c5944340d503e62153f15dc0b6bb07e8be944340dd28b2d650f15dc0b6bb07e8be944340dd28b2d650f15dc07d76c075c5944340d503e62153f15dc07d76c075c5944340",-119.770629,39.162176)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)
    # Round 1: footprint lock + massing
    s.box(-6.4,6.4,-11.4,11.4,0,0.55,mat='trim')
    s.walls(-6,6,-10.5,2.5,0.55,4.6)  # original block (E front u=6)
    s.walls(-2,6,2.5,10.8,0.55,4.6)  # 1870 N wing
    s.roof_gable(-6,6,-10.5,4.0,4.6,7.6,axis='u',over=0.45)  # stage 5: clean N-wing junction
    s.roof_gable(-2,6,2.5,10.8,4.6,7.3,axis='v',over=0.5)
    s.walls(-9.0,-6,-8.5,-2.5,0.55,3.4)  # rear lean-to kitchen W
    s.roof_shed_u(-9.0,-6,-8.5,-2.5,3.4,4.2,over=0.3)
    # Round 2: openings / identity features
    W((6,-10.5),(6,10.8),[0.10,0.16,0.34,0.40,0.60,0.66,0.84,0.90],0.85,1.25,3.7,'arch')  # paired segmental windows
    W((6,-10.5),(6,2.5),[0.47],1.2,0.65,3.4,'door')
    W((-6,-10.5),(6,-10.5),[0.25,0.55,0.85],1.0,1.25,3.7,'arch')
    W((6,10.8),(-2,10.8),[0.3,0.7],1.0,1.25,3.7,'arch')
    W((-2,10.8),(-2,2.5),[0.3,0.7],1.0,1.25,3.7,'arch')
    s.win(((6,-10.5),(6,2.5)),0.5,0.95,5.0,6.7,'gothic')  # E gable lancet/diamond approx
    s.win(((6,10.8),(-2,10.8)),0.5,0.95,5.0,6.5,'gothic')  # N gable window
    s.steps(((6,-10.5),(6,2.5)),0.47,w=2.0,top=0.55,n=2)
    # Round 3: materials / refinement (candidate, pending judge)
    s.band(-6,6,-10.5,2.5,4.25,4.6,mat='trim',off=0.11); s.band(-2,6,2.5,10.8,4.25,4.6,mat='trim',off=0.11)
    s.chimney(0,-4,6.8,8.4,0.8,mat='accent'); s.chimney(2,6.5,6.5,8.1,0.8,mat='accent')
    # Stage 5: hood molds + brick bracket sills (E pairs), gable diamond lights,
    # roof-junction flashing. 1960 S-bay addition/rear carport NOT modelled (labelled).
    s.seg((6,-10.5),(6,10.8),3.75,3.95,mat='trim',off=0.09)  # hood-mold band E
    s.seg((6,-10.5),(6,10.8),1.02,1.2,mat='trim',off=0.09)  # bracket-sill band E
    for v in (-7.73,-2.62,2.84,8.04):
        for dv in (-0.45,0.45): s.box(6.0,6.22,v+dv-0.14,v+dv+0.14,0.72,1.02,mat='trim')
    s.win(((6,-10.5),(6,2.5)),0.5,0.6,6.75,7.35,'disc')  # E gable diamond light
    s.win(((6,10.8),(-2,10.8)),0.5,0.6,6.55,7.1,'disc')  # N gable diamond light
    s.box(-2.2,6.2,2.32,2.62,4.58,4.84,mat='trim')  # junction flashing/eave
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.6 m / ridge 7.6 m 1.5-story gable photo proportion; Overture 3.76 m ML rejected.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
