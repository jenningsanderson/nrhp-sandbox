#!/usr/bin/env python3
"""Nishnabotna Ferry House, W. Minnesota St. Lewis (00001676).
Section 7 read: c.1857 Greek Revival 24x26 ft 1.5-story wood house, horizontal drop siding, plain milled surrounds/corner boards/fascia, sandstone foundation, corrugated metal roof over wood shingles, small dormer on west side (may be later), south door arched top, twelve-pane double-hung window north upstairs, entry stoop south now gone. Photos viewed (mostly interiors; exteriors show weathered siding, steep gable, dormer). Named Overture candidate 'Ferry House / Mormon Crossing' 68.8 m2 matches 24x26 ft plan.
u east, v north (m); sculpt origin = footprint ring vertex-mean anchor.
No arguments; writes candidate.gltf beside itself. No generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': 'baf23b6e-7bbb-4152-98f6-fdde2e05290f', 'version': 1, 'outline': [[-95.0939501, 41.3083975], [-95.0939528, 41.3083311], [-95.0938415, 41.3083286], [-95.0938388, 41.308395], [-95.0939501, 41.3083975]]},
]
import sys
from pathlib import Path
REF="00001676"; NAME="Nishnabotna Ferry House"; GERS="baf23b6e-7bbb-4152-98f6-fdde2e05290f"
EAVE=3.4; TOTAL=6.2
WALL=[0.82, 0.78, 0.68, 1]; ROOF=[0.45, 0.42, 0.4, 1]; ACCENT=[0.25, 0.3, 0.32, 1]; TEXTURE="clapboard"
ANCHOR=(-95.09389580, 41.30836305)
WKB="010300000001000000050000002ebd474703c657c08655bc9179a7444087d79a5203c657c07b6bbb6477a744407c60c77f01c657c0f3b5c24f77a744402346747401c657c0fd9fc37c79a744402ebd474703c657c08655bc9179a74440"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(0)
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4)
    s.B.c=s.T(0,0)
    s.walls(-4.6,4.6,-3.7,3.7,0,3.4)
    s.roof_gable(-4.6,4.6,-3.7,3.7,3.4,6.2,axis="v",over=0.35)  # ridge N-S, gables N/S, corrugated metal
    s.box(-4.75,4.75,-3.85,3.85,0,0.55,mat="trim")  # sandstone foundation
    S=((-4.6,-3.7),(4.6,-3.7)); N=((4.6,3.7),(-4.6,3.7)); W=((-4.6,3.7),(-4.6,-3.7)); E=((4.6,-3.7),(4.6,3.7))
    s.win(S,0.5,1.05,0.25,2.55,kind="arch")  # arched-top south door
    for seg,ts in [(S,[0.2,0.8]),(N,[0.25,0.75]),(W,[0.3,0.7]),(E,[0.3,0.7])]:
        for t in ts: s.win(seg,t,0.85,1.05,2.75)
    s.win(N,0.5,0.8,3.9,5.2)  # twelve-pane north upstairs window in gable
    s.win(S,0.5,0.8,3.9,5.2)
    s.dormer(-4.35,0,"W",3.55,w=1.1,h=1.25,depth=1.5)  # small west dormer
    for u in (-4.62,4.62):
        for v in (-3.72,3.72): s.box(u-0.09,u+0.09,v-0.09,v+0.09,0.5,3.4,mat="trim")  # plain corner boards
    s.band(-4.6,4.6,-3.7,3.7,3.18,3.42,off=0.1)  # plain fascia
    return s.B.g
if __name__=="__main__":
    spec=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"hand-sculpted from nomination/photos; see README",photo_credit="NRHP nomination Photos PDF")
    print(write_model(spec,build(),HERE,"candidate",stage=3,texture_from_stage=3,wall_color_from_stage=3,extras={"held": True, "stage": 3, "status": "held-pending-independent-judge", "footprint_problem": "none"}))
