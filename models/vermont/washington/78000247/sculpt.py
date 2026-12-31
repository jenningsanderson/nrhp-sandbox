#!/usr/bin/env python3
"""Nichols House (78000247), East Barre, Washington County, VT.
Evidence: Nichols House: 1.5-story clapboarded rectangular post-and-beam cape, wood shingle gable roof, central brick chimney, three bays across elevations, central south doorway with multi-paned transom, granite step (nomination description).
Evidence: Large projecting bay on west elevation c.1879; one-story frame ell east c.1880 with gable roof projecting as shallow front porch, small brick chimney.
Evidence: 1/1 windows painted to imitate 12/12. Footprint L-plan matches main block + ell.
Match: reassigned-assumptive: nearest footprint 0094e49c at 12.7m, L-plan matching house+ell; no closer candidate. Chosen 0094e49c-aaf4-48e0-8113-5711341764ac score 27.3 dist 12.7m.
Footprint problem: weak score (27.3); plan/distance converge, flagged
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 35.5 deg.
No procedural generator; explicit dimensions from evidence above. Stage-5 fix round addressing the independent stage-3 judge's largest discrepancy (see JUDGE.md); pending independent re-judge, no score claimed."""
import sys
from pathlib import Path
REF="78000247"; NAME='Nichols House'; GERS="0094e49c-aaf4-48e0-8113-5711341764ac"
ANG=35.5; EAVE=4.2; TOTAL=7.0
WALL=[0.46, 0.39, 0.31]; ROOF=[0.48, 0.44, 0.38]; ACCENT=[0.18, 0.22, 0.26]; TEXTURE="clapboard"
ANCHOR=(-72.4580287, 44.14955626)
FOOTPRINTS=[
 {'gersId': '0094e49c-aaf4-48e0-8113-5711341764ac', 'version': 1, 'outline': [[-72.4580039, 44.1496971], [-72.4581968, 44.1495977], [-72.4581234, 44.1495243], [-72.4580997, 44.1495366], [-72.4580103, 44.1494472], [-72.4579521, 44.1494772], [-72.4579782, 44.1495033], [-72.4579408, 44.1495225], [-72.4580277, 44.1496094], [-72.4579541, 44.1496473], [-72.4580039, 44.1496971]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder
PANEL=[True,1.8]; install_panelization(Builder,PANEL)  # panelized walls/openings: painter renderers mis-sort single-quad walls over windows
PTS=footprint_from_wkb("0103000000010000000b00000030fc96ef4f1d52c02c674a462913464070c8ab18531d52c046877604261346401222cfe4511d52c0893abd9c23134640ad736781511d52c00b47eb0324134640cbee6e0a501d52c0483dfa15211346409c2853164f1d52c0b3bfa21122134640fbd1cb834f1d52c0711294ec2213464043e0ede64e1d52c012c2a38d23134640600a6a53501d52c04c169c66261346406ca4b61e4f1d52c0a4b789a42713464030fc96ef4f1d52c02c674a4629134640",-72.4580287,44.14955626)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.8)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # stage-5 rescaled plan: dominant 1.5-story cape + subordinate one-story east ell
    s.walls(-6.0,4.0,2.0,9.5,0,4.2); s.roof_gable(-6.0,4.0,2.0,9.5,4.2,7.1,axis='u',over=0.35)
    s.walls(4.0,10.2,3.2,8.2,0,3.0); s.roof_gable(4.0,10.2,3.2,8.2,3.0,4.9,axis='u',over=0.3)
    W(((-6.0,2.0),(4.0,2.0)),[0.18,0.82],1.05,1.0,2.9); W(((4.0,9.5),(-6.0,9.5)),[0.18,0.5,0.82],1.05,1.0,2.9)
    W(((-6.0,9.5),(-6.0,2.0)),[0.3,0.7],1.0,1.0,2.9); W(((4.0,2.0),(4.0,9.5)),[0.3,0.7],1.0,1.0,2.9)
    W(((-6.0,2.0),(4.0,2.0)),[0.18,0.5,0.82],0.95,3.35,4.05)
    s.win(((-6.0,2.0),(4.0,2.0)),0.5,1.2,0.25,2.75,'door')  # central south doorway
    s.win(((-6.0,2.0),(4.0,2.0)),0.5,1.25,2.82,3.25)  # multi-paned transom
    s.steps(((-6.0,2.0),(4.0,2.0)),0.5,w=1.9,top=0.35,n=2)  # granite step
    s.box(-7.7,-6.0,4.2,7.6,0.35,3.7,mat='wall'); s.box(-7.95,-5.85,4.0,7.8,3.7,4.0,mat='roof')  # projecting west bay
    for t in (0.25,0.5,0.75): s.win(((-7.7,7.6),(-7.7,4.2)),t,0.95,1.0,3.3)
    s.win(((-7.7,4.2),(-6.0,4.2)),0.5,0.9,1.0,3.3); s.win(((-6.0,7.6),(-7.7,7.6)),0.5,0.9,1.0,3.3)
    W(((4.0,3.2),(10.2,3.2)),[0.25,0.55,0.85],0.95,0.95,2.6); W(((10.2,8.2),(4.0,8.2)),[0.3,0.7],0.95,0.95,2.6)
    W(((10.2,3.2),(10.2,8.2)),[0.5],0.95,0.95,2.6)
    s.win(((4.0,3.2),(10.2,3.2)),0.12,1.05,0.2,2.55,'door')
    s.chimney(-1.0,5.75,6.3,8.1,w=0.9,mat='wall'); s.chimney(7.2,5.7,4.2,5.7,w=0.6,mat='wall')
    s.band(-6.0,4.0,2.0,9.5,0,0.5,mat='trim',off=0.07)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.2m/ridge 7.0m from 1.5 stories; Overture height 6.6m.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
