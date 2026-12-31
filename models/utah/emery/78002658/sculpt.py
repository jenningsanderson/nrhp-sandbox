#!/usr/bin/env python3
"""Ferron Presbyterian Church and Cottage (Mill Rd. and 3rd West, Ferron).
Evidence: Ferron Presbyterian Church (1908-11) and Cottage: Late Gothic Revival locally quarried stone and brick, two stories with half first story below ground, T-shape plan bottom of T east, bell tower at southeastern intersection with crenellations and arched belfry openings, wood-shingle gable roofs with gingerbread gable ornament, large arched window east gable. Cottage/manse (two-story, brick first/frame shingle second, hip roof) is separate contributing building, NOT modelled.
MATCH: REASSIGNED by name/form: candidate named Old Presbyterian Church, 280 m2, 16.2x24.6 m T-plan trace, 291.5 m from NRHP point (point/address Mill Rd & 3rd West appears mislocated); nearest unnamed houses rejected. Identity held pending field verify.
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean,
never the NRHP point. No procedural generator; explicit dimensions
from evidence above. Unseen elevations follow documented bay rhythm;
gaps/inference labelled in Evidence.
Stage 5 fix round (judge HELD): see README stage-5 note."""
import math, sys
from pathlib import Path
REF="78002658"; NAME='Ferron Presbyterian Church and Cottage'; GERS="a36eba0a-a111-450a-898c-d83a9b9a7eb2"
ANG=0; EAVE=6.0; TOTAL=12.2
WALL=[0.74, 0.64, 0.52, 1]; ROOF=[0.36, 0.3, 0.27, 1]; ACCENT=[0.55, 0.45, 0.36, 1]; TEXTURE="ashlar"
ANCHOR=(-111.13909071111111, 39.09278340555555)
FOOTPRINTS=[
 {'gersId': 'a36eba0a-a111-450a-898c-d83a9b9a7eb2', 'version': 1, 'outline': [[-111.1391707, 39.0928099], [-111.1391846, 39.0928098], [-111.1391837, 39.0927506], [-111.1391606, 39.0927405], [-111.1391581, 39.092663], [-111.1390639, 39.0926648], [-111.1390647, 39.0926882], [-111.1390728, 39.092688], [-111.1390742, 39.0927301], [-111.1389969, 39.0927317], [-111.1389995, 39.092808], [-111.1390385, 39.0928072], [-111.1390399, 39.0928505], [-111.1390491, 39.0928533], [-111.1390493, 39.0928675], [-111.1390771, 39.0928672], [-111.1390774, 39.0928859], [-111.1391718, 39.0928851], [-111.1391707, 39.0928099]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000013000000ee43392ce8c85bc05d9fde31e18b4340d6468666e8c85bc0c8df0731e18b4340b9e8bf62e8c85bc09ad76c40df8b43401279dc01e8c85bc0e141b3ebde8b43404e1e60f7e7c85bc04e469561dc8b434078a3456ce6c85bc0c5beae70dc8b4340cca1a06fe6c85bc0d0dcf934dd8b4340d7f09991e6c85bc0a75d4c33dd8b4340e92d7997e6c85bc06a6d7594de8b4340b4ef4053e5c85bc0b866e1a1de8b434043aa285ee5c85bc05167ee21e18b4340a298bc01e6c85bc0ab6a381be18b4340b4d59b07e6c85bc068757286e28b43407242322ee6c85bc0b069ef9de28b43400702092fe6c85bc03eae0d15e38b4340d707a3a3e6c85bc0806f8912e38b43403727e5a4e6c85bc0386167afe38b4340a161d630e8c85bc09164b1a8e38b4340ee43392ce8c85bc05d9fde31e18b4340",-111.13909071111111,39.09278340555555)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)
    s.box(-8.1118,8.1051,-13.3096,11.3297,0,0.9,mat='trim')  # raised stone base
    s.walls(-7.7118,1.0,-11.3096,10.9297,0.9,6.0)  # T crossbar west
    s.roof_gable(-7.7118,1.0,-11.3096,10.9297,6.0,9.6,axis='v',over=0.45)
    s.walls(1.0,7.7051,-4.5,4.5,0.9,6.0); s.roof_gable(1.0,7.7051,-4.5,4.5,6.0,9.6,axis='u',over=0.45)  # T stem east
    s.walls(0.55,3.15,-7.45,-4.35,0.9,11.0); s.box(0.4,3.3,-7.6,-4.2,11.0,11.35,mat='trim')  # SE bell tower, raised/narrowed to photo proportion
    W((7.7051,-4.5),(7.7051,4.5),[0.5],2.85,1.9,7.5,'arch')  # great east arched window, enlarged
    W((1.0,4.5),(7.7051,4.5),[0.35,0.7],1.0,2.2,5.2,'gothic'); W((1.0,-4.5),(7.7051,-4.5),[0.55,0.85],1.0,2.2,5.2,'gothic')
    W((-7.7118,10.9297),(1.0,10.9297),[0.5],1.8,2.4,6.4,'arch')  # north gable window
    W((3.15,-7.45),(3.15,-4.35),[0.5],1.15,8.1,10.55,'arch'); W((0.55,-4.35),(3.15,-4.35),[0.5],1.15,8.1,10.55,'arch'); W((3.15,-7.45),(3.15,-4.35),[0.5],0.95,4.6,6.6,'arch')  # tall belfry + mid tower arch
    W((3.15,-7.45),(3.15,-4.35),[0.5],1.25,0.9,3.5,'door')  # tower entrance
    for u in (0.75,1.85,2.95): s.box(u-0.3,u+0.3,-7.72,-7.18,11.35,12.2,mat='wall'); s.box(u-0.3,u+0.3,-4.62,-4.08,11.35,12.2,mat='wall')  # crenellations
    for v in (-7.25,-5.9,-4.55): s.box(2.95,3.49,v-0.3,v+0.3,11.35,12.2,mat='wall'); s.box(0.21,0.75,v-0.3,v+0.3,11.35,12.2,mat='wall')
    s.band(-7.7118,1.0,-11.3096,10.9297,5.7,6.02,mat='trim',off=0.09)  # gingerbread eave band approx
    s.chimney(-4.0,6.0,8.2,9.8,0.8,mat='accent')
    s.win(((7.7051,-4.5),(7.7051,4.5)),0.5,0.8,7.85,8.65,'disc')  # gable roundel above great window
    s.brackets(((1.0,4.72),(7.7051,4.72)),5.75,n=9); s.brackets(((1.0,-4.72),(7.7051,-4.72)),5.75,n=9)  # gingerbread eave brackets
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.0/ridge 9.6/tower 10.8 m from photo proportion; no Overture height.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
