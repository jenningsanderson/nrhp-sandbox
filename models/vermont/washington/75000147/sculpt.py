#!/usr/bin/env python3
"""Italian Baptist Church (75000147), Barre, Washington County, VT.
Evidence: Italian Baptist Church: one story 39x73ft rectangular, granite block foundation, brick veneer over balloon frame, slate gable roof (nomination description).
Evidence: Monumental east Brook Street facade: pair of central turned granite Doric columns flanked by engaged pilasters, five granite steps to recessed entrance, rusticated granite lower wall, smooth granite panels above, triglyph frieze, high pedimented wood parapet with Palladian window.
Evidence: Side elevations four round-headed 2/2 windows flanked by standard windows, rusticated granite sills.
Match: reassigned by name: e579803b named 'Italian Baptist Church' at 46.7m, 418m2; nearer Beverage Baron footprint rejected as neighbour. Chosen e579803b-e214-4298-9f8f-ff628c561bd8 score 25.0 dist 46.7m.
Footprint problem: footprint larger/merged than 39x73ft (264m2); church modelled inside footprint at documented scale, flagged
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -35.0 deg.
No procedural generator; explicit dimensions from evidence above. Stage-5 fix round addressing the independent stage-3 judge's largest discrepancy (see JUDGE.md); pending independent re-judge, no score claimed."""
import sys
from pathlib import Path
REF="75000147"; NAME='Italian Baptist Church'; GERS="e579803b-e214-4298-9f8f-ff628c561bd8"
ANG=-35.0; EAVE=5.6; TOTAL=8.8
WALL=[0.62,0.6,0.56]; ROOF=[0.36, 0.38, 0.4]; ACCENT=[0.18, 0.22, 0.26]; TEXTURE="brick"
ANCHOR=(-72.50819901666667, 44.203656241666664)
FOOTPRINTS=[
 {'gersId': 'e579803b-e214-4298-9f8f-ff628c561bd8', 'version': 2, 'outline': [[-72.5084642, 44.2036295], [-72.5082224, 44.2035074], [-72.5081688, 44.2035795], [-72.5081943, 44.2035924], [-72.5081609, 44.2036165], [-72.5081259, 44.20369], [-72.5080931, 44.20368], [-72.5080743, 44.2037], [-72.5081117, 44.2037187], [-72.5081264, 44.2037011], [-72.5082784, 44.2037536], [-72.5083678, 44.2037062], [-72.5084642, 44.2036295]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder
PANEL=[True,1.8]; install_panelization(Builder,PANEL)  # panelized walls/openings: painter renderers mis-sort single-quad walls over windows
PTS=footprint_from_wkb("0103000000010000000d000000f58b6dad8a2052c01b800d88101a46400ec63eb7862052c03bbfcd870c1a46403f366ed6852052c069519fe40e1a4640dfa06241862052c069dbd5500f1a4640c7a64bb5852052c08736001b101a464009b07e22852052c0d9429083121a4640b0f4eb98842052c0b56cad2f121a46400a9c114a842052c0fc1873d7121a4640c28defe6842052c0b50a5174131a4640fd8e9724852052c06254ade0121a4640d85020a2872052c09c381499141a4640bad51819892052c0087f750b131a4640f58b6dad8a2052c01b800d88101a4640",-72.50819901666667,44.203656241666664)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.8)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # stage-1 massing/footprint lock
    s.walls(-11.4,5.4,-5.6,9.7,0,5.6)
    s.roof_gable(-11.4,5.4,-5.6,9.7,5.6,8.8,axis='v')
    # stage-2 identity/openings
    W(((-11.4,-5.6),(5.4,-5.6)),[0.14, 0.36, 0.64, 0.86],1.15,1.1,4.6,kind='arch')  # four round-headed side windows
    W(((5.4,9.7),(-11.4,9.7)),[0.14, 0.36, 0.64, 0.86],1.15,1.1,4.6,kind='arch')
    W(((-11.4,9.7),(-11.4,-5.6)),[0.167, 0.5, 0.833],1.05,1.2,4.4)
    W(((5.4,-5.6),(5.4,9.7)),[0.167, 0.5, 0.833],1.05,1.2,4.4)
    s.win(((5.4,-5.6),(5.4,9.7)),0.5,1.25,0.25,2.85,'door')
    s.box(5.4,7.3,-3.5,5.5,0,6.4,mat='trim'); s.box(5.4,7.45,-3.6,5.6,0,1.9,mat='roof')  # granite facade, rusticated lower wall
    s.roof_gable(5.2,7.7,-4.0,6.0,6.4,9.0,axis='u',over=0.25)  # pedimented parapet, triangle to street
    for v in (-0.7,2.7): s.column(7.75,v,0.75,6.1,r=0.44,mat='trim')  # turned Doric columns
    for v in (-2.9,4.9): s.box(7.25,7.65,v-0.32,v+0.32,0.75,6.1,mat='trim')  # engaged pilasters
    s.win(((7.3,5.5),(7.3,-3.5)),0.5,1.8,0.75,3.9,'door')  # recessed entrance behind columns
    s.win(((7.7,6.0),(7.7,-4.0)),0.5,1.6,6.7,8.45,'arch')  # Palladian centre
    for t in (0.31,0.69): s.win(((7.7,6.0),(7.7,-4.0)),t,0.85,6.7,8.0)
    s.steps(((7.6,5.5),(7.6,-3.5)),0.5,w=3.4,top=0.75,n=5)  # five granite steps
    # stage-3 materials/refinement
    s.band(-11.4,5.4,-5.6,9.7,5.15,5.6,mat='trim',off=0.1); s.band(-11.4,5.4,-5.6,9.7,0,0.9,mat='trim',off=0.08)

    # stage-5: triglyph frieze + smooth granite panels on the facade
    s.box(7.3,7.62,-3.6,5.6,5.55,6.35,mat='trim')
    for v in (-2.7,-1.35,0,1.35,2.7,4.05,5.0): s.box(7.55,7.78,v-0.24,v+0.24,5.62,6.28,mat='accent')  # triglyphs
    for v in (-2.0,1.0,4.0): s.box(7.28,7.42,v-0.85,v+0.85,4.25,5.4,mat='trim')  # smooth panels
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 5.6m/ridge 8.8m, parapet pediment to 8.6m; Overture height 5.1m.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
