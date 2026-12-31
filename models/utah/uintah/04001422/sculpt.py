#!/usr/bin/env python3
"""Martin, Manfred and Ethel, House (163 N. Vernal Ave., Vernal).
Evidence: Martin House (1912): one-and-a-half-story brick first floor / wood-shingle upper crosswing Shingle-style house on sandstone foundation; broad front (east) gable, side gables north and south with three-sided bays (north one-story, south two-story), single-story gabled rear wing (doctor office), full-width front porch under front gable on square supports over low brick plinths, round oculus windows with triangular tabs in gable ends, cornice returns, stringcourse between brick and shingle.
MATCH: Nearest footprint 7.0 m but 391 m2 / 27.5x27.3 m, oversize/merged trace for the house; model rooted in its eastern portion at documented house scale, identity held. 7-Eleven candidate south and 199 m2 house north rejected as neighbours.
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean,
never the NRHP point. No procedural generator; explicit dimensions
from evidence above. Unseen elevations follow documented bay rhythm;
gaps/inference labelled in Evidence.
Stage 5 fix round (judge HELD): see README stage-5 note."""
import math, sys
from pathlib import Path
REF="04001422"; NAME='Martin, Manfred and Ethel, House'; GERS="88c5d696-2c2f-4551-9938-ef71685e8781"
ANG=0; EAVE=5.4; TOTAL=8.8
WALL=[0.52, 0.3, 0.22, 1]; ROOF=[0.25, 0.2, 0.16, 1]; ACCENT=[0.8, 0.72, 0.6, 1]; TEXTURE="brick"
ANCHOR=(-109.5290772, 40.457741516666665)
FOOTPRINTS=[
 {'gersId': '88c5d696-2c2f-4551-9938-ef71685e8781', 'version': 5, 'outline': [[-109.5288942, 40.4577722], [-109.5288952, 40.4578502], [-109.5292192, 40.4578482], [-109.5292172, 40.4576032], [-109.5291182, 40.4576042], [-109.5291192, 40.4577711], [-109.5288942, 40.4577722]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000d2020f67d9615bc04d028a47983a4440bac0406bd9615bc0c9bbd9d59a3a4440941a35bade615bc028c412c59a3a4440c49ed1b1de615bc0c145ddbd923a4440fa2d9512dd615bc091c140c6923a4440e2ebc616dd615bc0e8c64f3e983a4440d2020f67d9615bc04d028a47983a4440",-109.5290772,40.457741516666665)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)
    s.box(-3.25,13.95,-7.25,7.25,0,0.6,mat='trim'); s.box(-8.7,-3.0,-3.7,3.7,0,0.6,mat='trim')  # sandstone foundation under house+office wing only
    s.walls(-3.0,11.0,-7.0,7.0,0.6,3.3)  # brick first floor
    s.walls(-3.0,11.0,-7.0,7.0,3.3,5.4,mat='roof')  # dark wood-shingle upper, distinct from brick first floor
    s.roof_gable(-3.0,11.0,-7.0,7.0,5.4,8.8,axis='u',over=0.5)  # broad front gable, ridge E-W
    s.walls(1.0,7.0,7.0,9.2,0.6,3.3); s.roof_gable(1.0,7.0,4.0,9.2,5.0,7.4,axis='v',over=0.4)  # north cross gable+bay
    s.walls(1.0,7.0,-9.2,-7.0,0.6,5.0); s.roof_gable(1.0,7.0,-9.2,-4.0,5.0,7.4,axis='v',over=0.4)  # south two-story bay
    s.walls(-8.5,-3.0,-3.5,3.5,0.6,3.2); s.roof_gable(-8.5,-3.0,-3.5,3.5,3.2,5.2,axis='u',over=0.4)  # rear office wing
    s.roof_shed_u(11.0,13.8,-7.0,7.0,4.6,3.6,over=0.3)  # porch roof under front gable
    for v in (-6.6,-3.3,0,3.3,6.6): s.box(13.2,13.7,v-0.25,v+0.25,1.1,3.6,mat='trim'); s.box(13.0,13.9,v-0.48,v+0.48,0.6,1.15,mat='wall')  # square supports on brick plinths
    W((11.0,-7.0),(11.0,7.0),[0.3,0.7],1.2,1.0,2.9); W((11.0,-7.0),(11.0,7.0),[0.42,0.58],1.0,3.9,5.2)
    W((11.0,-7.0),(11.0,7.0),[0.5],1.2,0.6,2.9,'door')
    W((-3.0,7.0),(11.0,7.0),[0.2,0.5,0.8],1.0,1.0,2.9); W((-3.0,-7.0),(11.0,-7.0),[0.2,0.5,0.8],1.0,1.0,2.9)
    W((1.0,9.2),(7.0,9.2),[0.5],1.4,1.0,2.9); W((1.0,-9.2),(7.0,-9.2),[0.5],1.4,1.0,2.9); W((1.0,-9.2),(7.0,-9.2),[0.5],1.2,3.6,4.9)
    s.band(-3.0,11.0,-7.0,7.0,3.15,3.45,mat='trim',off=0.09)  # stringcourse brick/shingle
    s.win(((11.0,-7.0),(11.0,7.0)),0.5,0.8,6.9,7.7,'disc'); s.win(((1.0,9.2),(7.0,9.2)),0.5,0.7,5.9,6.6,'disc'); s.win(((1.0,-9.2),(7.0,-9.2)),0.5,0.7,5.9,6.6,'disc')  # oculus windows
    s.chimney(2.0,0,7.6,9.2,0.8,mat='wall')
    s.steps(((13.8,-7.0),(13.8,7.0)),0.5,w=2.0,top=0.6,n=3)
    s.prism([(1.6,7.0),(6.4,7.0),(5.5,9.35),(2.5,9.35)],0.6,3.3,mat='wall',cap='roof')  # north three-sided bay, one story
    s.prism([(1.6,-7.0),(6.4,-7.0),(5.5,-9.35),(2.5,-9.35)],0.6,3.3,mat='wall'); s.prism([(1.6,-7.0),(6.4,-7.0),(5.5,-9.35),(2.5,-9.35)],3.3,5.1,mat='roof',cap='roof')  # south three-sided bay, two stories
    for du,dv in ((0,0.62),(0,-0.62)): s.box(10.88,11.14,-0.16+dv,0.16+dv,7.3+du,7.62+du,mat='trim')  # oculus triangular tabs, east gable
    s.band(-3.0,11.0,-7.0,7.0,5.12,5.42,mat='trim',off=0.1)  # cornice returns/eave trim
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 5.4/ridge 8.8 m from steep 1.5-story photo proportion; Overture 4.1 m ML rejected.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
