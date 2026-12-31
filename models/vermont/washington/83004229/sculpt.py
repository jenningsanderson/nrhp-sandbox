#!/usr/bin/env python3
"""Allenwood Farm (83004229), Plainfield, Washington County, VT.
Evidence: Allenwood Farm: 1827 brick Classic Cottage farmhouse, 5x3 bays, 1.5 stories, eaves-front gable roof, recessed smaller wood-frame wing east with yet smaller clapboarded section (Section 7).
Evidence: Wing log construction under clapboard, wraparound Queen Anne porch with turned posts; farm outbuildings/barn separate, not modelled.
Evidence: Footprint square 11.8m matches main brick block; wing modelled projecting east beyond footprint, flagged.
Match: reassigned-assumptive: nearest footprint c1a26c3b at 20.3m, square plan matching 5x3-bay cottage; second candidate 66m2 rejected. Chosen c1a26c3b-b3e2-4e4a-a4ec-0776a6292b1e score 19.7 dist 20.3m.
Footprint problem: weak score (19.7); wing outside footprint, flagged
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 81.0 deg.
No procedural generator; explicit dimensions from evidence above. Stage-5 fix round addressing the independent stage-3 judge's largest discrepancy (see JUDGE.md); pending independent re-judge, no score claimed."""
import sys
from pathlib import Path
REF="83004229"; NAME='Allenwood Farm'; GERS="c1a26c3b-b3e2-4e4a-a4ec-0776a6292b1e"
ANG=81.0; EAVE=4.4; TOTAL=7.2
WALL=[0.55, 0.3, 0.22]; ROOF=[0.42, 0.42, 0.44]; ACCENT=[0.18, 0.22, 0.26]; TEXTURE="brick"
ANCHOR=(-72.43316089999999, 44.27849595)
FOOTPRINTS=[
 {'gersId': 'c1a26c3b-b3e2-4e4a-a4ec-0776a6292b1e', 'version': 1, 'outline': [[-72.4332208, 44.2785563], [-72.4332438, 44.2784517], [-72.433101, 44.2784356], [-72.433078, 44.2785402], [-72.4332208, 44.2785563]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder
PANEL=[True,1.8]; install_panelization(Builder,PANEL)  # panelized walls/openings: painter renderers mis-sort single-quad walls over windows
PTS=footprint_from_wkb("010300000001000000050000009bfcbbe3b91b52c0214c9bbba7234640770c3444ba1b52c0ff81284ea42346405ab741edb71b52c065051ac7a32346407ea7c98cb71b52c087cf8c34a72346409bfcbbe3b91b52c0214c9bbba7234640",-72.43316089999999,44.27849595)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.8)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # stage-1 massing/footprint lock
    s.walls(-5.9,5.9,-5.8,5.8,0,4.4)
    s.roof_gable(-5.9,5.9,-5.8,5.8,4.4,7.2,axis='u')
    # stage-2 identity/openings
    W(((-5.9,-5.8),(5.9,-5.8)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,1.0,2.8)
    W(((5.9,5.8),(-5.9,5.8)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,1.0,2.8)
    W(((-5.9,5.8),(-5.9,-5.8)),[0.167, 0.5, 0.833],1.05,1.0,2.8)
    W(((5.9,-5.8),(5.9,5.8)),[0.167, 0.5, 0.833],1.05,1.0,2.8)
    W(((-5.9,-5.8),(5.9,-5.8)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,3.2,4.1)
    W(((5.9,5.8),(-5.9,5.8)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,3.2,4.1)
    W(((-5.9,5.8),(-5.9,-5.8)),[0.167, 0.5, 0.833],1.05,3.2,4.1)
    W(((5.9,-5.8),(5.9,5.8)),[0.167, 0.5, 0.833],1.05,3.2,4.1)
    s.win(((-5.9,-5.8),(5.9,-5.8)),0.5,1.25,0.25,2.85,'door')
    s.walls(5.9,10.3,-3.6,2.8,0,3.5,mat='trim')  # recessed clapboard wing (was floating)
    s.roof_gable(5.9,10.3,-3.6,2.8,3.5,5.5,axis='u',over=0.25,gable='trim')
    s.walls(10.3,12.6,-2.8,1.8,0,2.8,mat='trim'); s.roof_gable(10.3,12.6,-2.8,1.8,2.8,4.3,axis='u',over=0.2,gable='trim')  # yet smaller section
    for t in (0.25,0.55,0.85): s.win(((5.9,-3.6),(10.3,-3.6)),t,0.95,0.95,2.7)
    s.chimney(-2.6,0,6.2,8.1,w=0.85,mat='wall'); s.chimney(3.4,0,6.2,8.1,w=0.85,mat='wall')  # two chimneys
    # stage-3 materials/refinement
    s.band(-5.9,5.9,-5.8,5.8,4.05,4.4,mat='trim',off=0.09)

    # stage-5: wraparound Queen Anne porch with turned posts + rail
    s.box(-6.1,10.6,-7.3,-5.65,2.85,3.18,mat='roof'); s.box(-7.3,-5.75,-7.3,2.8,2.85,3.18,mat='roof')  # wraparound porch roofs
    s.box(-6.1,10.6,-7.3,-5.65,0,0.32,mat='trim'); s.box(-7.3,-5.75,-7.3,2.8,0,0.32,mat='trim')  # porch decks
    for u in (-5.9,-3.4,-0.9,1.6,4.1,6.6,9.1,10.4): s.column(u,-7.05,0.3,2.85,r=0.11)
    for v in (-5.5,-3.0,-0.5,2.0): s.column(-7.05,v,0.3,2.85,r=0.11)
    s.rail(((-6.0,-7.1),(10.5,-7.1)),0.35,1.15,n=18); s.rail(((-7.1,-7.1),(-7.1,2.6)),0.35,1.15,n=11)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.4m/ridge 7.2m from 1.5 stories; no Overture height.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
