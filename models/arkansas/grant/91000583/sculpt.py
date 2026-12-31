#!/usr/bin/env python3
"""Glaser-Kelly House (91000583), 310 N. Oak St., Sheridan, Grant County, Arkansas.
Evidence: NPS nomination Text PDF Section 7 read + exterior photo(s) viewed in Text PDF
(Photos PDF is a 1924-byte placeholder, not digitized separately). One-story Craftsman bungalow, irregular plan, main gable roof with hipped rear section, composition shingles, exposed rafters/flared eaves, cream novelty siding with maroon trim, continuous brick foundation, lone brick chimney, full-facade recessed west front porch with wooden balustrade and brick piers supporting square wooden columns, stucco half-timbered front gable with brackets, door with ten-pane transom/sidelights, paired four-over-one Craftsman windows, NE sleeping porch with casement pairs under low shed roof over fruit cellar, south carport on wooden columns/brick piers. Photos viewed in Text PDF (sleeping-porch interior; rear/side exterior p.31).
MATCH: ASSUMPTIVE identity_held: score 31.2 (<34), nearest candidate dist 8.8m (<=25m) on Oak St matching 310 N. Oak St. address, area 259.3m2, margin 18.8; irregular footprint fits main block+rear hip+sleeping porch, but no point-in/address/name convergence in candidate data. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0.0deg from east, v north-ish; explicit hand dimensions, no generator."""
import math, sys
from pathlib import Path
REF="91000583"; NAME="Glaser-Kelly House"; GERS="1113761c-f418-404f-9a3a-13d2f7d09708"
ANG=0.0; EAVE=3.4; TOTAL=5.6
WALL=[0.93, 0.89, 0.78, 1]; ROOF=[0.36, 0.32, 0.3, 1]; ACCENT=[0.45, 0.16, 0.18, 1]; TEXTURE="novelty siding"
ANCHOR=(-92.40111144,34.30981094)
FOOTPRINTS=[{'gersId': '1113761c-f418-404f-9a3a-13d2f7d09708', 'version': 4, 'outline': [[-92.4010498, 34.3098803], [-92.4012658, 34.3098836], [-92.4012684, 34.3097651], [-92.4011048, 34.3097627], [-92.4011044, 34.3097826], [-92.4010239, 34.3097814], [-92.4010232, 34.3098157], [-92.4010512, 34.3098161], [-92.4010498, 34.3098803]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000090000004fc4c7ccaa1957c05c165d28aa2741403600c056ae1957c08bc80b44aa274140c5baa761ae1957c099f8fe61a6274140319177b3ab1957c0a502dd4da62741400712cab1ab1957c057efcbf4a627414085da2560aa1957c05df4baeaa6274140fc3b365daa1957c0c8a4750aa82741406101a7d2aa1957c01ba3d00da82741404fc4c7ccaa1957c05c165d28aa274140",-92.40111144,34.30981094)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: massing - west main gable block, east hipped rear, NE sleeping porch
    s.walls(-14.4,0.6,-5.3,8.0,0,EAVE); s.walls(0.6,8.1,-3.3,0.6,0,3.1); s.walls(0.6,5.7,0.6,8.0,0,3.0)
    s.roof_gable(-14.4,0.6,-5.3,8.0,EAVE,TOTAL,axis='u',over=0.55)
    s.roof_hip(0.6,8.1,-3.3,0.6,3.1,4.7,1.8,over=0.45)
    s.roof_shed_v(0.6,5.7,0.6,8.0,3.35,2.95,over=0.35)
    s.band(-14.4,8.1,-5.3,8.0,0,0.55,mat='accent',off=0.04)
    # Stage 2: openings - west front porch wall, north/south/east rhythms
    W=((-14.4,8.0),(-14.4,-5.3)); N=((-14.4,8.0),(5.7,8.0)); S=((8.1,-3.3),(-14.4,-5.3)); E=((8.1,-3.3),(8.1,0.6))
    s.win(W,0.42,1.05,0.3,2.6,'door'); s.win(W,0.42,1.5,2.7,3.15); s.win(W,0.68,1.7,1.05,2.7); s.win(W,0.18,1.1,1.05,2.7)
    for t in (0.2,0.45,0.72,0.9): s.win(N,t,1.15,1.0,2.65)
    for t in (0.18,0.42,0.66,0.88): s.win(S,t,1.05,1.0,2.65)
    s.win(E,0.5,1.2,1.0,2.6)
    # Stage 3: porch columns/piers/balustrade, half-timber gable band, chimney, carport
    s.box(-14.55,-12.9,-5.3,8.0,0,0.3,mat='trim')
    for v in (-4.7,-1.6,1.6,4.8,7.4):
        s.column(-13.15,v,0.85,3.25,0.14,mat='accent'); s.box(-13.45,-12.85,v-0.3,v+0.3,0,0.85,mat='accent')
    s.rail(((-13.15,-5.0),(-13.15,7.7)),0.35,0.95,n=16)
    s.box(-14.5,-14.32,-3.2,5.6,3.55,4.35,mat='trim')
    s.brackets(W,3.35,n=10)
    s.chimney(-1.5,-4.2,3.6,5.9,0.75,mat='accent')
    s.box(-6.0,0.4,-7.6,-5.35,2.75,2.95,mat='roof')
    for u in (-5.6,-2.8,0.0): s.column(u,-7.35,0,2.75,0.12)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.4m/total 5.6m from nomination form/photo proportion.",photo_credit="NRHP nomination Text PDF photos")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
