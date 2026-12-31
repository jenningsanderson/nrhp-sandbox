#!/usr/bin/env python3
"""Koon House #1 (99001249), Jct. of AR 167 and Cty Rd. 523, Sheridan, Grant County, Arkansas.
Evidence: NPS nomination Text PDF Section 7 read + exterior photo(s) viewed in Text PDF
(Photos PDF is a 1924-byte placeholder, not digitized separately). Koon House #1: single-story gable-roof vertical-log residence, irregular plan, small gabled porch projecting from eastern/front elevation, non-historic carport and storage shed added to southern elevation, no extant chimneys, cast concrete piers, asphalt shingle roof, pair of large one-over-one windows in recessed porch back wall and pair in projecting wall, single-leaf doors in porch north wall and eastern wall of larger rear gabled section, northern elevation two pairs of large one-over-one windows plus smaller pair toward rear. Photo viewed from east (Text PDF p.11): flat carport/storage block south, gable house behind, porch columns.
MATCH: score 39.0 (>=34), dist 1.0m, area 182.0m2, margin 39.0; oversize vs log house alone because footprint includes southern carport/storage addition documented in nomination/photo - complex flag, house modelled as main mass. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0.0deg from east, v north-ish; explicit hand dimensions, no generator."""
import math, sys
from pathlib import Path
REF="99001249"; NAME="Koon House #1"; GERS="f49f1fb4-4add-471e-81e8-906b82219cf9"
ANG=0.0; EAVE=2.9; TOTAL=4.6
WALL=[0.62, 0.52, 0.4, 1]; ROOF=[0.3, 0.28, 0.27, 1]; ACCENT=[0.55, 0.53, 0.5, 1]; TEXTURE="vertical log"
ANCHOR=(-92.39951887,34.27463762)
FOOTPRINTS=[{'gersId': 'f49f1fb4-4add-471e-81e8-906b82219cf9', 'version': 4, 'outline': [[-92.399486, 34.274581], [-92.399488, 34.274629], [-92.399418, 34.274631], [-92.399422, 34.274714], [-92.399573, 34.274709], [-92.39957, 34.27463], [-92.399598, 34.274629], [-92.399596, 34.274578], [-92.399486, 34.274581]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000090000006e4dba2d911957c02e8d5f78252341403fc91d36911957c03fc4060b27234140c2db8310901957c0e0bbcd1b2723414063d34a21901957c06ee00ed42923414056d7a19a921957c05c751daa292341409d9d0c8e921957c010406a132723414002637d03931957c03fc4060b2723414032e719fb921957c0bd19355f252341406e4dba2d911957c02e8d5f7825234140",-92.39951887,34.27463762)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: massing - main gable house (north/east) + southern flat carport/storage block in footprint
    s.walls(-7.3,9.3,-1.0,8.4,0,EAVE); s.walls(-7.1,2.8,-6.6,-1.0,0,2.55)
    s.roof_gable(-7.3,9.3,-1.0,8.4,EAVE,TOTAL,axis='u',over=0.4)
    s.roof_gable(2.8,9.3,-1.0,8.4,EAVE,4.4,axis='v',over=0.3)
    s.box(-7.3,3.0,-6.85,-0.85,2.55,2.78,mat='roof')
    s.band(-7.3,9.3,-6.6,8.4,0,0.45,mat='accent',off=0.03)
    # Stage 2: openings - east front pairs/doors, north window pairs, rear window/door
    E=((9.3,-1.0),(9.3,8.4)); N=((-7.3,8.4),(9.3,8.4)); W=((-7.3,8.4),(-7.3,-6.6)); S=((2.8,-6.6),(-7.1,-6.6))
    s.win(E,0.38,1.7,0.95,2.55); s.win(E,0.72,1.0,0.3,2.45,'door')
    for t in (0.22,0.45,0.68,0.88): s.win(N,t,1.25,0.95,2.55)
    s.win(W,0.35,1.05,0.95,2.5); s.win(W,0.62,1.0,0.3,2.45,'door')
    s.win(S,0.5,1.1,0.95,2.3)
    # Stage 3: east gabled porch + columns, carport columns (no chimney - none extant)
    s.roof_gable(7.2,10.2,1.2,5.2,2.95,4.1,axis='u',over=0.3)
    for v in (1.55,4.85): s.column(9.9,v,0.3,2.95,0.11)
    s.box(7.2,10.2,1.2,5.2,0,0.3,mat='trim')
    for u in (-6.7,-3.5,-0.3,2.5): s.column(u,-6.45,0,2.55,0.1)
    s.steps(E,0.72,w=1.5,top=0.3,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 2.9m/total 4.6m from nomination form/photo proportion.",photo_credit="NRHP nomination Text PDF photos")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
