#!/usr/bin/env python3
"""Green Mountain Seminary (78000245), Waterbury Center, Washington County, VT.
Evidence: Green Mountain Seminary: Italianate 3.5-story wood-frame clapboard building, high stone foundation, T-plan with intersecting gable roofs, entrances at corners of central wing and gable ends (nomination description).
Evidence: 9-bay front, 5-bay sides, 6/6 windows first three floors (2nd elongated, 3rd shortened), full cornice with paired scrolled brackets/pendants, arched gable window flanked by segmental windows.
Evidence: Asphalt shingle roof, two ridge chimneys, original central cupola destroyed (modelled small cupola as documented original, flagged).
Match: confident (point-in-footprint, score 90). Chosen 9d85f907-b8ae-4ac5-aaca-cc196d5e8c98 score 90.0 dist 0.0m.
Footprint problem: footprint plan complex (58 pts) simplified to T of two blocks; cupola reconstruction flagged
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -39.1 deg.
No procedural generator; explicit dimensions from evidence above. Stage-5 fix round addressing the independent stage-3 judge's largest discrepancy (see JUDGE.md); pending independent re-judge, no score claimed."""
import sys
from pathlib import Path
REF="78000245"; NAME='Green Mountain Seminary'; GERS="9d85f907-b8ae-4ac5-aaca-cc196d5e8c98"
ANG=-39.1; EAVE=11.2; TOTAL=14.6
WALL=[0.94, 0.92, 0.87]; ROOF=[0.42, 0.42, 0.44]; ACCENT=[0.18, 0.22, 0.26]; TEXTURE="clapboard"
ANCHOR=(-72.71750299827586, 44.37769589482758)
FOOTPRINTS=[
 {'gersId': '9d85f907-b8ae-4ac5-aaca-cc196d5e8c98', 'version': 1, 'outline': [[-72.7173273, 44.377595], [-72.7173502, 44.3776083], [-72.7173503, 44.3776084], [-72.7173872, 44.3776298], [-72.7173888, 44.3776308], [-72.717415, 44.377646], [-72.7174181, 44.3776478], [-72.7174243, 44.3776514], [-72.7174257, 44.3776522], [-72.717452, 44.3776675], [-72.7174559, 44.3776697], [-72.7174613, 44.3776729], [-72.7174634, 44.3776741], [-72.7174706, 44.3776783], [-72.717471, 44.3776785], [-72.7174891, 44.3776891], [-72.7174936, 44.3776917], [-72.7174983, 44.3776944], [-72.7175011, 44.3776961], [-72.7175076, 44.3776998], [-72.7175087, 44.3777004], [-72.7175733, 44.377738], [-72.7175693, 44.377741], [-72.7175849, 44.3777501], [-72.7175617, 44.3777784], [-72.7175598, 44.3777807], [-72.7175557, 44.3777857], [-72.7175672, 44.3777915], [-72.7175704, 44.3777931], [-72.7175886, 44.3778023], [-72.7175949, 44.3778054], [-72.7176206, 44.3778184], [-72.7176229, 44.3778196], [-72.7176419, 44.3778292], [-72.7176462, 44.3778313], [-72.7176764, 44.3778466], [-72.7176832, 44.3778506], [-72.7176773, 44.377856], [-72.7177613, 44.377905], [-72.7178713, 44.377808], [-72.7178644, 44.377804], [-72.71787, 44.377799], [-72.7176385, 44.3776635], [-72.7175659, 44.3776211], [-72.7176133, 44.37758], [-72.7176063, 44.3775759], [-72.717612, 44.377571], [-72.717395, 44.377444], [-72.717231, 44.377588], [-72.717238, 44.377592], [-72.7172323, 44.377597], [-72.7172883, 44.377629], [-72.7172901, 44.3776274], [-72.7172955, 44.3776227], [-72.7173051, 44.3776143], [-72.7173119, 44.3776084], [-72.7173126, 44.3776078], [-72.7173173, 44.3776037], [-72.7173273, 44.377595]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder
PANEL=[True,1.8]; install_panelization(Builder,PANEL)  # panelized walls/openings: painter renderers mis-sort single-quad walls over windows
PTS=footprint_from_wkb("0103000000010000003b000000ca81c3b0e82d52c00a11700855304640dc31d010e92d52c05d99017855304640a7913b11e92d52c0f258d878553046406ba400ace92d52c05d7f5c2c5630464011a1b6b2e92d52c02dfbbf34563046403baa9a20ea2d52c08cbb41b456304640be439b2dea2d52c003345bc356304640c4769c47ea2d52c0f1248ee156304640d6b37b4dea2d52c0982144e856304640c91ccbbbea2d52c08ca19c6857304640a0b426ccea2d52c05618117b5730464052e9cce2ea2d52c0f10ae99557304640edc49bebea2d52c0eb05fa9f57304640dbb5ce09eb2d52c0567435c35730464005357c0beb2d52c080f3e2c45730464022ef6657eb2d52c02047ce1d58304640b7c5466aeb2d52c03ebc9d3358304640e15bfd7deb2d52c0f1f0434a5830464005d6bb89eb2d52c0d3a98658583046406a28ffa4eb2d52c0565a9077583046401c469ca9eb2d52c0d3d7987c58304640e6fe8fb8ec2d52c06d3a02b8593046404507c9a7ec2d52c0dead2cd1593046409f6637e9ec2d52c0c6c7821d5a3046402e97e887ec2d52c04e91e80a5b304640287bf07fec2d52c0aec7331e5b304640bd23be6eec2d52c0bf3225485b304640ab2bfa9eec2d52c0789acc785b304640f82466acec2d52c0c59338865b304640e03ebcf8ec2d52c0426d65d35b304640b0d12813ed2d52c048a066ed5b304640e6fbf37eed2d52c0dde9735a5c30464015979988ed2d52c0d7e484645c30464051af4ad8ed2d52c0a7bc0cb55c30464051c653eaed2d52c0dc73aac65c3046401bc7fe68ee2d52c0d0f302475d304640df388485ee2d52c012e390685d3046403925c56cee2d52c0774cdd955d304640687517cdef2d52c058ffe7305f3046402b0f779af12d52c0661536035c3046409c3d867df12d52c02426a8e15b304640e4310395f12d52c013bbb6b75b3046406ff607caed2d52c04ab20e4757304640634e8699ec2d52c0c86361e3553046402dab5560ed2d52c0d5cf9b8a54304640d479f942ed2d52c0fe20376854304640e6cde15aed2d52c082751c3f5430464017d4b7cce92d52c02409c215503046405a2bda1ce72d52c058aeb7cd54304640b35c363ae72d52c0999d45ef54304640a2084e22e72d52c0ab083719553046406c932f0de82d52c0b682a62556304640a74fbc14e82d52c069893a18563046405a84622be82d52c0165dcdf0553046404270a653e82d52c03f8056aa5530464006e22b70e82d52c0f258d878553046408f801b73e82d52c075dbcf7355304640b916d286e82d52c09f2c6b5155304640ca81c3b0e82d52c00a11700855304640",-72.71750299827586,44.37769589482758)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.8)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # stage-1 massing/footprint lock
    s.walls(-30.6,-6,-9.6,5,0,11.2)
    s.roof_gable(-30.6,-6,-9.6,5,11.2,14.6,axis='u')
    s.walls(-6,24.3,-16.2,5.1,0,11.2)
    s.roof_gable(-6,24.3,-16.2,5.1,11.2,14.6,axis='v')
    # stage-2 identity/openings
    W(((-30.6,-9.6),(-6,-9.6)),[0.056, 0.167, 0.278, 0.389, 0.5, 0.611, 0.722, 0.833, 0.944],1.05,1.2,3.8)
    W(((-6,5),(-30.6,5)),[0.056, 0.167, 0.278, 0.389, 0.5, 0.611, 0.722, 0.833, 0.944],1.05,1.2,3.8)
    W(((-30.6,5),(-30.6,-9.6)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,1.2,3.8)
    W(((-6,-9.6),(-6,5)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,1.2,3.8)
    W(((-30.6,-9.6),(-6,-9.6)),[0.056, 0.167, 0.278, 0.389, 0.5, 0.611, 0.722, 0.833, 0.944],1.05,5.0,8.0)
    W(((-6,5),(-30.6,5)),[0.056, 0.167, 0.278, 0.389, 0.5, 0.611, 0.722, 0.833, 0.944],1.05,5.0,8.0)
    W(((-30.6,5),(-30.6,-9.6)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,5.0,8.0)
    W(((-6,-9.6),(-6,5)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,5.0,8.0)
    W(((-30.6,-9.6),(-6,-9.6)),[0.056, 0.167, 0.278, 0.389, 0.5, 0.611, 0.722, 0.833, 0.944],1.05,9.0,10.8)
    W(((-6,5),(-30.6,5)),[0.056, 0.167, 0.278, 0.389, 0.5, 0.611, 0.722, 0.833, 0.944],1.05,9.0,10.8)
    W(((-30.6,5),(-30.6,-9.6)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,9.0,10.8)
    W(((-6,-9.6),(-6,5)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,9.0,10.8)
    W(((-6,-16.2),(24.3,-16.2)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,1.2,3.8)
    W(((24.3,5.1),(-6,5.1)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,1.2,3.8)
    W(((-6,5.1),(-6,-16.2)),[0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929],1.05,1.2,3.8)
    W(((24.3,-16.2),(24.3,5.1)),[0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929],1.05,1.2,3.8)
    W(((-6,-16.2),(24.3,-16.2)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,5.0,8.0)
    W(((24.3,5.1),(-6,5.1)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,5.0,8.0)
    W(((-6,5.1),(-6,-16.2)),[0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929],1.05,5.0,8.0)
    W(((24.3,-16.2),(24.3,5.1)),[0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929],1.05,5.0,8.0)
    W(((-6,-16.2),(24.3,-16.2)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,9.0,10.8)
    W(((24.3,5.1),(-6,5.1)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,9.0,10.8)
    W(((-6,5.1),(-6,-16.2)),[0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929],1.05,9.0,10.8)
    W(((24.3,-16.2),(24.3,5.1)),[0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929],1.05,9.0,10.8)
    s.win(((-30.6,-9.6),(-6,-9.6)),0.5,1.25,0.25,2.85,'door')
    s.box(6,12,-17.8,-16.2,3.6,3.9,mat='roof')
    for u in (6.4,9,11.6): s.column(u,-17.6,0,3.6,r=0.12)
    for u in (-24,-12): s.chimney(u,-2,13.6,15.6,w=0.9,mat='wall')
    # original cupola destroyed: not reconstructed (stage-5 fix)
    # stage-3 materials/refinement
    s.band(-30.6,-6,-9.6,5,10.7,11.2,mat='trim',off=0.12); s.band(-6,24.3,-16.2,5.1,10.7,11.2,mat='trim',off=0.12)

    # stage-5: paired bracket cornice + arched gable windows
    s.brackets(((-30.6,-9.75),(-6,-9.75)),10.7,n=18); s.brackets(((-6,-16.35),(24.3,-16.35)),10.7,n=18)
    s.brackets(((-30.6,5.15),(-6,5.15)),10.7,n=18)
    s.win(((-30.6,5),(-30.6,-9.6)),0.5,1.5,11.6,13.9,'arch')  # arched gable window
    s.win(((24.3,-16.2),(24.3,5.1)),0.5,1.5,11.6,13.9,'arch')
    for t in (0.32,0.68): s.win(((-30.6,5),(-30.6,-9.6)),t,0.95,11.6,13.2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 11.2m/ridge 14.6m from 3.5 stories; Overture height 9.2m.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
