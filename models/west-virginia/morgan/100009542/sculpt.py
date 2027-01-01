#!/usr/bin/env python3
"""Paw Paw Old Mayor's Office and Jail (93 Lee Street, Paw Paw).
Evidence: NOT-DIGITIZED: NPS Text and Photos PDFs are 1965-byte placeholders. Substitute: 1893 Folk Victorian rectangular one-story woodframe building in two distinct sections, front mayor's office/council room, rear town jail, seat of government until 1977. NOT-DIGITIZED (cache-wv7 placeholders): gable roof, front porch and sash rhythm INFERRED from type/footprint, labelled pending nomination form; no chimney or other unevidenced feature modelled.
MATCH: Top candidate score 90.0, point-in-footprint, 49.8 m2 (4.7x11 m). Same GERS also claimed by Saint Charles 100010184 whose NPS point is duplicated here; that claim is identity-wrong and excluded, this building keeps the footprint. Accepted.
Frame u at -9 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Gaps/inference labelled in README. Stage 5 fix: frame rotated so the two-section long axis aligns the footprint trace, porch pulled inside that trace, unevidenced chimney removed, sash regularised; form remains INFERRED / not-digitized."""
import math, sys
from pathlib import Path
REF="100009542"; NAME="Paw Paw Old Mayor's Office and Jail"; GERS="4486f11e-37b8-47c9-9a40-99a3cd320ad3"
ANG=-9; EAVE=3.4; TOTAL=5.6
WALL=[0.88, 0.86, 0.8, 1]; ROOF=[0.36, 0.35, 0.34, 1]; ACCENT=[0.16, 0.19, 0.22, 1]; TEXTURE="clapboard"
ANCHOR=(-78.45899105, 39.5336707)
FOOTPRINTS=[
 {'gersId': '4486f11e-37b8-47c9-9a40-99a3cd320ad3', 'version': 1, 'outline': [[-78.4590283, 39.5336274], [-78.4589736, 39.5336205], [-78.4589538, 39.533714], [-78.4590085, 39.5337209], [-78.4590283, 39.5336274]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import Builder, UVSculptor, footprint_from_wkb, install_panelization, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000101c3cb8609d53c0f09f13e74dc443408d6eced25f9d53c0d2fc31ad4dc44340ff57c27f5f9d53c06cb587bd50c4434081053065609d53c0895869f750c44340101c3cb8609d53c0f09f13e74dc44340",-78.45899105,39.5336707)
T,_th=uv_transform(ANG)
install_panelization(Builder,[True,2.2])
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)

    s.box(-2.45,2.45,-5.3,5.3,0,0.45,mat='trim')
    s.walls(-2.3,2.3,0.2,4.55,0.45,3.4)
    s.roof_gable(-2.3,2.3,0.2,4.55,3.4,5.6,axis='v',over=0.3)
    s.walls(-2.3,2.3,-5.2,0.2,0.45,3.15)
    s.roof_gable(-2.3,2.3,-5.2,0.2,3.15,5.1,axis='v',over=0.3)
    # porch inside the footprint trace (v<=5.25), roof overhang only
    s.box(-2.3,2.3,4.55,5.25,0.45,0.85,mat='trim')
    s.roof_shed_v(-2.45,2.45,4.45,5.35,3.15,2.75,over=0.08)


    W(((-2.3,4.55),(2.3,4.55)),[0.5],1.1,0.85,3.05,'door')
    W(((-2.3,4.55),(2.3,4.55)),[0.16,0.84],0.75,1.4,2.95)
    for sgn in (-1,1):
        seg=((2.3*sgn,-5.2),(2.3*sgn,4.55))
        W(seg,[0.28,0.72],0.8,1.4,2.95)
    W(((-2.3,-5.2),(2.3,-5.2)),[0.5],0.65,1.7,2.8)


    s.band(-2.3,2.3,-5.2,4.55,3.12,3.4,mat='trim',off=0.07)
    s.box(-2.42,2.42,0.08,0.32,0.45,3.4,mat='trim')
    for u in (-2.05,2.05): s.column(u,5.05,0.85,2.75,r=0.11)
    s.box(-2.45,2.45,5.18,5.42,2.62,2.86,mat='trim')
    s.rail(((-2.15,5.12),(2.15,5.12)),0.85,1.62,n=10)
    s.steps(((-2.3,5.25),(2.3,5.25)),0.5,w=1.7,top=0.85,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 3.4 m / total 5.6 m INFERRED one-story gabled proportion; no Overture height.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=1,texture_from_stage=1,wall_color_from_stage=1))
if __name__=="__main__":
    main()
