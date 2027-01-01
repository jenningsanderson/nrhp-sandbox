#!/usr/bin/env python3
"""Paw Paw Black School (149 North Amelia Street, Paw Paw).
Evidence: NOT-DIGITIZED: NPS Text and Photos PDFs are 1965-byte placeholders. Substitute: 1928 two-room school by Raymond Hunter, Collegiate Gothic Revival, rectangular brick-faced building over hollow ribbed terracotta block on raised concrete foundation, taught Black students through 8th grade until 1954, community social/civic center. NOT-DIGITIZED (cache-wv7 placeholders): tall classroom sash, flush arched entrance and plain gable/parapet cap INFERRED from style/type, labelled pending nomination form; no entrance tower, pyramid cap or chimney modelled.
MATCH: Top candidate score 90.0, point-in-footprint, 119.8 m2. Accepted.
Frame u at -69 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Gaps/inference labelled in README. Stage 5 fix: invented entrance tower/pyramid and hip removed, entrance re-rooted flush within the footprint, depth trimmed to the footprint trace; roof/openings remain INFERRED / not-digitized."""
import math, sys
from pathlib import Path
REF="100010588"; NAME='Paw Paw Black School'; GERS="0ed1c7d5-d531-4530-9ab9-13a794f45a45"
ANG=-69; EAVE=4.6; TOTAL=6.2
WALL=[0.56, 0.33, 0.25, 1]; ROOF=[0.34, 0.33, 0.32, 1]; ACCENT=[0.15, 0.18, 0.2, 1]; TEXTURE="brick"
ANCHOR=(-78.45959235, 39.53140445)
FOOTPRINTS=[
 {'gersId': '0ed1c7d5-d531-4530-9ab9-13a794f45a45', 'version': 1, 'outline': [[-78.4596656, 39.5314753], [-78.4595878, 39.5313139], [-78.4595191, 39.5313336], [-78.4595969, 39.531495], [-78.4596656, 39.5314753]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import Builder, UVSculptor, footprint_from_wkb, install_panelization, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000028c643296b9d53c0de10f46107c44340ffa8f2e2699d53c08234081802c44340ca98ccc2689d53c00ba249bd02c44340f3b51d096a9d53c0677e350708c4434028c643296b9d53c0de10f46107c44340",-78.45959235,39.53140445)
T,_th=uv_transform(ANG)
install_panelization(Builder,[True,2.2])
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)

    s.box(-9.45,9.45,-3.15,3.15,0,0.95,mat='trim')
    s.walls(-9.3,9.3,-3.05,3.05,0.95,4.6)
    s.roof_gable(-9.3,9.3,-3.05,3.05,4.6,6.2,axis='u',over=0.3)


    W(((9.3,-3.05),(9.3,3.05)),[0.5],1.35,0.95,3.9,'arch')
    for sgn in (-1,1):
        seg=((-9.3,3.05*sgn),(9.3,3.05*sgn))
        W(seg,[0.14,0.32,0.5,0.68,0.86],1.2,1.7,4.25)
    W(((-9.3,-3.05),(-9.3,3.05)),[0.3,0.7],1.0,1.7,4.25)


    s.band(-9.3,9.3,-3.05,3.05,4.25,4.6,mat='trim',off=0.09)
    s.band(-9.3,9.3,-3.05,3.05,0.95,1.25,mat='trim',off=0.07)
    for v in (-1.05,1.05): s.box(9.22,9.48,v-0.22,v+0.22,0.95,4.35,mat='trim')
    s.box(9.22,9.48,-1.27,1.27,4.05,4.35,mat='trim')
    for u,v in [(-9.3,-3.05),(-9.3,3.05),(9.3,-3.05),(9.3,3.05)]:
        s.box(u-0.2,u+0.2,v-0.2,v+0.2,0.95,4.6,mat='trim')
    s.steps(((9.3,-3.05),(9.3,3.05)),0.5,w=2.2,top=0.95,n=4)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.6 m / total 6.2 m INFERRED one tall classroom story on raised foundation; no Overture height.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=1,texture_from_stage=1,wall_color_from_stage=1))
if __name__=="__main__":
    main()
