#!/usr/bin/env python3
"""Gale-Bancroft House (84000741), Plainfield, Washington County, VT.
Evidence: Gale-Bancroft House: 1.5-story 5x3-bay compact gabled brick Classic Cottage, low kneewall, brick veneer main block asphalt roof, 1.5-story gabled clapboard wing set back on east gable end, wood shingle wing roof (Section 7).
Evidence: Rear two-bay shed-roofed dormer on wing; barn separate, not modelled.
Evidence: Footprint L-plan matches main block + east wing.
Match: reassigned-assumptive: nearest footprint 5d0904c4 at 11.1m, L-plan matching house+wing. Chosen 5d0904c4-a29f-4eb5-b114-b874e39c5b17 score 28.9 dist 11.1m.
Footprint problem: weak score (28.9); plan/distance converge, flagged; wing wall material differs (clapboard) not distinguished in palette
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -17.5 deg.
No procedural generator; explicit dimensions from evidence above. Stage-5 fix round addressing the independent stage-3 judge's largest discrepancy (see JUDGE.md); pending independent re-judge, no score claimed."""
import sys
from pathlib import Path
REF="84000741"; NAME='Gale-Bancroft House'; GERS="5d0904c4-a29f-4eb5-b114-b874e39c5b17"
ANG=-17.5; EAVE=4.4; TOTAL=7.2
WALL=[0.55, 0.3, 0.22]; ROOF=[0.42, 0.42, 0.44]; ACCENT=[0.18, 0.22, 0.26]; TEXTURE="brick"
ANCHOR=(-72.4230178125, 44.2754061125)
FOOTPRINTS=[
 {'gersId': '5d0904c4-a29f-4eb5-b114-b874e39c5b17', 'version': 1, 'outline': [[-72.4230178, 44.2753812], [-72.422897, 44.2753537], [-72.4228656, 44.2754245], [-72.4230039, 44.2754559], [-72.4230146, 44.2754318], [-72.4231407, 44.2754604], [-72.4231732, 44.275387], [-72.4230297, 44.2753544], [-72.4230178, 44.2753812]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder
PANEL=[True,1.8]; install_panelization(Builder,PANEL)  # panelized walls/openings: painter renderers mis-sort single-quad walls over windows
PTS=footprint_from_wkb("010300000001000000090000000e2840b9121b52c074f7efb03f234640e62494be101b52c0922a40ca3e2346409ea6e03a101b52c032022a1c412346402625f37e121b52c0c0fe902342234640c12ed4ab121b52c0a3a3665941234640d206bbbc141b52c0eaab504942234640cba20b45151b52c02d5f97e13f23464026af29eb121b52c0a4671fd03e2346400e2840b9121b52c074f7efb03f234640",-72.4230178125,44.2754061125)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.8)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # stage-1 massing/footprint lock
    s.walls(-11.2,0.8,-5.7,2.8,0,4.4)
    s.roof_gable(-11.2,0.8,-5.7,2.8,4.4,7.2,axis='u')
    s.walls(0.8,11,-2.6,5.6,0,4.2,mat='trim')  # clapboard wing, material contrast
    s.roof_gable(0.8,11,-2.6,5.6,4.2,6.8,axis='u',gable='trim')
    # stage-2 identity/openings
    W(((-11.2,-5.7),(0.8,-5.7)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,1.0,2.8)
    W(((0.8,2.8),(-11.2,2.8)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,1.0,2.8)
    W(((-11.2,2.8),(-11.2,-5.7)),[0.167, 0.5, 0.833],1.05,1.0,2.8)
    W(((0.8,-5.7),(0.8,2.8)),[0.167, 0.5, 0.833],1.05,1.0,2.8)
    W(((-11.2,-5.7),(0.8,-5.7)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,3.2,4.1)
    W(((0.8,2.8),(-11.2,2.8)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,3.2,4.1)
    W(((-11.2,2.8),(-11.2,-5.7)),[0.167, 0.5, 0.833],1.05,3.2,4.1)
    W(((0.8,-5.7),(0.8,2.8)),[0.167, 0.5, 0.833],1.05,3.2,4.1)
    W(((0.8,-2.6),(11,-2.6)),[0.125, 0.375, 0.625, 0.875],1.05,1.0,2.7)
    W(((11,5.6),(0.8,5.6)),[0.125, 0.375, 0.625, 0.875],1.05,1.0,2.7)
    W(((0.8,5.6),(0.8,-2.6)),[0.167, 0.5, 0.833],1.05,1.0,2.7)
    W(((11,-2.6),(11,5.6)),[0.167, 0.5, 0.833],1.05,1.0,2.7)
    W(((0.8,-2.6),(11,-2.6)),[0.125, 0.375, 0.625, 0.875],1.05,3.1,4.0)
    W(((11,5.6),(0.8,5.6)),[0.125, 0.375, 0.625, 0.875],1.05,3.1,4.0)
    W(((0.8,5.6),(0.8,-2.6)),[0.167, 0.5, 0.833],1.05,3.1,4.0)
    W(((11,-2.6),(11,5.6)),[0.167, 0.5, 0.833],1.05,3.1,4.0)
    s.win(((-11.2,-5.7),(0.8,-5.7)),0.5,1.25,0.25,2.85,'door')
    s.chimney(-5.2,-1.4,6.4,8.2,w=0.85,mat='wall'); s.chimney(5.8,1.5,6.0,7.8,w=0.75,mat='wall')
    s.dormer(3.6,4.9,'N',4.35,w=1.7,h=1.25,depth=1.5); s.dormer(8.0,4.9,'N',4.35,w=1.7,h=1.25,depth=1.5)  # rear two-bay shed dormer on wing
    # stage-3 materials/refinement
    s.band(-11.2,0.8,-5.7,2.8,4.05,4.4,mat='trim',off=0.09)

    # stage-5: kneewall + gable-end setback emphasis
    s.band(-11.2,0.8,-5.7,2.8,3.55,4.05,mat='trim',off=0.1)  # low kneewall band
    s.box(0.55,1.05,-2.85,5.85,0,4.45,mat='trim')  # setback junction board
    s.band(0.8,11,-2.6,5.6,3.85,4.2,mat='trim',off=0.09)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.4m/ridge 7.2m from 1.5 stories; Overture height 7.0m.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
