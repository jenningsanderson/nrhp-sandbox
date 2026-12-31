#!/usr/bin/env python3
"""Joslin Farm (88002058), Waitsfield, Washington County, VT.
Evidence: Joslin Farm: c.1860 vernacular/Greek Revival farmhouse, 2.5-story 3x4-bay gable-front clapboarded house with north ell and attached carriage barn, Greek Revival sidehall entrance, paneled corner boards (Section 7).
Evidence: 1910 twelve-sided polygonal (round) barn is separate footprint east, not modelled here; field barn/ice house/vegetable stand also separate.
Evidence: Photos viewed: farmhouse with metal roof, dormers on ell, porch; round barn in foreground. Footprint named Inn at Round Barn Farm merges house/ell/carriage barn.
Match: reassigned within NRHP polygon: f998f75d named 'Inn at Round Barn Farm' is farmhouse+ell+carriage barn merged; round barn footprint 06e2e64a rejected for house model (contributing barn, later). Chosen f998f75d-c778-4e4f-836f-300df2d5bebd score 30.0 dist 149.1m.
Footprint problem: merged farmstead footprint; house/ell partition inferred, round barn not modelled, flagged
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -78.2 deg.
No procedural generator; explicit dimensions from evidence above. Stage-5 fix round addressing the independent stage-3 judge's largest discrepancy (see JUDGE.md); pending independent re-judge, no score claimed."""
import sys
from pathlib import Path
REF="88002058"; NAME='Joslin Farm'; GERS="f998f75d-c778-4e4f-836f-300df2d5bebd"
ANG=-78.2; EAVE=7.0; TOTAL=10.2
WALL=[0.94, 0.92, 0.87]; ROOF=[0.55, 0.57, 0.58]; ACCENT=[0.18, 0.22, 0.26]; TEXTURE="clapboard"
ANCHOR=(-72.8112059625, 44.1676319875)
FOOTPRINTS=[
 {'gersId': 'f998f75d-c778-4e4f-836f-300df2d5bebd', 'version': 1, 'outline': [[-72.8111665, 44.167882], [-72.8112908, 44.1678636], [-72.8112111, 44.1675859], [-72.811353, 44.167565], [-72.811329, 44.167481], [-72.8110991, 44.167515], [-72.8111175, 44.1675791], [-72.8110807, 44.1675843], [-72.8111665, 44.167882]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder
PANEL=[True,1.8]; install_panelization(Builder,PANEL)  # panelized walls/openings: painter renderers mis-sort single-quad walls over windows
PTS=footprint_from_wkb("010300000001000000090000001747e526ea3352c025cb49287d154640ec623f30ec3352c02b18f08d7c154640bd29f6e1ea3352c0a7e26b7473154640bc202235ed3352c0257a19c572154640f85278d0ec3352c0c7d97404701546402a14330ce93352c0734bab2171154640a6ed5f59e93352c01eff603b73154640ad3a06bfe83352c05ae9ff66731546401747e526ea3352c025cb49287d154640",-72.8112059625,44.1676319875)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.8)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # stage-5: dominant gable-front farmhouse, subordinate ell + carriage barn chain
    s.walls(-6.0,4.9,-1.4,8.7,0,7.0); s.roof_gable(-6.0,4.9,-1.4,8.7,7.0,10.4,axis='v',over=0.4)
    s.walls(-16.0,-6.0,0.2,7.6,0,4.4); s.roof_gable(-16.0,-6.0,0.2,7.6,4.4,6.9,axis='u',over=0.3)  # ell
    s.walls(-26.4,-16.0,-0.6,8.4,0,5.2); s.roof_gable(-26.4,-16.0,-0.6,8.4,5.2,8.0,axis='u',over=0.3)  # carriage barn
    for h0,h1 in ((1.0,3.1),(4.3,6.5)):  # 3x4-bay farmhouse
        W(((-6.0,-1.4),(4.9,-1.4)),[0.2,0.8],1.05,h0,h1); W(((4.9,8.7),(-6.0,8.7)),[0.2,0.5,0.8],1.05,h0,h1)
        W(((-6.0,8.7),(-6.0,-1.4)),[0.18,0.42,0.66,0.9],1.0,h0,h1); W(((4.9,-1.4),(4.9,8.7)),[0.18,0.42,0.66,0.9],1.0,h0,h1)
    s.win(((-6.0,-1.4),(4.9,-1.4)),0.5,1.25,0.25,2.9,'door')  # Greek Revival sidehall entrance
    s.win(((-6.0,-1.4),(4.9,-1.4)),0.5,1.35,2.98,3.42)
    for t in (0.36,0.64): s.win(((-6.0,-1.4),(4.9,-1.4)),t,0.55,0.7,2.9)
    s.box(-3.4,2.4,-3.3,-1.4,0,0.32,mat='trim'); s.box(-3.55,2.55,-3.45,-1.3,3.25,3.6,mat='roof')  # porch
    for u in (-3.2,-1.3,0.6,2.25): s.column(u,-3.2,0.32,3.25,r=0.13)
    s.rail(((-3.4,-3.3),(2.4,-3.3)),0.4,1.2,n=10)
    for (u,v) in ((-6.0,-1.4),(4.9,-1.4),(-6.0,8.7),(4.9,8.7)):  # paneled corner boards
        s.box(u-0.26,u+0.26,v-0.26,v+0.26,0,7.0,mat='trim')
    W(((-16.0,0.2),(-6.0,0.2)),[0.25,0.55,0.85],0.95,1.0,2.9); W(((-6.0,7.6),(-16.0,7.6)),[0.3,0.7],0.95,1.0,2.9)
    for u in (-13.5,-9.5): s.dormer(u,6.9,'N',4.75,w=1.1,h=1.25,depth=1.3)  # ell dormers
    for t in (0.28,0.72): s.win(((-26.4,-0.6),(-16.0,-0.6)),t,2.4,0.2,3.6,'door')  # carriage doors
    W(((-26.4,-0.6),(-16.0,-0.6)),[0.5],1.0,3.9,5.0)
    s.chimney(-0.5,3.6,9.5,11.3,w=0.85,mat='wall')
    s.band(-6.0,4.9,-1.4,8.7,6.55,7.0,mat='trim',off=0.11)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.0m/ridge 10.2m from 2.5 stories; Overture height 9.2m.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
