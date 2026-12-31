#!/usr/bin/env python3
"""Woodbury Town Hall (95000296), Woodbury, Washington County, VT.
Evidence: Woodbury Town Hall 1842: vernacular Greek Revival one-story gable-front clapboarded structure c.30ft front x 40ft side, 2x4 bays, sheet-metal shallow roof, pedimented gable front with triangular louvered fan, two paneled entrance doors front east facade (Section 7).
Evidence: Wide corner boards, heavy pediment trim, concrete steps at each entrance, later rear kitchen ell / shed-roof projection along rear wall.
Evidence: Footprint 15.3x10.6m includes rear ell; main hall modelled full footprint.
Match: confident (named Woodbury Town Hall, 2.8m, score 62.2). Chosen 3fa68b7a-2148-4fab-a05f-1b904bcdf45c score 62.2 dist 2.8m.
Footprint problem: none major; Overture height 2.65m is ML under-read
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 9.0 deg.
No procedural generator; explicit dimensions from evidence above. Stage-5 fix round addressing the independent stage-3 judge's largest discrepancy (see JUDGE.md); pending independent re-judge, no score claimed."""
import sys
from pathlib import Path
REF="95000296"; NAME='Woodbury Town Hall'; GERS="3fa68b7a-2148-4fab-a05f-1b904bcdf45c"
ANG=9.0; EAVE=4.6; TOTAL=7.6
WALL=[0.94, 0.92, 0.87]; ROOF=[0.55, 0.57, 0.58]; ACCENT=[0.18, 0.22, 0.26]; TEXTURE="clapboard"
ANCHOR=(-72.41550888333333, 44.44079034999999)
FOOTPRINTS=[
 {'gersId': '3fa68b7a-2148-4fab-a05f-1b904bcdf45c', 'version': 2, 'outline': [[-72.4155483, 44.4408025], [-72.4155893, 44.4407979], [-72.4155731, 44.4407258], [-72.4153839, 44.4407474], [-72.4154052, 44.4408427], [-72.4155535, 44.4408258], [-72.4155483, 44.4408025]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder
PANEL=[True,1.8]; install_panelization(Builder,PANEL)  # panelized walls/openings: painter renderers mis-sort single-quad walls over windows
PTS=footprint_from_wkb("01030000000100000007000000239ae557981a52c05dbf60376c3846405204dd03991a52c09f52ca106c3846403b66eabf981a52c071c0f8b3693846403c725aa6951a52c005662a696a384640a725b1ff951a52c0159799886d384640410fb56d981a52c0d41dd5fa6c384640239ae557981a52c05dbf60376c384640",-72.41550888333333,44.44079034999999)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.8)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # stage-5: c.30x40ft hall, shallow sheet-metal roof, rear ell distinct
    s.walls(-3.0,9.1,-5.6,4.4,0,4.6); s.roof_gable(-3.0,9.1,-5.6,4.4,4.6,6.55,axis='u',over=0.45)
    s.walls(-6.2,-3.0,-4.6,3.4,0,3.4); s.roof_shed_u(-6.2,-3.0,-4.6,3.4,3.1,4.1)  # rear kitchen ell
    for t in (0.16,0.39,0.62,0.85):  # four-bay sides
        s.win(((-3.0,-5.6),(9.1,-5.6)),t,1.1,1.1,3.6); s.win(((9.1,4.4),(-3.0,4.4)),t,1.1,1.1,3.6)
    for t in (0.32,0.68):  # paired entrance doors, pedimented front (+u)
        s.win(((9.1,4.4),(9.1,-5.6)),t,1.2,0.25,3.15,'door')
        s.steps(((9.1,4.4),(9.1,-5.6)),t,w=1.9,top=0.45,n=3)
    s.win(((9.1,4.4),(9.1,-5.6)),0.5,1.5,4.85,6.05,'disc')  # triangular louvered fan suggestion
    s.box(9.05,9.45,-2.1,0.9,4.55,4.85,mat='trim')  # heavy pediment trim
    for v in (-5.6,4.4): s.box(8.85,9.35,v-0.28,v+0.28,0,4.6,mat='trim')  # wide corner boards
    for v in (-5.6,4.4): s.box(-3.25,9.35,v-0.16,v+0.16,4.25,4.62,mat='trim')  # heavy eave trim
    W(((-6.2,3.4),(-6.2,-4.6)),[0.3,0.7],0.95,1.0,2.8)
    s.band(-3.0,9.1,-5.6,4.4,0,0.55,mat='trim',off=0.08)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.6m/ridge 7.6m tall one story from photos/text.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
