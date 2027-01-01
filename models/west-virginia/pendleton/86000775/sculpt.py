#!/usr/bin/env python3
"""Pendleton County Poor Farm (US 220, Upper Tract).
Evidence: County poor farm house c.1900, long seven-bay frame structure with hipped roof, American foursquare-derived multi-unit dwelling, standing-seam metal roof, concrete foundation, attached superintendent's house connected by porch. Photos distant: long white 2-story block on hill, hip roof, regular windows, smaller attached house at end.
MATCH: Point-in-footprint score 90, 519.9 m2 very long 44.7 m trace = poor house + superintendent house + porch merged (flagged); modelled as two volumes with connecting porch.
Frame u at 97 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="86000775"; NAME='Pendleton County Poor Farm'; GERS="a6d31536-e2d3-4888-a39a-53313dfac053"
ANG=97; EAVE=6.4; TOTAL=9.0
WALL=[0.9, 0.87, 0.8, 1]; ROOF=[0.58, 0.6, 0.59, 1]; ACCENT=[0.2, 0.23, 0.25, 1]; TEXTURE="siding"
ANCHOR=(-79.2871835, 38.749886133333334)
FOOTPRINTS=[
 {'gersId': 'a6d31536-e2d3-4888-a39a-53313dfac053', 'version': 2, 'outline': [[-79.2871799, 38.7500592], [-79.2872965, 38.7500476], [-79.2872312, 38.7496471], [-79.2870919, 38.7496609], [-79.2871394, 38.7499521], [-79.2871621, 38.7499499], [-79.2871799, 38.7500592]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import Builder, UVSculptor, footprint_from_wkb, install_panelization, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000700000063a4cd2761d253c02f089bf00160434056f0db1063d253c0be384c8f016043400399f8fe61d253c04705a96ff45f4340935cb4b65fd253c0834b6ce3f45f43402819ef7d60d253c084882f6efe5f4340a50925dd60d253c0b911bb5bfe5f434063a4cd2761d253c02f089bf001604340",-79.2871835,38.749886133333334)
T,_th=uv_transform(ANG)
install_panelization(Builder,[True,2.2])
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)

    # Stage-5: seven-bay front restored (door in centre bay), main block
    # shortened within merged trace, superintendent volume shortened and
    # lowered, connecting porch subordinate, chimneys verified against
    # distant photo (one, on smaller house) -- other two removed.
    # Merged footprint: sub-volumes only, fit may stay <3 honestly.
    s.box(-21.5,16.5,-4.7,7.5,0,0.6,mat='trim')
    s.walls(-21.5,5.5,-4.7,7.5,0.6,6.4)
    s.roof_hip(-21.5,5.5,-4.7,7.5,6.4,9.0,inset=4.2,over=0.4)
    s.walls(8.5,16.5,-1.7,6.5,0.6,5.2)
    s.roof_hip(8.5,16.5,-1.7,6.5,5.2,7.2,inset=2.6,over=0.35)
    s.box(5.5,8.5,0.5,5.5,0.6,0.95,mat='trim'); s.roof_shed_u(5.4,8.6,0.4,5.6,3.4,3.4,over=0.12)
    for v in (0.9,3.0,5.1): s.column(7.0,v,0.95,3.25,r=0.1)
    s.rail(((7.0,0.7),(7.0,5.3)),0.95,1.8,n=8)
    bays=[(i+0.5)/7 for i in range(7)]
    W(((-21.5,7.5),(5.5,7.5)),[bays[i] for i in (0,1,2,4,5,6)],0.95,1.4,3.7)
    W(((-21.5,7.5),(5.5,7.5)),bays,0.9,4.3,6.0)
    W(((-21.5,7.5),(5.5,7.5)),[0.5],1.25,0.6,3.5,'door')
    W(((5.5,-4.7),(-21.5,-4.7)),bays,0.95,1.4,3.7); W(((5.5,-4.7),(-21.5,-4.7)),bays,0.9,4.3,6.0)
    W(((8.5,6.5),(16.5,6.5)),[0.25,0.55,0.85],0.9,1.4,3.4); W(((8.5,6.5),(16.5,6.5)),[0.25,0.55,0.85],0.85,3.9,5.0)
    W(((16.5,-1.7),(16.5,6.5)),[0.35,0.7],0.9,1.4,3.4); W(((-21.5,7.5),(-21.5,-4.7)),[0.35,0.7],0.95,1.4,3.7)
    W(((-21.5,7.5),(-21.5,-4.7)),[0.35,0.7],0.9,4.3,6.0)
    s.band(-21.5,5.5,-4.7,7.5,6.1,6.4,mat='trim',off=0.07); s.band(8.5,16.5,-1.7,6.5,4.95,5.2,mat='trim',off=0.07)
    s.chimney(12.5,2.4,6.0,8.0,w=0.8)
    s.steps(((-21.5,7.5),(5.5,7.5)),0.5,w=2.2,top=0.6,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.4 m / total 9.0 m from nomination description + photo proportion; Overture height 2.790339469909668 not used as eave.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=1,texture_from_stage=1,wall_color_from_stage=1))
if __name__=="__main__":
    main()
