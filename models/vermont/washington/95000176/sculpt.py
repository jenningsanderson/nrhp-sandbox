#!/usr/bin/env python3
"""Leonard, Chauncey B. House (95000176), Berlin, Washington County, VT.
Evidence: Chauncey B. Leonard House c.1845/c.1900: 1.5-story gable-roof 5x3-bay Classic Cottage c.40.5x26.5ft, Greek Revival with Queen Anne additions: diagonal clapboards in gable peaks, decorative shinglework, three porches (Section 7).
Evidence: Attached c.1850 appendages north: 1.5-story gable wing, 1.5-story gable-front horse barn, c.1910 one-story shed garage; clapboard, asphalt shingles, twin brick ridge chimneys main block.
Evidence: Front east central entrance under broad one-bay gable Queen Anne porch with spindle balustrade/turned posts. Footprint plan matches main block + appendage chain.
Match: confident (nearest footprint 3.6m, score 36.4). Chosen 65335a27-cc48-4d23-bcc4-001f40650b11 score 36.4 dist 3.6m.
Footprint problem: footprint merges house/wing/barn/garage; modelled as main block + appendage block
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 74.8 deg.
No procedural generator; explicit dimensions from evidence above. Stage-5 fix round addressing the independent stage-3 judge's largest discrepancy (see JUDGE.md); pending independent re-judge, no score claimed."""
import sys
from pathlib import Path
REF="95000176"; NAME='Leonard, Chauncey B. House'; GERS="65335a27-cc48-4d23-bcc4-001f40650b11"
ANG=74.8; EAVE=4.4; TOTAL=7.4
WALL=[0.94, 0.92, 0.87]; ROOF=[0.42, 0.42, 0.44]; ACCENT=[0.18, 0.22, 0.26]; TEXTURE="clapboard"
ANCHOR=(-72.57934455833333, 44.21095300833333)
FOOTPRINTS=[
 {'gersId': '65335a27-cc48-4d23-bcc4-001f40650b11', 'version': 1, 'outline': [[-72.5793064, 44.210825], [-72.57927, 44.2109213], [-72.5793147, 44.2109299], [-72.5792545, 44.2110895], [-72.5793576, 44.2111095], [-72.5793885, 44.2110276], [-72.5793435, 44.2110189], [-72.5793699, 44.2109488], [-72.5793977, 44.2109489], [-72.5794174, 44.2108968], [-72.5793484, 44.2108834], [-72.5793661, 44.2108365], [-72.5793064, 44.210825]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder
PANEL=[True,1.8]; install_panelization(Builder,PANEL)  # panelized walls/openings: painter renderers mis-sort single-quad walls over windows
PTS=footprint_from_wkb("0103000000010000000d0000004397265b132552c0f0164850fc1a464073637ac2122552c0d1c31a78ff1a4640e4a5f67d132552c0d01f3fc0ff1a4640e5637781122552c0b68311fb041b4640192ce631142552c0fd2fd7a2051b46406ccb80b3142552c0d546d0f3021b46409c69c2f6132552c0402bd5aa021b46405b327d65142552c0b290ca5e001b46402b3817da142552c04750a15f001b4640efeeb72c152552c0606a95aafe1a46405bbf4f0b142552c078222d3afe1a46404ffa8c55142552c0cc26c0b0fc1a46404397265b132552c0f0164850fc1a4640",-72.57934455833333,44.21095300833333)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.8)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # stage-1 massing/footprint lock
    s.walls(-1.8,16.4,-3,5.5,0,4.4)
    s.roof_gable(-1.8,16.4,-3,5.5,4.4,7.4,axis='u')
    s.walls(-12.9,-1,-6.7,4,0,4.2)
    s.roof_gable(-12.9,-1,-6.7,4,4.2,7.0,axis='v')
    # stage-2 identity/openings
    W(((-1.8,-3),(16.4,-3)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,1.0,2.9)
    W(((16.4,5.5),(-1.8,5.5)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,1.0,2.9)
    W(((-1.8,5.5),(-1.8,-3)),[0.167, 0.5, 0.833],1.05,1.0,2.9)
    W(((16.4,-3),(16.4,5.5)),[0.167, 0.5, 0.833],1.05,1.0,2.9)
    W(((-1.8,-3),(16.4,-3)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,3.3,4.2)
    W(((16.4,5.5),(-1.8,5.5)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,3.3,4.2)
    W(((-1.8,5.5),(-1.8,-3)),[0.167, 0.5, 0.833],1.05,3.3,4.2)
    W(((16.4,-3),(16.4,5.5)),[0.167, 0.5, 0.833],1.05,3.3,4.2)
    W(((-12.9,-6.7),(-1,-6.7)),[0.167, 0.5, 0.833],1.05,1.0,2.8)
    W(((-1,4),(-12.9,4)),[0.167, 0.5, 0.833],1.05,1.0,2.8)
    W(((-12.9,4),(-12.9,-6.7)),[0.125, 0.375, 0.625, 0.875],1.05,1.0,2.8)
    W(((-1,-6.7),(-1,4)),[0.125, 0.375, 0.625, 0.875],1.05,1.0,2.8)
    s.win(((-1.8,-3),(16.4,-3)),0.5,1.25,0.25,2.85,'door')
    s.box(5.6,9.4,-5.0,-3,0,0.3,mat='trim'); s.roof_gable(5.6,9.4,-5.1,-2.9,3.15,4.35,axis='v',over=0.2)  # broad one-bay gable Queen Anne porch
    for u in (5.9,7.5,9.1): s.column(u,-4.85,0.3,3.15,r=0.12)
    s.rail(((5.7,-4.9),(9.3,-4.9)),0.35,1.2,n=9)  # spindle balustrade
    for u in (3.5,12): s.chimney(u,1.2,6.6,8.4,w=0.75,mat='wall')
    s.box(-12.9,-7.5,-8.3,-6.7,2.8,3.12,mat='roof')
    for u in (-12.5,-10.2,-7.9): s.column(u,-8.1,0,2.8,r=0.11)  # appendage porch posts
    s.box(-1.8,3.4,-4.7,-3,2.75,3.05,mat='roof')
    for u in (-1.4,1.0,3.1): s.column(u,-4.5,0,2.75,r=0.11)  # third porch
    # stage-3 materials/refinement
    s.band(-1.8,16.4,-3,5.5,4.0,4.4,mat='trim',off=0.09)

    # stage-5: diagonal gable clapboards / decorative shinglework suggestion
    for u in (-1.8,16.4):
        s.box(u-0.16,u+0.16,-1.9,3.9,4.35,6.9,mat='trim')  # gable-peak shingle panel
        s.win(((u,5.5),(u,-3)),0.5,1.05,4.9,6.5,'disc')
    s.band(-1.8,16.4,-3,5.5,3.55,4.0,mat='trim',off=0.1)  # decorative shingle band under eave
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.4m/ridge 7.4m from 1.5 stories; Overture height 6.6m.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
