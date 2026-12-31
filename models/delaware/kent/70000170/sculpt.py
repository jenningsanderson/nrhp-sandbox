#!/usr/bin/env python3
"""Aspendale (1 mi. W of Kenton on DE 300, Kenton). Evidence: NPS Text Sec.7 + Photos viewed in cache-K1. Two-story brick house, gable roof, twin end chimneys coupled by curtain walls; Flemish-bond N/S facades identical, stuccoed ends, beltcourse at second floor, modillioned cornice; main 36x32 ft, 1.5-story frame wing 20x17 ft on axis at west end; paneled 1st-floor / louvered 2nd-floor shutters, center doors with transoms, short wooden steps (Text Sec.7). Photo p.1 south front: dark frame wing left with tall thin chimney, brick main right. MATCH: Top candidate chosen: exact name 'Aspendale', polygon-overlap 1.00, score 55, dist 148.2m (NRHP point is parcel-scale, footprint named). Footprint u-8.3..10.0/v-6.2..4.8 reads wing-west + main-east, south faces flush as photo. Frame u at 11 deg from east; anchor=footprint ring vertex-mean, never NRHP point. Bespoke, no generator."""
import math, sys
from pathlib import Path
REF="70000170"; NAME="Aspendale"; GERS="da6d15dc-c8cf-4b11-be74-85c369c9765f"
ANG=11; EAVE=6.3; TOTAL=10.2
WALL=[0.52, 0.3, 0.24, 1]; ROOF=[0.28, 0.26, 0.25, 1]; ACCENT=[0.2, 0.17, 0.14, 1]; TEXTURE="brick"
ANCHOR=(-75.6868154, 39.22093636666667)
FOOTPRINTS=[
 {'gersId': 'da6d15dc-c8cf-4b11-be74-85c369c9765f', 'version': 1, 'outline': [[-75.6866881, 39.2208986], [-75.6867122, 39.2209962], [-75.6868452, 39.2209764], [-75.6868375, 39.2209452], [-75.6869129, 39.2209341], [-75.6868965, 39.2208677], [-75.6866881, 39.2208986]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000070000005a03a5b2f2eb52c0b85dc367469c4340e930ba17f3eb52c028c57d9a499c434088da9145f5eb52c00a9865f4489c4340a60a4625f5eb52c0a61aacee479c4340d52c8661f6eb52c01d098f91479c434029cfbc1cf6eb52c0121f8e64459c43405a03a5b2f2eb52c0b85dc367469c4340",-75.6868154,39.22093636666667)
T,_th=uv_transform(ANG)
def massing(s):
    s.walls(-1.7,10,-6.2,4.8,0,6.3); s.roof_gable(-1.7,10,-6.2,4.8,6.3,9.2,axis='u',over=0.35)
    s.walls(-8.3,-1.7,-6.1,1.4,0,3.4,mat='accent'); s.roof_gable(-8.3,-1.7,-6.1,1.4,3.4,5.6,axis='u',over=0.3,gable='accent')
    s.box(10,10.07,-6.2,4.8,0,6.3,mat='trim'); s.box(-1.77,-1.7,-6.2,4.8,3.4,6.3,mat='trim')  # stuccoed end walls (Sec.7)
    s.walls(-8.3,-1.7,1.4,2.6,0,2.3,mat='accent'); s.roof_shed_v(-8.3,-1.7,1.4,2.6,2.95,2.3,over=0.15)  # north wing lean-to, north photo
def openings(s):
    for v in (-6.2,4.8):
        seg=((-1.7,v),(10,v))
        for t in (0.167,0.833): s.win(seg,t,0.95,1.0,2.7); s.win(seg,t,0.95,3.9,5.6)
        s.win(seg,0.5,0.95,3.9,5.6); s.win(seg,0.5,1.15,0.25,2.75,'door')
    seg=((-8.3,-6.1),(-1.7,-6.1)); s.win(seg,0.3,0.9,1.0,2.4); s.win(seg,0.72,1.0,0.2,2.5,'door')
    s.win(((-8.3,1.4),(-8.3,-6.1)),0.5,0.8,1.1,2.4)
    s.win(((-8.3,2.6),(-1.7,2.6)),0.35,0.95,0.15,2.15,'door'); s.win(((-8.3,2.6),(-1.7,2.6)),0.78,0.85,0.95,2.0)  # lean-to lattice door + window, north photo
    for u in (-1.7,10): s.win(((u,4.8),(u,-6.2)),0.5,0.7,6.6,7.7)
def refine(s):
    s.band(-1.7,10,-6.2,4.8,3.35,3.6,off=0.09); s.band(-1.7,10,-6.2,4.8,5.95,6.3,off=0.12); s.band(-1.7,10,-6.2,4.8,0.45,0.7,off=0.08)
    for u in (-1.35,9.65):
        for v in (-2.7,1.3): s.chimney(u,v,5.5,10.2,w=0.85)
        s.box(u-0.3,u+0.3,-2.7,1.3,8.2,9.3,mat='wall')  # curtain wall coupling twin chimneys
    s.chimney(-7.9,-2.3,3.0,7.2,w=0.4)  # tall thin wing stack, photos
    for v,sgn in ((-6.2,-1),(4.8,1)):
        for u in (0.25,8.05):  # paneled 1st-floor shutters at the 3-bay window centres
            for du in (-0.75,0.75): s.box(u+du-0.22,u+du+0.22,v+sgn*0.02,v+sgn*0.14,1.0,2.7,mat='trim')
        for u in (0.25,4.15,8.05):  # louvered 2nd-floor shutters, dark in photos
            for du in (-0.75,0.75): s.box(u+du-0.22,u+du+0.22,v+sgn*0.02,v+sgn*0.14,3.9,5.6,mat='accent')
    s.steps(((-1.7,-6.2),(10,-6.2)),0.5,w=1.8,top=0.35,n=2); s.steps(((-1.7,4.8),(10,4.8)),0.5,w=1.8,top=0.35,n=2)
def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.3/ridge 9.2m main (2 stories, photo proportions), wing eave 3.4/ridge 5.6, chimney tops 10.2.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
