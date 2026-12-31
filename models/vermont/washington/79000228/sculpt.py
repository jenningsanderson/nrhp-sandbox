#!/usr/bin/env python3
"""Colby Mansion (79000228), Waterbury, Washington County, VT.
Evidence: Colby Mansion: large nearly cubical frame house, clapboard, two stories on stone foundation covered in pressed metal, three bays front, two deep, shallow hipped slate roof pierced at apex by single chimney (nomination description).
Evidence: Central entrance one-story one-bay porch, turned balusters, fluted square posts, bracketed cornice; projecting second-story bay above entry with pedimented gable; semi-hexagonal one-story bay windows on side facades.
Evidence: Lavish Victorian applied detail, bracketed main cornice, wooden quoins, 1/1 windows with segmental-arch caps.
Match: confident (point-in-footprint, score 90). Chosen 07f1f327-5c78-45ba-82be-422f8b842479 score 90.0 dist 0.0m.
Footprint problem: footprint 19.6x11m elongated vs cubical description; modelled full footprint, flagged
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -46.2 deg.
No procedural generator; explicit dimensions from evidence above. Stage-5 fix round addressing the independent stage-3 judge's largest discrepancy (see JUDGE.md); pending independent re-judge, no score claimed."""
import sys
from pathlib import Path
REF="79000228"; NAME='Colby Mansion'; GERS="07f1f327-5c78-45ba-82be-422f8b842479"
ANG=-46.2; EAVE=7.2; TOTAL=9.6
WALL=[0.42, 0.38, 0.32]; ROOF=[0.38, 0.4, 0.44]; ACCENT=[0.18, 0.22, 0.26]; TEXTURE="clapboard"
ANCHOR=(-72.742769875, 44.34968979999999)
FOOTPRINTS=[
 {'gersId': '07f1f327-5c78-45ba-82be-422f8b842479', 'version': 2, 'outline': [[-72.7428044, 44.3497874], [-72.7429045, 44.3497193], [-72.7427353, 44.3495922], [-72.7426353, 44.3496603], [-72.7428044, 44.3497874]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder
PANEL=[True,1.8]; install_panelization(Builder,PANEL)  # panelized walls/openings: painter renderers mis-sort single-quad walls over windows
PTS=footprint_from_wkb("01030000000100000005000000cb54771b8a2f52c0c4c661d5c52c464047e350bf8b2f52c0d7231e9ac32c46406dc5a3f9882f52c0e5f7ec6fbf2c4640bb963556872f52c0d29a30abc12c4640cb54771b8a2f52c0c4c661d5c52c4640",-72.742769875,44.34968979999999)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.8)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # stage-5 cubical plan: 3 bays front, 2 deep, shallow hip, apex chimney
    s.walls(-6.6,6.6,-5.6,5.6,0,7.2); s.roof_hip(-6.6,6.6,-5.6,5.6,7.2,9.7,4.6)
    for h0,h1 in ((1.0,3.3),(4.4,6.7)):
        W(((-6.6,-5.6),(6.6,-5.6)),[0.18,0.82],1.1,h0,h1); W(((6.6,5.6),(-6.6,5.6)),[0.18,0.5,0.82],1.1,h0,h1)
        W(((-6.6,5.6),(-6.6,-5.6)),[0.28,0.72],1.05,h0,h1); W(((6.6,-5.6),(6.6,5.6)),[0.28,0.72],1.05,h0,h1)
    s.win(((-6.6,-5.6),(6.6,-5.6)),0.5,1.3,0.25,2.95,'door')
    s.box(-1.9,1.9,-7.4,-5.6,0,0.35,mat='trim'); s.box(-2.0,2.0,-7.5,-5.5,3.45,3.85,mat='roof')  # entrance porch
    for u in (-1.75,1.75): s.column(u,-7.25,0.35,3.45,r=0.16)
    s.rail(((-1.9,-7.35),(1.9,-7.35)),0.4,1.2,n=8); s.brackets(((-2.0,-7.55),(2.0,-7.55)),3.45,n=6)
    s.box(-2.3,2.3,-6.9,-5.6,3.85,7.05,mat='wall'); s.roof_gable(-2.3,2.3,-7.0,-5.5,7.05,8.35,axis='v',over=0.2)  # projecting 2nd-story entry bay, pedimented
    s.win(((-2.3,-6.9),(2.3,-6.9)),0.5,2.3,4.5,6.7)
    for sx in (-1,1):  # semi-hexagonal one-story side bays
        x0=sx*6.6; pts=[(x0,-2.3),(x0+sx*1.15,-1.5),(x0+sx*1.45,0),(x0+sx*1.15,1.5),(x0,2.3)]
        s.prism(pts,0.35,3.8,mat='wall',cap='roof')
        s.win(((x0+sx*1.45,0),(x0+sx*1.15,1.5)),0.5,0.9,1.0,3.3); s.win(((x0+sx*1.15,-1.5),(x0+sx*1.45,0)),0.5,0.9,1.0,3.3)
    for (u,v) in ((-6.6,-5.6),(6.6,-5.6),(-6.6,5.6),(6.6,5.6)):  # wooden quoins
        for h in (0.6,2.6,4.6): s.box(u-0.34,u+0.34,v-0.34,v+0.34,h,h+1.2,mat='trim')
    s.band(-6.6,6.6,-5.6,5.6,6.7,7.2,mat='trim',off=0.14)
    s.brackets(((-6.6,-5.8),(6.6,-5.8)),6.7,n=12); s.brackets(((-6.6,5.8),(6.6,5.8)),6.7,n=12)  # bracketed cornice
    s.chimney(0,0,9.3,11.1,w=0.95,mat='wall'); s.band(-6.6,6.6,-5.6,5.6,0,0.8,mat='trim',off=0.08)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.2m/hip top 9.6m; Overture height 5.9m.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
