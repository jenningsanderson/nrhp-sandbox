#!/usr/bin/env python3
"""Hamilton, Martin, House (WV 39, Summersville).
Evidence: One-story farmhouse 1893, clapboard, corrugated metal intersecting gables, stone/brick piers with lattice crawl-space, south front off-centre gable and centred shed-roof porch with cut-out rail and four posts, two porch doors flanking 6/6 window, 2/2 pair on east gable, small brick chimney, rear off-centre gable and recessed porch, 1936 eight-foot east addition. Photos: long white 1-story house, front porch, cross gable left, metal roof.
MATCH: Dist 2.3 m score 37.7, 147.9 m2 irregular footprint incl. porch/addition; accepted.
Frame u at 9 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="99001403"; NAME='Hamilton, Martin, House'; GERS="b0435059-ecd0-42d3-8eb0-38b65c3663f9"
ANG=9; EAVE=3.3; TOTAL=5.6
WALL=[0.92, 0.9, 0.84, 1]; ROOF=[0.62, 0.64, 0.63, 1]; ACCENT=[0.18, 0.22, 0.25, 1]; TEXTURE="siding"
ANCHOR=(-80.86001258, 38.2873648)
FOOTPRINTS=[
 {'gersId': 'b0435059-ecd0-42d3-8eb0-38b65c3663f9', 'version': 2, 'outline': [[-80.8599435, 38.2873527], [-80.8598949, 38.2873586], [-80.8599083, 38.2874265], [-80.8600722, 38.2874065], [-80.8600682, 38.2873867], [-80.8601139, 38.2873811], [-80.860105, 38.2873359], [-80.8600421, 38.2873436], [-80.8600379, 38.2873222], [-80.8599398, 38.2873342], [-80.8599435, 38.2873527]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import Builder, UVSculptor, footprint_from_wkb, install_panelization, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b000000193a7650093754c06a7528f9c7244340d25f9e84083754c0b79ca62ac8244340c683d2bc083754c07bc03c64ca244340b9cc446c0b3754c0341477bcc924434018d57d5b0b3754c016e75e16c924434071d52b1b0c3754c087fe64e7c82443401288d7f50b3754c0bebb3a6cc7244340b92b05ee0a3754c0825bd2acc7244340837467dc0a3754c017354ef9c6244340d861f140093754c0db02f85dc7244340193a7650093754c06a7528f9c7244340",-80.86001258,38.2873648)
T,_th=uv_transform(ANG)
install_panelization(Builder,[True,2.2])
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)

    s.box(-8.5,10.1,-4.3,5.4,0,0.55,mat='trim')
    s.walls(-8.5,10.1,-2.2,5.4,0.55,3.3)
    s.roof_gable(-8.5,10.1,-2.2,5.4,3.3,5.6,axis='u',over=0.35)
    s.walls(-4.4,-0.5,-4.3,-2.2,0.55,3.3)
    s.roof_gable(-4.4,-0.5,-4.3,1.5,3.3,5.2,axis='v',over=0.25)
    s.box(-2.9,5.8,-4.3,-2.2,0.55,0.85,mat='trim'); s.roof_shed_v(-2.9,5.8,-4.45,-2.1,3.15,2.75,over=0.12)
    for u in (-2.5,0.5,3.0,5.5): s.column(u,-4.15,0.85,2.8,r=0.09)
    W(((-2.9,-2.2),(5.8,-2.2)),[0.5],0.95,1.2,2.7); W(((-2.9,-2.2),(5.8,-2.2)),[0.18,0.82],1.0,0.85,2.9,'door')
    W(((-8.5,-2.2),(-4.4,-2.2)),[0.5],0.95,1.2,2.7); W(((5.8,-2.2),(10.1,-2.2)),[0.5],0.95,1.2,2.7)
    W(((10.1,-2.2),(10.1,5.4)),[0.35,0.65],0.85,1.2,2.7); W(((-8.5,5.4),(-8.5,-2.2)),[0.5],0.95,1.2,2.7)
    W(((-8.5,5.4),(10.1,5.4)),[0.2,0.45,0.7,0.9],0.95,1.2,2.7)
    s.rail(((-2.9,-4.25),(5.8,-4.25)),0.85,1.7,n=16)
    s.chimney(2.2,1.6,4.2,6.3,w=0.65)
    s.band(-8.5,10.1,-2.2,5.4,0.55,0.85,mat='accent',off=0.05)
    s.steps(((-2.9,-4.3),(5.8,-4.3)),0.5,w=1.8,top=0.85,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 3.3 m / total 5.6 m from nomination description + photo proportion; Overture height 3.9935824871063232 not used as eave.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=1,texture_from_stage=1,wall_color_from_stage=1))
if __name__=="__main__":
    main()
