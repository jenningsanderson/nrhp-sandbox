#!/usr/bin/env python3
"""Union Meetinghouse (80000342), East Montpelier, Washington County, VT.
Evidence: Union Meetinghouse (Old Meeting House): 1.5-story 3x5-bay clapboarded structure, central pedimented entrance pavilion and steeple, two six-panel Christian doors, two 12/8 gallery windows above, semi-circular louvered vent in pediment tympanum (nomination description).
Evidence: Dry-laid stone foundation, blind front walls flanking pavilion, 12/12 windows sides/rear, slate roof replacing wood shingles, round louvered vent rear gable.
Evidence: Three-stage steeple: square base straddling ridges with balustrade/urns, octagonal second/third stages, octagonal bellcast roof, tapering spire, ball and fish weathervane.
Match: reassigned-assumptive: nearest footprint 60ccd562 at 7.0m, plan with entrance pavilion bump matching; score 33 just below threshold. Chosen 60ccd562-40ed-44a7-8cb8-7c83666ac9b7 score 33.0 dist 7.0m.
Footprint problem: weak score but plan/distance converge, flagged
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 3.2 deg.
No procedural generator; explicit dimensions from evidence above. Stage-5 fix round addressing the independent stage-3 judge's largest discrepancy (see JUDGE.md); pending independent re-judge, no score claimed."""
import sys
from pathlib import Path
REF="80000342"; NAME='Union Meetinghouse'; GERS="60ccd562-40ed-44a7-8cb8-7c83666ac9b7"
ANG=3.2; EAVE=6.0; TOTAL=9.6
WALL=[0.94, 0.92, 0.87]; ROOF=[0.42, 0.44, 0.46]; ACCENT=[0.18, 0.22, 0.26]; TEXTURE="clapboard"
ANCHOR=(-72.5268792625, 44.283223825)
FOOTPRINTS=[
 {'gersId': '60ccd562-40ed-44a7-8cb8-7c83666ac9b7', 'version': 1, 'outline': [[-72.5268282, 44.2832439], [-72.526832, 44.2832921], [-72.5270496, 44.2832833], [-72.5270397, 44.2831577], [-72.5268274, 44.2831663], [-72.5268301, 44.283201], [-72.5268119, 44.2832018], [-72.5268152, 44.2832445], [-72.5268282, 44.2832439]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder
PANEL=[True,1.8]; install_panelization(Builder,PANEL)  # panelized walls/openings: painter renderers mis-sort single-quad walls over windows
PTS=footprint_from_wkb("010300000001000000090000001367a08db72152c050a50b56412446401f9f909db72152c08a5b60ea42244640acd73e2ebb2152c061808ea04224464065ccb804bb2152c0278ef2823e244640c068458ab72152c027ea16cb3e24464019839895b72152c0e5982cee3f24464031694249b72152c08c95e2f43f24464049c21957b72152c0cd22145b412446401367a08db72152c050a50b5641244640",-72.5268792625,44.283223825)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.8)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # stage-1 massing/footprint lock
    s.walls(-13.2,3.8,-6.6,7.3,0,6.0)
    s.roof_gable(-13.2,3.8,-6.6,7.3,6.0,9.6,axis='u')
    # stage-2 identity/openings
    W(((-13.2,-6.6),(3.8,-6.6)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,1.1,4.2)
    W(((3.8,7.3),(-13.2,7.3)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,1.1,4.2)
    W(((-13.2,7.3),(-13.2,-6.6)),[0.167, 0.5, 0.833],1.05,1.1,4.2)
    W(((3.8,-6.6),(3.8,7.3)),[0.167, 0.5, 0.833],1.05,1.1,4.2)
    s.box(3.8,6.2,-2.7,2.0,0,6.8,mat='wall'); s.roof_gable(3.8,6.2,-2.7,2.0,6.8,8.8,axis='u',over=0.2)
    for t in (0.32,0.68): s.win(((6.2,2.0),(6.2,-2.7)),t,1.1,0.25,2.95,'door')
    for t in (0.32,0.68): s.win(((6.2,2.0),(6.2,-2.7)),t,1.0,4.0,6.0)
    s.box(1.5,4.7,-1.6,1.6,9.2,11.7,mat='trim')  # white square steeple base
    s.box(1.1,5.1,-2.0,2.0,11.7,12.05,mat='trim')  # balustrade deck
    for (u,v) in ((1.3,-1.8),(1.3,1.8),(4.9,-1.8),(4.9,1.8)): s.cone(u,v,0.3,12.05,12.85,mat='trim',seg=8)  # urns
    s.cyl(3.1,0,1.25,12.05,14.0,mat='trim',seg=8)  # octagonal second stage
    s.cyl(3.1,0,0.95,14.0,15.7,mat='trim',seg=8)  # octagonal third stage
    s.cone(3.1,0,1.35,15.7,16.9,mat='roof',seg=8); s.cone(3.1,0,0.75,16.7,19.6,mat='roof',seg=8)  # bellcast roof + spire
    s.cone(3.1,0,0.2,19.5,20.5,mat='trim',seg=8); s.box(3.02,3.18,-0.55,0.55,20.15,20.45,mat='accent')  # ball + fish weathervane
    s.win(((4.7,1.6),(4.7,-1.6)),0.5,1.0,9.8,11.3,'arch')
    # stage-3 materials/refinement
    s.band(-13.2,3.8,-6.6,7.3,5.65,6.0,mat='trim',off=0.09); s.band(-13.2,3.8,-6.6,7.3,0,0.7,mat='trim',off=0.07)

    # stage-5: pedimented pavilion vent + corner boards
    s.win(((6.2,2.0),(6.2,-2.7)),0.5,1.5,6.95,8.35,'disc')  # semi-circular louvered vent in tympanum
    s.box(6.05,6.38,-2.85,2.15,6.55,6.9,mat='trim')  # pavilion entablature
    for (u,v) in ((-13.2,-6.6),(3.8,-6.6),(-13.2,7.3),(3.8,7.3)): s.box(u-0.22,u+0.22,v-0.22,v+0.22,0,6.0,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.0m/ridge 9.6m, steeple/spire to 17.6m; Overture height 10.3m excludes spire.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
