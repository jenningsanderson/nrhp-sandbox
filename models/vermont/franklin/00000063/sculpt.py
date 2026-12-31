#!/usr/bin/env python3
"""District No. 2 School (00000063), Georgia, Franklin County, VT.
Evidence: 1-story 1843 vernacular Greek Revival stone school, rectangular 2x2-bay gable-front block, dolomite limestone ashlar, asphalt gable roof, centred south entrance with gabled hood (Section 7).
Evidence: 1931 wood-frame clapboard ell east with perpendicular gable, brick chimney at junction, banks of four sash on east/north.
Evidence: Photos show stone gable-front block beside white clapboard ell and window banks.
Match: defensible weak match: nearest footprint 20.4m, rectangle contains stone block + ell. Chosen ec7652bc-3815-4846-851b-47b383713718 score 19.6 dist 20.4m.
Footprint problem: merged/simplified rectangle: stone school and ell modelled as two blocks inside one footprint
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 0.0 deg.
No procedural generator; explicit dimensions from evidence above.
Stage-5 fix (independent judge stage 3, mean 2.50 HELD): white clapboard ell distinguished from ashlar stone school, gabled entrance hood, duplicate ell sash removed, dark glazing, wall baseColorFactor."""
import sys
from pathlib import Path
REF="00000063"; NAME='District No. 2 School'; GERS="ec7652bc-3815-4846-851b-47b383713718"
ANG=0.0; EAVE=3.6; TOTAL=6.0
WALL=[0.6, 0.54, 0.45, 1]; ROOF=[0.28, 0.28, 0.3, 1]; ACCENT=[0.13, 0.17, 0.22, 1]; TEXTURE="ashlar"
ANCHOR=(-73.1564809, 44.756097)
FOOTPRINTS=[
 {'gersId': 'ec7652bc-3815-4846-851b-47b383713718', 'version': 1, 'outline': [[-73.1563964, 44.756053], [-73.1563964, 44.756141], [-73.1565654, 44.756141], [-73.1565654, 44.756053], [-73.1563964, 44.756053]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000094cd0b66024a52c077853e58c660464094cd0b66024a52c01615713ac9604640da2be22a054a52c01615713ac9604640da2be22a054a52c077853e58c660464094cd0b66024a52c077853e58c6604640",-73.1564809,44.756097)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    s.walls(-6.7,-0.5,-4.9,4.9,0,3.6)
    s.roof_gable(-6.7,-0.5,-4.9,4.9,3.6,6.0,axis='v')
    s.walls(-0.5,6.7,-4.9,4.9,0,3.2,mat='trim')  # white clapboard ell vs stone school
    s.roof_gable(-0.5,6.7,-4.9,4.9,3.2,5.4,axis='u',gable='trim')
    W(((-6.7,-4.9),(-0.5,-4.9)),[0.25, 0.75],1.05,1.0,2.9,'rect')
    W(((-0.5,4.9),(-6.7,4.9)),[0.25, 0.75],1.05,1.0,2.9,'rect')
    W(((-6.7,4.9),(-6.7,-4.9)),[0.25, 0.75],1.05,1.0,2.9,'rect')
    W(((-0.5,-4.9),(-0.5,4.9)),[0.25, 0.75],1.05,1.0,2.9,'rect')
    W(((-0.5,-4.9),(6.7,-4.9)),[0.125, 0.375, 0.625, 0.875],1.05,1.2,2.8,'rect')
    W(((6.7,4.9),(-0.5,4.9)),[0.125, 0.375, 0.625, 0.875],1.05,1.2,2.8,'rect')
    W(((-0.5,4.9),(-0.5,-4.9)),[0.5],1.05,1.2,2.8,'rect')
    W(((6.7,-4.9),(6.7,4.9)),[0.5],1.05,1.2,2.8,'rect')
    s.win(((-6.7,-4.9),(-0.5,-4.9)),0.5,1.25,0.25,2.85,'door')
    s.roof_gable(-4.75,-2.45,-5.85,-4.85,2.85,3.5,axis='v',over=0.04)  # gabled entrance hood
    s.steps(((-6.7,-4.9),(-0.5,-4.9)),0.5,w=1.6,top=0.4,n=2)
    s.chimney(-0.5,0,5.0,6.6,w=0.7,mat='wall')  # brick chimney at junction
    s.band(-6.7,-0.5,-4.9,4.9,3.3,3.6,mat='trim',off=0.08)
    s.band(-0.5,6.7,-4.9,4.9,2.95,3.2,mat='trim',off=0.08)  # ell cornice
    s.band(-6.7,-0.5,-4.9,4.9,0,0.45,mat='roof',off=0.05)  # stone foundation
    for u in (-6.55,-0.65): s.box(u-0.09,u+0.09,-5.02,-4.82,0,3.6,mat='trim')  # Greek Revival corner pilasters
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 3.6m/ridge 6.0m, 1 story + steep gable; Overture height 6.0m agrees.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
