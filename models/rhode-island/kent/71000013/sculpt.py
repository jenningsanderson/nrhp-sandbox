#!/usr/bin/env python3
"""John Waterman Arnold House (71000013), Warwick, Kent County, RI.
Evidence: Pre-1800 2.5-storey four-bay (photo shows five upper openings) gable-roof clapboard farmhouse, stone foundation, facing south, five-room plan, large central brick chimney (Section 7).
Evidence: Two-storey 19th-century ell to rear; six-light sash, wide flat Greek Revival entrance, six-panel door with sidelights. Photo: white clapboard, central chimney, rear ell with own chimney, gable end two bays + attic window.
Match: Chosen a5778014 score 37.5 dist 2.5m area 93.2m2 (10.4x9.3m, depth fits main+rear ell merged), margin 2.7 over adjacent similar house 27e8edb3 west (73.5m2, 7.5m deep, too shallow for main+ell) - flagged provisional identity. Rejected bbb03b14/c7680b59 as neighbours.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 0 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement (candidate)."""
import sys
from pathlib import Path
REF="71000013"; NAME="John Waterman Arnold House"; GERS="a5778014-1e04-48ac-b2e4-4cda77d58e9f"
ANG=0; EAVE=6.0; TOTAL=9.0
WALL=[0.93, 0.91, 0.86]; ROOF=[0.36, 0.34, 0.32]; ACCENT=[0.42, 0.3, 0.24]; TEXTURE="clapboard"
ANCHOR=(-71.39828225, 41.755137575)
FOOTPRINTS=[
 {'gersId': 'a5778014-1e04-48ac-b2e4-4cda77d58e9f', 'version': 2, 'outline': [[-71.3982196, 41.7551783], [-71.3983432, 41.7551797], [-71.3983449, 41.7550968], [-71.3982213, 41.7550955], [-71.3982196, 41.7551783]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000014a80f6e7cd951c00e93baaea9e0444060257a747ed951c0320d79baa9e04440d1819b7b7ed951c039a80e03a7e04440850431757cd951c0abed26f8a6e0444014a80f6e7cd951c00e93baaea9e04440",-71.39828225,41.755137575)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # stage-1 massing (u east, south front v=-4.6, rear ell north-east)
    s.walls(-5.15,5.15,-4.6,1.8,0,6.0); s.roof_gable(-5.15,5.15,-4.6,1.8,6.0,9.0,axis="u")
    s.walls(-1.5,5.15,1.8,4.6,0,5.4); s.roof_gable(-1.5,5.15,1.8,4.6,5.4,7.9,axis="u")
    # stage-2 identity/openings
    for u in (-4.0,-2.0,2.0,4.0):
        s.win(((-5.15,-4.6),(5.15,-4.6)),(u+5.15)/10.3,1.0,1.25,3.35); s.win(((-5.15,-4.6),(5.15,-4.6)),(u+5.15)/10.3,1.0,4.0,5.75)
    s.win(((-5.15,-4.6),(5.15,-4.6)),0.5,1.0,4.0,5.75)
    s.win(((-5.15,-4.6),(5.15,-4.6)),0.5,1.45,0.15,2.95,"door")
    s.box(-0.95,0.95,-4.95,-4.55,2.95,3.3,mat="trim"); s.steps(((-5.15,-4.6),(5.15,-4.6)),0.5,w=2.0,top=0.45,n=3)
    for v in (-3.0,0.2):
        s.win(((5.15,-4.6),(5.15,1.8)),(v+4.6)/6.4,0.95,1.25,3.35); s.win(((5.15,-4.6),(5.15,1.8)),(v+4.6)/6.4,0.95,4.0,5.75)
        s.win(((-5.15,-4.6),(-5.15,1.8)),(v+4.6)/6.4,0.95,1.25,3.35); s.win(((-5.15,-4.6),(-5.15,1.8)),(v+4.6)/6.4,0.95,4.0,5.75)
    s.win(((5.15,-4.6),(5.15,1.8)),0.5,0.8,6.7,8.1); s.win(((-5.15,-4.6),(-5.15,1.8)),0.5,0.8,6.7,8.1)
    for u in (0.5,3.2):
        s.win(((-1.5,4.6),(5.15,4.6)),(u+1.5)/6.65,0.9,1.2,3.2); s.win(((-1.5,4.6),(5.15,4.6)),(u+1.5)/6.65,0.9,3.8,5.2)
    s.chimney(0,-1.4,8.2,9.9,w=1.35,mat="accent"); s.chimney(3.4,3.2,7.2,8.7,w=0.85,mat="accent")
    # stage-3 materials/refinement
    s.band(-5.15,5.15,-4.6,1.8,0,0.55,mat="accent",off=0.07); s.band(-1.5,5.15,1.8,4.6,0,0.55,mat="accent",off=0.07)
    s.band(-5.15,5.15,-4.6,1.8,5.75,6.0,mat="trim",off=0.09)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.0m/ridge 9.0m from 2.5 storeys in nomination/photo; Overture ML height 4.12m rejected as under-read.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
