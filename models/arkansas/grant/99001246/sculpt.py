#!/usr/bin/env python3
"""Koon House #4 (99001246), 3004 AR 167, Sheridan, Grant County, Arkansas.
Evidence: NPS nomination Text PDF Section 7 read + exterior photo(s) viewed in Text PDF
(Photos PDF is a 1924-byte placeholder, not digitized separately). Koon House #4: single-story intersecting-gable residence of relatively small vertical logs, irregular plan, recessed porches at northwest and southeast corners, small brick chimney through ridgeline toward eastern/rear elevation, brick piers, asphalt shingle roof, western front recessed porch beneath main gable pediment, three-over-one wood windows (three large on south side-gable wall, central on south end gable, smaller one-over-one east), eastern recessed porch with single-leaf entrance. Photo viewed (Text PDF p.10): intersecting gables, vertical-log walls, recessed porch, triple window group.
MATCH: score 37.7 (>=34), dist 2.3m, area 115.5m2, margin 12.1; 13.1x8.8m rectangle fits small log house. DUPLICATE GERS flagged: same footprint is nearest for 99001247 Koon #3 (12.6m) - assigned here on distance/address sequence (3004 AR 167); #3 reported unmatched, not double-sculpted. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0.0deg from east, v north-ish; explicit hand dimensions, no generator."""
import math, sys
from pathlib import Path
REF="99001246"; NAME="Koon House #4"; GERS="d3f62522-f584-49bd-8df1-09b1ff10e672"
ANG=0.0; EAVE=2.9; TOTAL=4.6
WALL=[0.62, 0.52, 0.4, 1]; ROOF=[0.3, 0.28, 0.27, 1]; ACCENT=[0.48, 0.3, 0.24, 1]; TEXTURE="vertical log"
ANCHOR=(-92.39914600,34.26758400)
FOOTPRINTS=[{'gersId': 'd3f62522-f584-49bd-8df1-09b1ff10e672', 'version': 4, 'outline': [[-92.399217, 34.267544], [-92.399075, 34.267544], [-92.399075, 34.267624], [-92.399217, 34.267624], [-92.399217, 34.267544]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000076c075c58c1957c0da1ebde13e224140ad69de718a1957c0da1ebde13e224140ad69de718a1957c0f6cfd3804122414076c075c58c1957c0f6cfd3804122414076c075c58c1957c0da1ebde13e224140",-92.39914600,34.26758400)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: massing - main E-W gable block + intersecting south gable section
    s.walls(-6.5,6.5,-4.4,4.4,0,EAVE)
    s.roof_gable(-6.5,6.5,-4.4,4.4,EAVE,TOTAL,axis='u',over=0.4)
    s.roof_gable(-5.6,-0.4,-4.4,1.2,EAVE,4.35,axis='v',over=0.35)
    s.band(-6.5,6.5,-4.4,4.4,0,0.45,mat='accent',off=0.04)
    # Stage 2: openings - west front, south triple 3/1, east porch door
    W=((-6.5,4.4),(-6.5,-4.4)); S=((6.5,-4.4),(-6.5,-4.4)); N=((-6.5,4.4),(6.5,4.4)); E=((6.5,-4.4),(6.5,4.4))
    s.win(W,0.32,1.0,0.3,2.45,'door'); s.win(W,0.68,1.0,0.95,2.45)
    for t in (0.3,0.5,0.7): s.win(S,t,1.05,0.95,2.5)
    for t in (0.3,0.62): s.win(N,t,1.15,0.95,2.5)
    s.win(E,0.3,1.0,0.3,2.45,'door'); s.win(E,0.68,0.95,0.95,2.45)
    # Stage 3: recessed NW/SE porch columns+decks, brick chimney east ridge
    s.box(-6.5,-4.3,2.6,4.4,0,0.28,mat='trim'); s.box(4.3,6.5,-4.4,-2.6,0,0.28,mat='trim')
    for u,v in ((-6.25,4.15),(-4.55,4.15),(6.25,-4.15),(4.55,-4.15)): s.column(u,v,0.28,2.8,0.11)
    s.chimney(4.6,0,3.9,5.05,0.6,mat='accent')
    s.steps(W,0.32,w=1.5,top=0.3,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 2.9m/total 4.6m from nomination form/photo proportion.",photo_credit="NRHP nomination Text PDF photos")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
