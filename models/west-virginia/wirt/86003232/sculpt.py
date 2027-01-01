#!/usr/bin/env python3
"""Kanawha Hotel (111 Court St., Elizabeth).
Evidence: Log-core clapboard hotel: main pen 46'8x26 ft multi-story, 1870 frame additions 13x24 ft (2-story) and 24x12'6 1-story, 2-story front porch and 1-story side porch c.1870, standing-seam metal main roof, attic bedrooms. Photos: white clapboard, steep gable main block, full-width 2-story front porch with turned posts, lower rear additions, well pavilion SE (not modelled).
MATCH: Point-in-footprint + name-sim 0.79 score 109.7, 211 m2 footprint incl. additions; accepted.
Frame u at 158 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="86003232"; NAME='Kanawha Hotel'; GERS="8b4b1ba7-916b-4c69-84d2-0c7f99bd3286"
ANG=158; EAVE=6.0; TOTAL=9.2
WALL=[0.9, 0.88, 0.82, 1]; ROOF=[0.45, 0.47, 0.48, 1]; ACCENT=[0.25, 0.3, 0.32, 1]; TEXTURE="siding"
ANCHOR=(-81.3931835875, 39.064319437500004)
FOOTPRINTS=[
 {'gersId': '8b4b1ba7-916b-4c69-84d2-0c7f99bd3286', 'version': 2, 'outline': [[-81.3933773, 39.064345], [-81.3932041, 39.0642897], [-81.3931987, 39.0642998], [-81.3931322, 39.0642785], [-81.3931161, 39.0643088], [-81.3930599, 39.0642908], [-81.3930422, 39.0643241], [-81.3933382, 39.0644188], [-81.3933773, 39.064345]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import Builder, UVSculptor, footprint_from_wkb, install_panelization, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000489ffb172d5954c0a054fb743c884340cd8987412a5954c01e7c17a53a8843401a55e12a2a5954c0d611d1f93a8843404a80f513295954c000ab23473a884340fd416ed0285954c0296c50453b8843409ef7b5e4275954c083b751ae3a884340aabc789a275954c01deca8c53b8843401f51fc732c5954c0b09f0fe03e884340489ffb172d5954c0a054fb743c884340",-81.3931835875,39.064319437500004)
T,_th=uv_transform(ANG)
install_panelization(Builder,[True,2.2])
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)

    # Stage-5 judge fix: pen shrunk to documented 46'8x26 ft (14.2x7.9 m),
    # 2-story porch across the west gable front (short end, u=15.2 in frame),
    # 1-story side-porch return along the long side, additions tucked behind
    # the opposite end (offset in v, not a linear chain on the long facade).
    s.box(1.0,15.2,-4.7,3.2,0,0.45,mat='trim')  # foundation distinction
    s.walls(1.0,15.2,-4.7,3.2,0.45,6.0)  # log main pen 14.2x7.9
    s.roof_gable(1.0,15.2,-4.7,3.2,6.0,9.2,axis='u',over=0.35)
    s.walls(-3.2,1.0,-4.0,3.3,0,5.4)  # 1870 2-story addition 13x24 ft, behind pen
    s.roof_gable(-3.2,1.0,-4.0,3.3,5.4,7.6,axis='v',over=0.3)
    s.walls(-10.5,-3.2,-5.1,-1.3,0,3.2)  # 1-story addition 24x12'6, offset beside/behind
    s.roof_gable(-10.5,-3.2,-5.1,-1.3,3.2,4.9,axis='u',over=0.3)
    # 2-story front porch across gable front (7.9 m wide)
    s.box(15.2,17.1,-4.7,3.2,0,0.4,mat='trim'); s.box(15.2,17.1,-4.7,3.2,3.1,3.35,mat='trim')
    s.roof_shed_u(15.2,17.2,-4.7,3.2,6.1,5.5,over=0.15)
    for v in (-4.3,-2.2,0.0,2.8): s.column(16.9,v,0.4,3.1,r=0.09); s.column(16.9,v,3.35,5.55,r=0.08)
    s.rail(((16.95,-4.5),(16.95,3.0)),3.35,4.25,n=10)
    # 1-story side porch return (screened openings suggested by rail/posts)
    s.box(8.0,15.2,3.2,4.9,0,0.35,mat='trim')
    s.roof_shed_v(8.0,15.2,3.2,5.0,3.4,3.0,over=0.12)
    for u in (8.4,10.6,12.8,15.0): s.column(u,4.7,0.35,3.0,r=0.08)
    s.rail(((8.2,4.8),(15.0,4.8)),0.35,1.15,n=10)
    # gable front: door + windows, upper rhythm, attic gable window
    W(((15.2,-4.7),(15.2,3.2)),[0.22,0.78],1.0,0.9,2.8); W(((15.2,-4.7),(15.2,3.2)),[0.22,0.5,0.78],1.0,3.9,5.7)
    W(((15.2,-4.7),(15.2,3.2)),[0.5],1.2,0.4,2.9,'door')
    W(((15.2,-4.7),(15.2,3.2)),[0.5],0.85,6.7,8.2)
    W(((1.0,-4.7),(1.0,3.2)),[0.5],0.85,6.7,8.2)  # rear attic window
    # long elevations receding behind porch
    W(((1.0,3.2),(15.2,3.2)),[0.16,0.38,0.62,0.86],1.0,0.9,2.8); W(((1.0,3.2),(15.2,3.2)),[0.16,0.38,0.62,0.86],1.0,3.9,5.7)
    W(((1.0,-4.7),(15.2,-4.7)),[0.2,0.45,0.7,0.9],1.0,0.9,2.8); W(((1.0,-4.7),(15.2,-4.7)),[0.2,0.45,0.7,0.9],1.0,3.9,5.7)
    W(((-3.2,3.3),(1.0,3.3)),[0.5],0.95,0.9,2.7); W(((-3.2,3.3),(1.0,3.3)),[0.5],0.95,3.7,5.1)
    W(((-3.2,-4.0),(-3.2,3.3)),[0.3,0.7],0.95,0.9,2.7); W(((-3.2,-4.0),(-3.2,3.3)),[0.3,0.7],0.95,3.7,5.1)
    W(((-10.5,-1.3),(-3.2,-1.3)),[0.3,0.7],0.95,0.9,2.6); W(((-10.5,-5.1),(-10.5,-1.3)),[0.5],0.95,0.9,2.6)
    # standing-seam suggestion: thin roof-colour ribs are omitted; eave band instead
    s.band(1.0,15.2,-4.7,3.2,5.8,6.0,mat='trim',off=0.06)
    # contributing well pavilion SE (detached): 4 turned columns, pyramidal metal roof
    for du,dv in [(-1,-1),(1,-1),(1,1),(-1,1)]: s.column(-7.0+du*1.1,-8.6+dv*1.1,0,2.4,r=0.09)
    s.pyramid(-7.0,-8.6,1.55,1.55,2.4,3.7)
    s.box(-8.0,-6.0,-9.6,-7.6,0,0.75,mat='trim')  # well curb
    s.steps(((17.1,-4.7),(17.1,3.2)),0.5,w=2.2,top=0.4,n=3)
    # no chimneys: undocumented in Section 7/photos, removed stage 5
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.0 m / total 9.2 m from nomination description + photo proportion; Overture height 6.063747882843018 not used as eave.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=1,texture_from_stage=1,wall_color_from_stage=1))
if __name__=="__main__":
    main()
