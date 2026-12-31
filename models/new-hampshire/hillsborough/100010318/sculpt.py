#!/usr/bin/env python3
"""Mont Vernon Town Hall (100010318), 1 South Main Street, Mont Vernon.
Evidence: Not digitized at NPS (placeholder PNG). NH DHR release: 1781-82 meetinghouse moved 1837, Greek Revival broad gable front closed pediment, bell tower, simple surrounds; two-stage tower square base with 1915 clock, octagonal belfry, dome copper roof, weathervane; central entrance 1897, double doors with 1781/Town Hall lettering (not modelled). Mapillary pano (Lanka6359, CC BY-SA) viewed: white 2-story side elevation, small belfry.
MATCH: confident point-in-footprint: score115 dist0 area269.2 (22x12.6m), next 30m/761m2 rejected as neighbour. Overture 2026-12-16.0. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 15deg from east. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="100010318"; NAME='Mont Vernon Town Hall'; GERS="1086c914-fee6-4cbb-96b2-0a395770b843"
ANG=15; EAVE=7.0; TOTAL=15.2
WALL=[0.94, 0.93, 0.89, 1]; ROOF=[0.3, 0.3, 0.32, 1]; ACCENT=[0.35, 0.5, 0.45, 1]; TEXTURE="clapboard"
ANCHOR=(-71.67396339999999, 42.8928766)
FOOTPRINTS=[{'gersId': '1086c914-fee6-4cbb-96b2-0a395770b843', 'version': 2, 'outline': [[-71.6738543, 42.892957], [-71.6741133, 42.8929048], [-71.6740725, 42.8927962], [-71.6738135, 42.8928484], [-71.6738543, 42.892957]]}]
UVPTS=[(10.89, 6.28), (-11.0, 6.18), (-10.89, -6.28), (11.0, -6.18)]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000003731c96d20eb51c0fddd3b6a4c7245401d531cac24eb51c0803859b44a72454082a8fb0024eb51c01d7f5825477245409c86a8c21feb51c099243bdb487245403731c96d20eb51c0fddd3b6a4c724540",-71.67396339999999,42.8928766)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)

    s.walls(-11,11,-6.3,6.3,0,7); s.roof_gable(-11,11,-6.3,6.3,7,10.6,axis='u',over=0.4)
    s.walls(7.8,11,-2.1,2.1,7,12); s.cyl(9.4,0,1.7,12,13.8,seg=8); s.cone(9.4,0,1.95,13.8,15.2,mat='accent',seg=8)


    for seg in [((-11,6.3),(11,6.3)),((11,-6.3),(-11,-6.3))]:
        for t in (0.14,0.32,0.5,0.68,0.86): s.win(seg,t,1.05,3.9,6.3); s.win(seg,t,1.05,1.1,3.3)
    s.win(((11,6.3),(11,-6.3)),0.5,1.9,0.4,3.1,'door')
    s.win(((11,6.3),(11,-6.3)),0.18,1.05,1.1,3.3); s.win(((11,6.3),(11,-6.3)),0.82,1.05,1.1,3.3)
    s.win(((11,6.3),(11,-6.3)),0.5,1.6,7.6,9.2,'disc')
    for seg in [((7.8,2.1),(11,2.1)),((11,-2.1),(7.8,-2.1)),((11,2.1),(11,-2.1))]:
        s.win(seg,0.5,1.2,9.6,11.4,'arch')
    for t in (0.3,0.7): s.win(((-11,-6.3),(-11,6.3)),t,1.05,1.4,3.6)


    s.band(-11,11,-6.3,6.3,6.6,7.0,mat='trim',off=0.1); s.band(-11,11,-6.3,6.3,0,0.7,mat='accent',off=0.07)
    s.box(11,12.1,-2.2,2.2,3.3,3.6,mat='trim')
    s.column(11.9,-1.9,0.4,3.3,0.13); s.column(11.9,1.9,0.4,3.3,0.13)
    s.steps(((11,6.3),(11,-6.3)),0.5,w=3.2,top=0.4,n=3); s.column(9.4,0,15.2,16.0,0.05,mat='accent')

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.0m/total 15.2m from nomination form/story count + photo proportion; no Overture height used.",photo_credit="NRHP nomination / NH DHR / Mapillary CC BY-SA where noted in README")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
