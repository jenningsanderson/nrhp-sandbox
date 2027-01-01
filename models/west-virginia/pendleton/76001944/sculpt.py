#!/usr/bin/env python3
"""Old Judy Church (10 mi. S of Petersburg on U.S. 220, Petersburg).
Evidence: Log church 1836-38/1848, 24x28 ft, hewn white-pine logs 18in, eleven logs high (walls over 16 ft), one opening per side: 3x6 ft east door, c.3x4 ft window on each other elevation, 14 ft pine ceiling, gallery over entrance. Photo: dark horizontal log walls, steep gable, single multi-pane window centred in gable end, one side window.
MATCH: Dist 5.9 m score 34.1, 51.6 m2 footprint 9.5x5.5 m vs nomination 8.5x7.3 m: area close but ML outline too narrow/long (flagged shape mismatch); only candidate within 226 m, accepted provisionally, Stage-5: plan re-rooted to documented 24x28 ft within footprint anchor; shape mismatch vs ML outline remains.
Frame u at 161 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="76001944"; NAME='Old Judy Church'; GERS="d8bd5b8f-1626-4272-aaa5-0d55bb8ea18f"
ANG=161; EAVE=4.6; TOTAL=7.0
WALL=[0.42, 0.3, 0.2, 1]; ROOF=[0.3, 0.28, 0.26, 1]; ACCENT=[0.14, 0.16, 0.18, 1]; TEXTURE="board-and-batten"
ANCHOR=(-79.2183682, 38.86675425)
FOOTPRINTS=[
 {'gersId': 'd8bd5b8f-1626-4272-aaa5-0d55bb8ea18f', 'version': 4, 'outline': [[-79.2184301, 38.8667447], [-79.2183269, 38.8667171], [-79.2183063, 38.8667638], [-79.2184095, 38.8667914], [-79.2184301, 38.8667447]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import Builder, UVSculptor, footprint_from_wkb, install_panelization, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000092fd3dc2facd53c09c3d867df16e434092d56311f9cd53c026b1ff95f06e4340b0c0fcbaf8cd53c0a82dbf1df26e4340b0e8d66bfacd53c01eba4505f36e434092fd3dc2facd53c09c3d867df16e4340",-79.2183682,38.86675425)
T,_th=uv_transform(ANG)
install_panelization(Builder,[True,2.2])
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)

    # Stage-5 fix: re-rooted to documented 24x28 ft (7.32 x 8.53 m) plan
    # centred on footprint anchor; ML outline 9.5x5.5 m shape mismatch
    # remains flagged (footprint fit may stay <3 honestly).
    s.box(-4.27,4.27,-3.66,3.66,0,0.35,mat='trim')
    s.walls(-4.27,4.27,-3.66,3.66,0.35,4.6)
    s.roof_gable(-4.27,4.27,-3.66,3.66,4.6,7.0,axis='u',over=0.22)
    W(((4.27,-3.66),(4.27,3.66)),[0.5],0.91,0.35,2.18,'door')
    W(((-4.27,-3.66),(-4.27,3.66)),[0.5],0.91,1.6,2.82)
    W(((-4.27,3.66),(4.27,3.66)),[0.5],0.91,1.6,2.82)
    W(((4.27,-3.66),(-4.27,-3.66)),[0.5],0.91,1.6,2.82)
    for h in (0.8,1.25,1.7,2.15,2.6,3.05,3.5,3.95,4.35): s.band(-4.27,4.27,-3.66,3.66,h,h+0.09,mat='accent',off=0.04)
    # log banding continued across both gable triangles, narrowing to ridge
    for u in (-4.27,4.27):
        for h in (4.95,5.4,5.85,6.3):
            half=3.66*(7.0-h)/2.4
            s.seg((u,-half),(u,half),h,h+0.09,mat='accent',off=0.04)
    # door/window trim distinction: pale lintel strips over each opening
    s.seg((4.27,-0.55),(4.27,0.55),2.18,2.32,mat='trim',off=0.05)
    s.seg((-4.27,-0.55),(-4.27,0.55),2.82,2.96,mat='trim',off=0.05)
    s.seg((-0.55,3.66),(0.55,3.66),2.82,2.96,mat='trim',off=0.05)
    s.seg((0.55,-3.66),(-0.55,-3.66),2.82,2.96,mat='trim',off=0.05)
    s.steps(((4.27,-3.66),(4.27,3.66)),0.5,w=1.6,top=0.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.6 m / total 7.0 m from nomination description + photo proportion; Overture height 8.606249809265137 not used as eave.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=1,texture_from_stage=1,wall_color_from_stage=1))
if __name__=="__main__":
    main()
