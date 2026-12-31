#!/usr/bin/env python3
"""Castle Dale High School Shop (300 N. Center St., Castle Dale).
Evidence: Castle Dale High School Shop: one-story brick PWA Moderne building, low-pitched parapeted gable roof, large low-relief pilasters with abstract torch-like decorative capitals breaking side walls into vertical window panels, 1965 concrete-block shed addition on one end.
MATCH: REASSIGNED: top candidate 6f897fc3 (44 m2, 7.1 m) rejected as shed/outbuilding, far too small for school shop; chosen c33d260b (533 m2, 20.7x39.6 m, 33.4 m south) size/form convergent with long shop building in photo. Identity held.
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean,
never the NRHP point. No procedural generator; explicit dimensions
from evidence above. Unseen elevations follow documented bay rhythm;
gaps/inference labelled in Evidence.
Stage 5 fix round (judge HELD): see README stage-5 note."""
import math, sys
from pathlib import Path
REF="85000804"; NAME='Castle Dale High School Shop'; GERS="c33d260b-7121-4cc1-a46f-cd70673a33c9"
ANG=0; EAVE=4.6; TOTAL=6.0
WALL=[0.6, 0.36, 0.28, 1]; ROOF=[0.42, 0.4, 0.38, 1]; ACCENT=[0.8, 0.76, 0.68, 1]; TEXTURE="brick"
ANCHOR=(-111.02134817999999, 39.21590222)
FOOTPRINTS=[
 {'gersId': 'c33d260b-7121-4cc1-a46f-cd70673a33c9', 'version': 5, 'outline': [[-111.0214683, 39.215817], [-111.0214704, 39.2157279], [-111.0213064, 39.2157259], [-111.0213043, 39.215821], [-111.0212354, 39.2158199], [-111.0212304, 39.2160629], [-111.0213374, 39.2160649], [-111.0213374, 39.2160829], [-111.0213934, 39.2160839], [-111.0213984, 39.2158159], [-111.0214683, 39.215817]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b000000a59993bc5fc15bc0de7536e49f9b4340407562c55fc15bc0d9aac9f89c9b434083cc84155dc15bc039b302e89c9b4340e8f0b50c5dc15bc01f65c405a09b43401e21b9eb5bc15bc0ba298afc9f9b4340956bc0d65bc15bc080b0f8f2a79b4340a0cb8a975dc15bc021a8bf03a89b4340a0cb8a975dc15bc0c85cbe9aa89b43406a566c825ec15bc098d821a3a89b4340f30b65975ec15bc0793afcda9f9b4340a59993bc5fc15bc0de7536e49f9b4340",-111.02134817999999,39.21590222)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)
    s.walls(-10.1411,9.7582,-16.4904,19.6829,0,4.6)  # main shop block
    s.roof_gable(-9.7,9.3,-16.1,19.3,4.85,5.75,axis='v',over=0.08,gable='roof')  # low gable inset behind parapet
    s.band(-10.1411,9.7582,-16.4904,19.6829,4.55,5.3,mat='wall',off=0.16)  # flat parapet, not hip
    s.walls(-9.3411,8.9582,-19.1904,-16.4904,0,3.6,mat='accent'); s.box(-9.3411,8.9582,-19.1904,-16.4904,3.6,3.85,mat='roof')  # 1965 block shed addition
    for t in (0.11,0.27,0.43,0.59,0.75,0.9): W((9.7582,-16.4904),(9.7582,19.6829),[t],3.1,0.95,4.15); W((-10.1411,19.6829),(-10.1411,-16.4904),[t],3.1,0.95,4.15)  # tall vertical window panels between pilasters
    W((-10.1411,19.6829),(9.7582,19.6829),[0.3,0.7],1.6,1.1,3.7); W((-10.1411,19.6829),(9.7582,19.6829),[0.5],1.6,0,3.2,'door')
    for v in (-15,-9.2,-3.4,2.4,8.2,14,18.8): s.box(9.36,10.08,v-0.55,v+0.55,0,5.05,mat='trim'); s.box(-10.46,-9.74,v-0.55,v+0.55,0,5.05,mat='trim')  # pilasters at bay spacing
    for v in (-15,-9.2,-3.4,2.4,8.2,14,18.8): s.box(9.26,10.18,v-0.72,v+0.72,4.05,4.62,mat='accent'); s.box(-10.56,-9.64,v-0.72,v+0.72,4.05,4.62,mat='accent'); s.pyramid(9.72,v,0.42,0.62,4.62,5.3,mat='accent'); s.pyramid(-10.1,v,0.42,0.62,4.62,5.3,mat='accent')  # abstract torch capitals
    s.band(-10.1411,9.7582,-16.4904,19.6829,4.35,4.68,mat='trim',off=0.14)  # parapet cap
    for v in (-12.1,-6.3,-0.5,5.3,11.1,16.4): s.column(9.85,v,0.95,4.15,0.09,mat='trim'); s.column(-10.23,v,0.95,4.15,0.09,mat='trim')  # window-panel mullions
    W((-9.3411,-19.1904),(8.9582,-19.1904),[0.3,0.7],1.8,1.0,3.0); W((-9.3411,-19.1904),(8.9582,-19.1904),[0.5],1.6,0,3.0,'door')  # 1965 block addition openings, contrasting material
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave/parapet 4.6/ridge 6.0 m one-story shop photo proportion; no Overture height.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
