#!/usr/bin/env python3
"""Rathbun House (85001651), North Kingstown, Washington County, RI.
Evidence: Mid-18th-century 1.5-storey five-bay centre-chimney house under steep gable roof, unpainted shingles, flat corner boards, heavy cornice moulding, simple south entry slightly off centre, 2/1 sash, rebuilt brick chimney and concrete-block foundation (Section 7).
Evidence: Photo p.1 viewed: weathered shingle walls/roof, white-trimmed windows, south five-bay front, gable end two windows plus attic window.
Match: Chosen top 2d8ecdf6 score 36.7 (>=34) dist 3.3m area 93.3m2; rejected small outbuildings 8e6640cc/5a5cd752. Identity: strong, held pending judge.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 12 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement (candidate)."""
import sys
from pathlib import Path
REF="85001651"; NAME="Rathbun House"; GERS="2d8ecdf6-b6a0-4509-a7be-7b8f823826c9"
ANG=12; EAVE=3.0; TOTAL=6.4
WALL=[0.45, 0.38, 0.32]; ROOF=[0.42, 0.38, 0.34]; ACCENT=[0.5, 0.3, 0.24]; TEXTURE="shingle"
ANCHOR=(-71.50507710000, 41.57241287500)
FOOTPRINTS=[
 {'gersId': '2d8ecdf6-b6a0-4509-a7be-7b8f823826c9', 'version': 4, 'outline': [[-71.5051514, 41.5724411], [-71.5051268, 41.5723628], [-71.5050028, 41.5723846], [-71.5050274, 41.572463], [-71.5051514, 41.5724411]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000d5a1896654e051c071b1fdbf45c9444052955bff53e051c037b9292f43c94440dc9843f751e051c0f5dd08e643c944405fa5715e52e051c0c495b37746c94440d5a1896654e051c071b1fdbf45c94440",-71.50507710000,41.57241287500)
T,_th=uv_transform(ANG)

def build():
    s=UVSculptor(PTS,T,_th)
    # stage-1 massing
    s.walls(-6,6,-4,4,0,3.0); s.roof_gable(-6,6,-4,4,3.0,6.4,axis="u")
    # stage-2 identity/openings
    s.chimney(0,0,4.8,7.3,w=1.1,mat="accent")
    s.win(((-6,-4),(6,-4)),0.56,1.1,0,2.4,"door")
    for u in (-4.5,-2.2,2.8,4.8): s.win(((-6,-4),(6,-4)),(u+6)/12,1.0,0.9,2.5)
    for u in (-4.5,-2.2,0,2.8,4.8): s.win(((-6,4),(6,4)),(u+6)/12,1.0,0.9,2.5)
    for u in (-6,6):
        for v in (-2,2): s.win(((u,-4),(u,4)),(v+4)/8,0.9,0.9,2.5)
        s.win(((u,-4),(u,4)),0.5,0.8,3.7,5.1)
    # stage-3 materials/refinement
    for u in (-6,6):
        for v in (-4,4): s.box(u-0.14,u+0.14,v-0.14,v+0.14,0,3.0,mat="trim")
    s.band(-6,6,-4,4,2.72,3.05,mat="trim",off=0.12); s.band(-6,6,-4,4,0,0.4,mat="accent",off=0.06)
    s.steps(((-6,-4),(6,-4)),0.56,w=1.8,top=0.3,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 3.0m/ridge 6.4m from 1.5 storeys, steep roof and Overture ML height 6.64m.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
