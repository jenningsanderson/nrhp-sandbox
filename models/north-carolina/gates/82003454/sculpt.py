#!/usr/bin/env python3
"""Freeman House (82003454), N of Gates on US 13, Gates.
Evidence: Freeman/Stateline House: dominant two-story five-bay frame structure, beaded weatherboards, brick foundation, one-story shed porch over three bays on tapered square posts with railing, standing-seam tin gable roof, molded box cornice, exterior end chimneys (south stepped double-shoulder), asymmetrical front fenestration. NPS PDFs not digitized; NC HPO nomination text extract read, no photo viewed. East front inferred from east side of US13.
MATCH: Nearest 18.8m, score 21.2, 249.9m2 on NC/VA line at US13; 373m2 neighbour west rejected (across highway scale/position). Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0deg; rects/windows/features hand-specified below. No procedural generator."""
import math, sys
from pathlib import Path
REF="82003454"; NAME='Freeman House'; GERS="cd610a2f-ef8d-4de7-aec4-0e9fa2f3eb0f"
ANG=0; EAVE=6.3; TOTAL=9.5
WALL=[0.94, 0.92, 0.86, 1]; ROOF=[0.62, 0.64, 0.66, 1]; ACCENT=[0.58, 0.36, 0.29, 1]; TEXTURE="wood"
ANCHOR=(-76.75472294,36.55074651)
FOOTPRINTS=[
 {'gersId': 'cd610a2f-ef8d-4de7-aec4-0e9fa2f3eb0f', 'version': 2, 'outline': [[-76.7547994, 36.5506924], [-76.7547988, 36.5506583], [-76.7546557, 36.5506601], [-76.754657, 36.5507314], [-76.7545934, 36.5507322], [-76.7545945, 36.5507874], [-76.7546571, 36.5507866], [-76.7546577, 36.5508132], [-76.7547306, 36.5508122], [-76.7547301, 36.5507854], [-76.754799, 36.5507845], [-76.7547985, 36.5507578], [-76.7548253, 36.5507575], [-76.754824, 36.5506921], [-76.7547994, 36.5506924]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000f000000968224a24e3053c0f013ac167d464240d843a09f4e3053c0afe29ef87b4642405ccf6b474c3053c0265bb8077c464240a3acdf4c4c3053c0adf0d35d7e464240c2b11d424b3053c054ed89647e46424074cfba464b3053c041069733804642406e0c4b4d4c3053c09b09e12c804642402c4bcf4f4c3053c0411a040c81464240971293814d3053c0719ea00381464240a3337a7f4d3053c0a10ed022804642406d0377a04e3053c06552431b8046424079245e9e4e3053c02a82493b7f464240606cc60e4f3053c06c43c5387f464240198f52094f3053c031d527147d464240968224a24e3053c0f013ac167d464240",-76.75472294,36.55074651)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing (hand-specified rects from footprint plan)
    s.walls(-6.8,5.9,-9.7,7.4,0,6.3)
    s.roof_gable(-6.8,5.9,-9.7,7.4,6.3,9.1,axis='v',over=0.35)
    s.walls(5.9,11.6,-1.7,4.5,0,3.4)
    s.roof_gable(5.9,11.6,-1.7,4.5,3.4,5.2,axis='u',over=0.35)
    # Stage 2: openings / bay rhythm
    s.win(((5.9,-9.7),(5.9,7.4)),0.12,1.0,1.0,3.0,'rect')
    s.win(((5.9,-9.7),(5.9,7.4)),0.3,1.0,1.0,3.0,'rect')
    s.win(((5.9,-9.7),(5.9,7.4)),0.5,1.0,1.0,3.0,'rect')
    s.win(((5.9,-9.7),(5.9,7.4)),0.7,1.0,1.0,3.0,'rect')
    s.win(((5.9,-9.7),(5.9,7.4)),0.88,1.0,1.0,3.0,'rect')
    s.win(((5.9,-9.7),(5.9,7.4)),0.12,1.0,3.9,5.9,'rect')
    s.win(((5.9,-9.7),(5.9,7.4)),0.3,1.0,3.9,5.9,'rect')
    s.win(((5.9,-9.7),(5.9,7.4)),0.5,1.0,3.9,5.9,'rect')
    s.win(((5.9,-9.7),(5.9,7.4)),0.7,1.0,3.9,5.9,'rect')
    s.win(((5.9,-9.7),(5.9,7.4)),0.88,1.0,3.9,5.9,'rect')
    s.win(((5.9,-9.7),(5.9,7.4)),0.5,1.2,0.25,2.95,'door')
    s.win(((-6.8,-9.7),(-6.8,7.4)),0.25,0.95,1.0,3.0,'rect')
    s.win(((-6.8,-9.7),(-6.8,7.4)),0.5,0.95,1.0,3.0,'rect')
    s.win(((-6.8,-9.7),(-6.8,7.4)),0.75,0.95,1.0,3.0,'rect')
    s.win(((-6.8,7.4),(5.9,7.4)),0.5,0.9,3.9,5.9,'rect')
    s.win(((-6.8,-9.7),(5.9,-9.7)),0.5,0.9,1.0,3.0,'rect')
    s.win(((11.6,-1.7),(11.6,4.5)),0.5,0.95,1.0,2.7,'rect')
    # Stage 3: materials / documented features / refinement
    s.box(5.9,8.3,-4.5,4.5,3.25,3.42,mat='roof')  # one-story shed porch over three bays (east front)
    [s.column(8.0,v,0,3.25,0.09) for v in (-4.2,-1.4,1.4,4.2)]
    s.rail(((8.05,-4.4),(8.05,4.4)),0.55,1.25,n=11)
    s.chimney(0,7.8,5.5,9.5,1.0,mat='accent'); s.chimney(0,-10.1,5.5,9.5,1.1,mat='accent')  # exterior end chimneys, south double-shoulder
    s.band(-6.8,5.9,-9.7,7.4,6.05,6.3,mat='trim',off=0.05)  # molded box cornice
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Heights from documented stories + footprint/Overture height where present; inference flagged in README.",photo_credit="No NPS photo viewed (not digitized); see README evidence")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
