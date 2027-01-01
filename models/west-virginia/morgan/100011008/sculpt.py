#!/usr/bin/env python3
"""Nixon, Senator P. E., House (40 Winchester Street, Paw Paw).
Evidence: NOT-DIGITIZED: NPS Text and Photos PDFs are 1965-byte placeholders. Substitute nomination form via WV SHPO: 1909 Queen Anne, 2-story red brick ~3000 SF on raised concrete foundation at Winchester/Lee corner, wraparound covered porch on two street elevations, each street facade has 2-story three-sided bay capped with gable finished in white fishscale wood shakes, entries on both streets. NOT-DIGITIZED NPS PDFs (cache-wv7 placeholders); WV SHPO substitute form is the evidence. Hip roof form/sash rhythm INFERRED from Queen Anne type, labelled unverified against a photo.
MATCH: Top candidate score 90.0, point-in-footprint, 174.8 m2 incl. porch trace. Accepted.
Frame u at 22 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Gaps/inference labelled in README. Stage 5 fix: three sash per bay per floor on angled faces, both wraparound porch runs continuous with columns/rails/fascia and dual entries, porch/bay projection trimmed toward the porch-trace footprint (remaining overhang documented). Stage 6 fix: porch deck/roof and both bays trimmed further to the footprint trace (north porch edge 6.9->6.15 m, east porch edge 8.1->7.75 m, bay faces 6.3->5.85 m and 7.9->7.45 m in model frame; columns/rails/fascia/steps moved in with them, wraparound runs and dual entries kept continuous); hip roof remains inferred/unverified (NPS not digitized)."""
import math, sys
from pathlib import Path
REF="100011008"; NAME='Nixon, Senator P. E., House'; GERS="be959f2d-a92e-4ffd-b422-18a8bcecb464"
ANG=22; EAVE=7.0; TOTAL=10.6
WALL=[0.57, 0.32, 0.24, 1]; ROOF=[0.34, 0.33, 0.35, 1]; ACCENT=[0.15, 0.18, 0.2, 1]; TEXTURE="brick"
ANCHOR=(-78.45768050000001, 39.53410905)
FOOTPRINTS=[
 {'gersId': 'be959f2d-a92e-4ffd-b422-18a8bcecb464', 'version': 2, 'outline': [[-78.4578022, 39.5341166], [-78.4577613, 39.5340384], [-78.4575588, 39.5341015], [-78.4575997, 39.5341797], [-78.4578022, 39.5341166]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import Builder, UVSculptor, footprint_from_wkb, install_panelization, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000005c4299a14c9d53c017a0c8ee5dc44340f7370df64b9d53c07267cb5e5bc44340cf7fb4a4489d53c04d9f1d705dc44340348a4050499d53c0f3d71a0060c443405c4299a14c9d53c017a0c8ee5dc44340",-78.45768050000001,39.53410905)
T,_th=uv_transform(ANG)
install_panelization(Builder,[True,2.2])
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)

    s.box(-7.0,7.75,-5.4,6.15,0,0.7,mat='trim')
    s.walls(-6.8,6.8,-5.2,5.2,0.7,7.0)
    s.roof_hip(-6.8,6.8,-5.2,5.2,7.0,10.6,inset=4.8,over=0.45)
    s.prism([(6.8,-2.0),(7.45,-1.1),(7.45,1.1),(6.8,2.0)],0.7,7.0,cap='roof')
    s.prism([(-2.0,5.2),(-1.1,5.85),(1.1,5.85),(2.0,5.2)],0.7,7.0,cap='roof')
    s.box(-6.8,7.75,5.2,6.15,0.7,1.1,mat='trim'); s.box(6.8,7.75,-5.2,6.15,0.7,1.1,mat='trim')
    s.roof_shed_v(-7.0,7.85,5.0,6.3,4.35,3.85,over=0.1)
    s.roof_shed_u(6.6,7.85,-5.4,6.15,4.35,3.85,over=0.1)


    for h0,h1 in [(1.6,4.0),(4.7,6.7)]:
        W(((7.45,-1.1),(7.45,1.1)),[0.5],0.85,h0,h1)
        W(((6.8,-2.0),(7.45,-1.1)),[0.5],0.65,h0,h1)
        W(((7.45,1.1),(6.8,2.0)),[0.5],0.65,h0,h1)
        W(((-1.1,5.85),(1.1,5.85)),[0.5],0.85,h0,h1)
        W(((-2.0,5.2),(-1.1,5.85)),[0.5],0.65,h0,h1)
        W(((1.1,5.85),(2.0,5.2)),[0.5],0.65,h0,h1)
    W(((6.8,-5.2),(6.8,5.2)),[0.18,0.82],0.95,1.6,4.0); W(((6.8,-5.2),(6.8,5.2)),[0.18,0.82],0.95,4.7,6.7)
    W(((-6.8,5.2),(6.8,5.2)),[0.16,0.84],0.95,1.6,4.0); W(((-6.8,5.2),(6.8,5.2)),[0.16,0.84],0.95,4.7,6.7)
    W(((6.8,-5.2),(6.8,5.2)),[0.5],1.2,1.1,3.9,'door')
    W(((-6.8,5.2),(6.8,5.2)),[0.5],1.2,1.1,3.9,'door')
    for seg in [((-6.8,-5.2),(-6.8,5.2)),((-6.8,-5.2),(6.8,-5.2))]:
        W(seg,[0.28,0.72],0.95,1.6,4.0); W(seg,[0.28,0.72],0.95,4.7,6.7)


    s.band(-6.8,6.8,-5.2,5.2,6.65,7.0,mat='trim',off=0.08)
    # white fishscale gable caps over bays (trim material)
    s.roof_gable(6.6,7.55,-2.1,2.1,7.0,8.9,axis='u',over=0.1,mat='trim',gable='trim')
    s.roof_gable(-2.1,2.1,5.0,5.95,7.0,8.9,axis='v',over=0.1,mat='trim',gable='trim')
    s.box(-7.0,7.85,6.13,6.38,3.62,3.92,mat='trim'); s.box(7.65,7.9,-5.4,6.38,3.62,3.92,mat='trim')
    s.brackets(((-6.7,6.28),(7.6,6.28)),3.62,n=15)
    s.brackets(((7.78,-5.1),(7.78,5.9)),3.62,n=12)
    for u in range(-6,8,2): s.column(min(u,7.5),5.95,1.1,3.85,r=0.12)
    for v in range(-5,7,2): s.column(7.5,v,1.1,3.85,r=0.12)
    s.rail(((-6.7,5.98),(7.55,5.98)),1.1,1.95,n=24)
    s.rail(((7.55,-5.1),(7.55,5.98)),1.1,1.95,n=20)
    s.steps(((-6.8,6.15),(6.8,6.15)),0.5,w=2.0,top=1.1,n=4)
    s.steps(((7.75,-5.2),(7.75,5.2)),0.5,w=2.0,top=1.1,n=4)
    s.chimney(-4,-2.5,8.8,11.2,w=0.8)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.0 m / total 10.6 m from two stories + Queen Anne gables; Overture height 4.84 m not used as total.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=1,texture_from_stage=1,wall_color_from_stage=1))
if __name__=="__main__":
    main()
