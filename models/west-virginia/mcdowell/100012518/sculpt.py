#!/usr/bin/env python3
"""Henrietta Dismukes Hospital Nurses Home (21 Lavania Street, Kimball).
Evidence: NOT-DIGITIZED: NPS Text and Photos PDFs are 1965-byte placeholders. Substitute evidence: detached 11-room nurses' quarters (1929-32 Henrietta Dismukes Hospital, largest privately owned African American hospital in US at time; hospital burned 2013, nurses home survives at 21 Lavania St, listed Jan 2026). Form/materials not in substitute text: model is a conservative two-story gabled residence sized to the 103.4 m2 footprint, pale siding and regular sash labelled INFERENCE pending nomination form.
MATCH: Top candidate score 90.0, point-in-footprint, 103.4 m2. Accepted; identity by point/address, form inferred (flagged).
Frame u at 16 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Gaps/inference labelled in README."""
import math, sys
from pathlib import Path
REF="100012518"; NAME='Henrietta Dismukes Hospital Nurses Home'; GERS="74af202f-21f5-44ab-a5f6-ee372ceff359"
ANG=16; EAVE=6.4; TOTAL=9.2
WALL=[0.78, 0.72, 0.6, 1]; ROOF=[0.34, 0.33, 0.32, 1]; ACCENT=[0.16, 0.19, 0.22, 1]; TEXTURE="siding"
ANCHOR=(-81.505771275, 37.42796275)
FOOTPRINTS=[
 {'gersId': '74af202f-21f5-44ab-a5f6-ee372ceff359', 'version': 1, 'outline': [[-81.5057594, 37.4279376], [-81.5057232, 37.4279495], [-81.5057321, 37.4279666], [-81.5056985, 37.4279776], [-81.5057238, 37.4280262], [-81.5058955, 37.4279699], [-81.5058698, 37.4279206], [-81.5057679, 37.427954], [-81.5057594, 37.4279376]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import Builder, UVSculptor, footprint_from_wkb, install_panelization, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000900000041a9ac5c5e6054c0475dc6a8c6b642400635d7c45d6054c0766b990cc7b6424065822bea5d6054c0e1630b9cc7b64240b8c83d5d5d6054c0d5b551f8c7b64240c4735bc75d6054c0636a0190c9b6424063ec8497606054c01116bab7c7b642402ec2b92b606054c071242b1ac6b64240767753805e6054c0a0185932c7b6424041a9ac5c5e6054c0475dc6a8c6b64240",-81.505771275,37.42796275)
T,_th=uv_transform(ANG)
install_panelization(Builder,[True,2.2])
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)

    s.box(-6,6,-4.6,4.6,0,0.55,mat='trim')
    s.walls(-5.6,5.6,-4.2,4.2,0.55,6.4)
    s.roof_gable(-5.6,5.6,-4.2,4.2,6.4,9.2,axis='u',over=0.4)
    s.box(-2.2,2.2,4.2,6.0,0.55,1.0,mat='trim')
    s.roof_shed_v(-2.4,2.4,4.0,6.25,3.75,3.25,over=0.12)

        # openings/features

    W(((-5.6,4.2),(5.6,4.2)),[0.16,0.84],0.95,1.5,3.9); W(((-5.6,4.2),(5.6,4.2)),[0.16,0.5,0.84],0.95,4.5,6.1)
    W(((-5.6,4.2),(5.6,4.2)),[0.5],1.15,1.0,3.7,'door')
    for seg in [((-5.6,-4.2),(-5.6,4.2)),((5.6,-4.2),(5.6,4.2)),((-5.6,-4.2),(5.6,-4.2))]:
        W(seg,[0.28,0.72],0.95,1.6,3.9); W(seg,[0.28,0.72],0.95,4.5,6.1)

        # materials/refinement

    s.band(-5.6,5.6,-4.2,4.2,6.1,6.4,mat='trim',off=0.08)
    for u in (-2.0,2.0): s.column(u,5.75,1.0,3.25,r=0.1)
    s.chimney(3.6,0,8.0,9.9,w=0.7)
    s.steps(((-2.2,6.0),(2.2,6.0)),0.5,w=1.8,top=1.0,n=4)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.4 m / total 9.2 m INFERRED two-story residence proportion; no Overture height.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=1,texture_from_stage=1,wall_color_from_stage=1))
if __name__=="__main__":
    main()
