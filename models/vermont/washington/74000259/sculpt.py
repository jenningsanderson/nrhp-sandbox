#!/usr/bin/env python3
"""Athenwood and Thomas W. Wood Studio (74000259), Montpelier, Washington County, VT.
Evidence: Athenwood: small 1.5-story Rural Gothic cottage, flat stone slab foundation, board-and-batten sheathing, enclosed entrance porch projecting from east front suggesting cruciform plan, window bay truncating northern front corner (nomination description).
Evidence: Three large gables (front and each side) dominate silhouette; asphalt shingle roof; originally four-gabled cupola at gable intersection; wings north and south at rear.
Evidence: Diamond-paned double-hung windows, French doors to porch roof, carved ogee hoodmoulds. Thomas W. Wood Studio is second small structure; footprint modelled is Athenwood, studio not separately footprinted.
Match: reassigned-assumptive: nearest footprint 3727fef2 at 12.7m, 91m2, tall height 10.9m matching steep-gabled cottage; larger 242m2 candidate 27.9m rejected as merged/neighbour. Chosen 3727fef2-cf80-4c08-a247-12a9b4674e64 score 27.3 dist 12.7m.
Footprint problem: two-structure nomination, only Athenwood modelled; studio footprint not defensibly separable, flagged
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 71.1 deg.
No procedural generator; explicit dimensions from evidence above. Stage-5 fix round addressing the independent stage-3 judge's largest discrepancy (see JUDGE.md); pending independent re-judge, no score claimed."""
import sys
from pathlib import Path
REF="74000259"; NAME='Athenwood and Thomas W. Wood Studio'; GERS="3727fef2-cf80-4c08-a247-12a9b4674e64"
ANG=71.1; EAVE=4.8; TOTAL=8.6
WALL=[0.62, 0.5, 0.38]; ROOF=[0.36, 0.34, 0.32]; ACCENT=[0.18, 0.22, 0.26]; TEXTURE="board"
ANCHOR=(-72.5790028, 44.25598255)
FOOTPRINTS=[
 {'gersId': '3727fef2-cf80-4c08-a247-12a9b4674e64', 'version': 2, 'outline': [[-72.5790144, 44.2559766], [-72.579061, 44.255988], [-72.5790803, 44.2559476], [-72.5789634, 44.255919], [-72.5789137, 44.2560235], [-72.578984, 44.2560406], [-72.5790144, 44.2559766]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder
PANEL=[True,1.8]; install_panelization(Builder,PANEL)  # panelized walls/openings: painter renderers mis-sort single-quad walls over windows
PTS=footprint_from_wkb("0103000000010000000700000070fa69920e2552c048c55ad7c3204640e658de550f2552c09015fc36c42046408190d1a60f2552c0aebe15e4c22046402f2581bc0d2552c067b62bf4c1204640352d0cec0c2552c0f4c0c760c5204640113ae8120e2552c05fb939f0c520464070fa69920e2552c048c55ad7c3204640",-72.5790028,44.25598255)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.8)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # stage-1 massing/footprint lock
    s.walls(-5.7,6.6,-5.3,4.6,0,4.8)
    s.roof_gable(-5.7,6.6,-5.3,4.6,4.8,8.6,axis='u',over=0.45)  # steep main gable, gable ends read
    s.roof_gable(-1.2,6.6,-5.3,4.6,4.8,8.9,axis='v',over=0.45)  # intersecting front cross-gable
    # stage-2 identity/openings
    W(((-5.7,-5.3),(6.6,-5.3)),[0.167, 0.5, 0.833],1.05,1.0,3.2)
    W(((6.6,4.6),(-5.7,4.6)),[0.167, 0.5, 0.833],1.05,1.0,3.2)
    W(((-5.7,4.6),(-5.7,-5.3)),[0.167, 0.5, 0.833],1.05,1.0,3.2)
    W(((6.6,-5.3),(6.6,4.6)),[0.167, 0.5, 0.833],1.05,1.0,3.2)
    W(((-5.7,-5.3),(6.6,-5.3)),[0.167, 0.5, 0.833],1.05,3.8,4.6)
    W(((6.6,4.6),(-5.7,4.6)),[0.167, 0.5, 0.833],1.05,3.8,4.6)
    W(((-5.7,4.6),(-5.7,-5.3)),[0.167, 0.5, 0.833],1.05,3.8,4.6)
    W(((6.6,-5.3),(6.6,4.6)),[0.167, 0.5, 0.833],1.05,3.8,4.6)
    s.win(((6.6,-5.3),(6.6,4.6)),0.5,1.25,0.25,2.85,'door')
    s.box(6.6,8.7,-1.7,1.7,0,3.3,mat='wall'); s.roof_gable(6.5,8.8,-1.9,1.9,3.3,4.9,axis='u',over=0.25)  # enclosed entrance porch, gabled
    s.win(((8.7,1.7),(8.7,-1.7)),0.5,1.2,0.25,2.8,'door')
    for t in (0.25,0.75): s.win(((8.7,1.7),(8.7,-1.7)),t,0.85,1.0,2.9,'disc')  # diamond-pane suggestion
    for t in (0.22,0.78): s.win(((6.6,4.6),(6.6,-5.3)),t,1.2,0.8,4.4)
    s.win(((6.6,4.6),(6.6,-5.3)),0.5,1.1,3.6,5.6,'door')
    # stage-3 materials/refinement
    s.band(-5.7,6.6,-5.3,4.6,4.45,4.8,mat='trim',off=0.09); s.chimney(-3,0,7.8,9.4,w=0.7,mat='wall')
    s.box(-0.95,0.95,-0.95,0.95,8.2,9.9,mat='trim'); s.roof_gable(-1.1,1.1,-1.1,1.1,9.9,10.9,axis='u',over=0.15); s.roof_gable(-1.1,1.1,-1.1,1.1,9.9,10.9,axis='v',over=0.15)  # four-gabled cupola
    s.cone(0,0,0.28,10.8,11.7,mat='roof',seg=8)

    # stage-5: corner window bay truncating northern front corner + ogee hoodmoulds
    s.prism([(5.4,4.6),(7.1,4.6),(7.1,3.1),(6.6,2.4),(5.4,2.9)],0,3.5,mat='wall',cap='roof')
    s.win(((7.1,4.6),(7.1,3.1)),0.5,1.0,0.9,3.1,'disc'); s.win(((5.4,4.6),(7.1,4.6)),0.5,1.0,0.9,3.1,'disc')
    for v in (-3.2,0,3.2):
        s.box(6.55,6.85,v-0.75,v+0.75,3.35,3.62,mat='trim'); s.win(((6.6,4.6),(6.6,-5.3)),(v+5.3)/9.9,0.95,1.0,3.25,'gothic')
    s.band(-5.7,6.6,-5.3,4.6,0,0.45,mat='trim',off=0.08)  # stone slab foundation
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.8m/gable top 8.6m, cupola to 10.6m; Overture height 10.9m.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
