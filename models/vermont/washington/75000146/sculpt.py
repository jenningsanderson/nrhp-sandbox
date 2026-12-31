#!/usr/bin/env python3
"""College Hall (75000146), Montpelier, Washington County, VT.
Evidence: College Hall: rigidly symmetrical 4-story mansard-roofed brick building, cruciform plan, long axis c.58x119ft, short axis c.40x74ft projecting c.6.5ft higher, 3 stories with double-height chapel (nomination description).
Evidence: Common-bond brick, rubblestone foundation with granite blocks, asphalt mansard, round-arched 6/6 windows floors 1/4, segmental floors 2/3, overscaled 16/12 chapel windows on short-axis ends.
Evidence: 11-bay long elevations, 5-bay ends, centre entrance pavilions full height, 2-story mansard towers on short-axis pavilions, brick quoins/entablature/modillion cornice.
Match: confident (named College Hall, 2.6m, score 62.4). Chosen b72a3818-e81c-4fca-aa13-97801bd15221 score 62.4 dist 2.6m.
Footprint problem: footprint is cruciform simplified to two crossing blocks; mansard approximated with hip roofs, flagged
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -29.8 deg.
No procedural generator; explicit dimensions from evidence above. Stage-5 fix round addressing the independent stage-3 judge's largest discrepancy (see JUDGE.md); pending independent re-judge, no score claimed."""
import sys
from pathlib import Path
REF="75000146"; NAME='College Hall'; GERS="b72a3818-e81c-4fca-aa13-97801bd15221"
ANG=-29.8; EAVE=13.8; TOTAL=19.0
WALL=[0.55, 0.3, 0.22]; ROOF=[0.34, 0.34, 0.36]; ACCENT=[0.18, 0.22, 0.26]; TEXTURE="brick"
ANCHOR=(-72.567648675, 44.2551595875)
FOOTPRINTS=[
 {'gersId': 'b72a3818-e81c-4fca-aa13-97801bd15221', 'version': 1, 'outline': [[-72.5673441, 44.2551999], [-72.5677558, 44.2553697], [-72.5678811, 44.2552138], [-72.5677455, 44.2551579], [-72.5677674, 44.2551307], [-72.5676211, 44.2550703], [-72.5676021, 44.255094], [-72.5674723, 44.2550404], [-72.5673441, 44.2551999]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder
PANEL=[True,1.8]; install_panelization(Builder,PANEL)  # panelized walls/openings: painter renderers mis-sort single-quad walls over windows
PTS=footprint_from_wkb("0103000000010000000900000007c5a05d4f2452c0a338ec63aa20464051476c1c562452c0d6f14ef4af2046400e21f829582452c0733e86d8aa204640e0bc38f1552452c074e89903a920464009af134d562452c0515a6e1fa8204640404173e7532452c02857c224a62046400529c297532452c0f2b391eba6204640b3785677512452c05294f029a520464007c5a05d4f2452c0a338ec63aa204640",-72.567648675,44.2551595875)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.8)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # stage-1 massing/footprint lock
    s.walls(-19.1,18.9,-4,15.9,0,13.8)
    s.roof_hip(-19.1,18.9,-4,15.9,13.8,16.4,3.2); s.box(-15.9,15.7,-0.8,12.7,16.4,17.3,mat='roof')  # steep mansard tier + cap, not plain hip
    s.walls(-6.6,6.8,-7.5,15.9,0,15.4)
    s.roof_hip(-6.6,6.8,-7.5,15.9,15.4,18.0,2.6); s.box(-4.0,4.2,-4.9,13.3,18.0,18.9,mat='roof')  # short-axis mansard tier + cap
    # stage-2 identity/openings
    W(((-19.1,-4),(18.9,-4)),[0.045, 0.136, 0.227, 0.318, 0.409, 0.5, 0.591, 0.682, 0.773, 0.864, 0.955],1.05,1.2,3.8)
    W(((18.9,15.9),(-19.1,15.9)),[0.045, 0.136, 0.227, 0.318, 0.409, 0.5, 0.591, 0.682, 0.773, 0.864, 0.955],1.05,1.2,3.8)
    W(((-19.1,15.9),(-19.1,-4)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,1.2,3.8)
    W(((18.9,-4),(18.9,15.9)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,1.2,3.8)
    W(((-19.1,-4),(18.9,-4)),[0.045, 0.136, 0.227, 0.318, 0.409, 0.5, 0.591, 0.682, 0.773, 0.864, 0.955],1.05,5.0,7.8)
    W(((18.9,15.9),(-19.1,15.9)),[0.045, 0.136, 0.227, 0.318, 0.409, 0.5, 0.591, 0.682, 0.773, 0.864, 0.955],1.05,5.0,7.8)
    W(((-19.1,15.9),(-19.1,-4)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,5.0,7.8)
    W(((18.9,-4),(18.9,15.9)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,5.0,7.8)
    W(((-19.1,-4),(18.9,-4)),[0.045, 0.136, 0.227, 0.318, 0.409, 0.5, 0.591, 0.682, 0.773, 0.864, 0.955],1.05,9.0,11.4)
    W(((18.9,15.9),(-19.1,15.9)),[0.045, 0.136, 0.227, 0.318, 0.409, 0.5, 0.591, 0.682, 0.773, 0.864, 0.955],1.05,9.0,11.4)
    W(((-19.1,15.9),(-19.1,-4)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,9.0,11.4)
    W(((18.9,-4),(18.9,15.9)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,9.0,11.4)
    W(((-19.1,-4),(18.9,-4)),[0.045, 0.136, 0.227, 0.318, 0.409, 0.5, 0.591, 0.682, 0.773, 0.864, 0.955],1.05,12.2,13.6)
    W(((18.9,15.9),(-19.1,15.9)),[0.045, 0.136, 0.227, 0.318, 0.409, 0.5, 0.591, 0.682, 0.773, 0.864, 0.955],1.05,12.2,13.6)
    W(((-19.1,15.9),(-19.1,-4)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,12.2,13.6)
    W(((18.9,-4),(18.9,15.9)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,12.2,13.6)
    W(((-6.6,-7.5),(6.8,-7.5)),[0.167, 0.5, 0.833],1.05,1.2,4.2)
    W(((6.8,15.9),(-6.6,15.9)),[0.167, 0.5, 0.833],1.05,1.2,4.2)
    W(((-6.6,15.9),(-6.6,-7.5)),[0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929],1.05,1.2,4.2)
    W(((6.8,-7.5),(6.8,15.9)),[0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929],1.05,1.2,4.2)
    W(((-6.6,15.9),(-6.6,-7.5)),[0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929],1.05,6.0,12.6)
    W(((6.8,-7.5),(6.8,15.9)),[0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929],1.05,6.0,12.6)
    W(((-6.6,-7.5),(6.8,-7.5)),[0.167, 0.5, 0.833],1.05,13.4,15.0)
    W(((6.8,15.9),(-6.6,15.9)),[0.167, 0.5, 0.833],1.05,13.4,15.0)
    W(((-6.6,15.9),(-6.6,-7.5)),[0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929],1.05,13.4,15.0)
    W(((6.8,-7.5),(6.8,15.9)),[0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929],1.05,13.4,15.0)
    s.win(((-19.1,-4),(18.9,-4)),0.5,1.25,0.25,2.85,'door')
    for u in (-5.2,5.2):
        s.box(u-1.8,u+1.8,-9.2,-7.5,0,18.6,mat='wall'); s.roof_hip(u-1.8,u+1.8,-9.2,-7.5,18.6,21.4,1.2)
        s.win(((u-1.8,-9.2),(u+1.8,-9.2)),0.5,1.2,13.8,16.8)
    # stage-3 materials/refinement
    s.band(-19.1,18.9,-4,15.9,4.4,4.9,mat='trim',off=0.1); s.band(-19.1,18.9,-4,15.9,13.3,13.8,mat='trim',off=0.13)

    # stage-5: mansard dormers, quoins, modillion cornice, entrance pavilions, chapel windows
    for u in (-16,-12,-8,8,12,16):
        s.dormer(u,-3.3,'S',13.9,w=1.15,h=1.7,depth=1.5); s.dormer(u,15.2,'N',13.9,w=1.15,h=1.7,depth=1.5)
    for v in (-4,0,4,8,12):
        s.dormer(-5.9,v,'W',15.5,w=1.15,h=1.7,depth=1.5); s.dormer(6.1,v,'E',15.5,w=1.15,h=1.7,depth=1.5)
    for (u,v) in ((-19.1,-4),(18.9,-4),(-19.1,15.9),(18.9,15.9),(-6.6,-7.5),(6.8,-7.5)):
        for h in (1.2,4.2,7.2,10.2): s.box(u-0.42,u+0.42,v-0.42,v+0.42,h,h+1.5,mat='trim')  # quoins
    s.brackets(((-19.1,-4.15),(18.9,-4.15)),13.35,n=24); s.brackets(((-19.1,16.05),(18.9,16.05)),13.35,n=24)  # modillions
    for v0,v1 in ((-5.4,-4),(15.9,17.3)):  # full-height centre entrance pavilions
        s.walls(-2.0,2.0,v0,v1,0,13.8); s.roof_gable(-2.0,2.0,v0,v1,13.8,15.6,axis='v',over=0.25)
        s.win(((-2.0,v0 if v0<-4 else v1),(2.0,v0 if v0<-4 else v1)),0.5,1.7,0.25,3.6,'door')
        s.win(((-2.0,v0 if v0<-4 else v1),(2.0,v0 if v0<-4 else v1)),0.5,1.5,5.2,11.8,'arch')
    for v in (-7.5,15.9):  # overscaled chapel windows, short-axis ends
        for t in (0.22,0.5,0.78): s.win(((-6.6,v),(6.8,v)),t,1.9,5.4,12.8,'arch')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Long-axis eave 13.8m/top 17.6m, short axis 15.4/19.0m, towers to 21.4m; Overture height 20.5m.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
