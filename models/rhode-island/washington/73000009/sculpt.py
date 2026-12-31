#!/usr/bin/env python3
"""Old Narragansett Church (73000009), North Kingstown, Washington County, RI.
Evidence: 1707, moved 1800 to Wickford; simple well-proportioned 2.5-storey timber-framed clapboard structure, gable roof, rectangular meeting-house plan, pulpit on long north wall opposite entrance.
Evidence: South front: two windows either side of central doorway, four second-storey windows just below roofline evenly spaced (photo p.1 shows five upper sash); north similar; each end two windows per storey with small circular window centred under roof peak.
Match: Reassigned to named 417a0296 'Old Narragansett Episcopal Church' score 20.5 dist 55.8m area 130.1m2 (13.8x11.3m, church-scale) by name/size convergence; rejected nearest 911d3882 (27.2, 12.8m, 13.7m2 shed-scale) and 97d845fd (12.6m2) as outbuildings, and e15e7e7e unnamed neighbour. NRHP point is lane/burying-ground scale, not footprint centre; identity flagged reassigned.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 5 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement (candidate)."""
import sys
from pathlib import Path
REF="73000009"; NAME="Old Narragansett Church"; GERS="417a0296-f0b2-4b2f-a63f-6411d622c9b6"
ANG=5; EAVE=6.2; TOTAL=9.0
WALL=[0.94, 0.92, 0.86]; ROOF=[0.3, 0.27, 0.24]; ACCENT=[0.2, 0.22, 0.26]; TEXTURE="clapboard"
ANCHOR=(-71.44946026, 41.57313474)
FOOTPRINTS=[
 {'gersId': '417a0296-f0b2-4b2f-a63f-6411d622c9b6', 'version': 3, 'outline': [[-71.4493731, 41.5731867], [-71.4495276, 41.5731762], [-71.4495222, 41.5731313], [-71.4495165, 41.5730845], [-71.4493619, 41.573095], [-71.4493731, 41.5731867]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000006000000f00c6487c2dc51c04780892e5ec944408f29690fc5dc51c03bec74d65dc94440ddf4c2f8c4dc51c030e8ce5d5cc94440cba0dae0c4dc51c019ac38d55ac9444061246a58c2dc51c025404d2d5bc94440f00c6487c2dc51c04780892e5ec94440",-71.44946026,41.57313474)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # stage-1 massing
    s.walls(-5.0,7.6,-5.0,5.0,0,6.2); s.roof_gable(-5.0,7.6,-5.0,5.0,6.2,9.0,axis="u")
    # stage-2 identity/openings
    s.win(((-5.0,-5.0),(7.6,-5.0)),0.5,1.7,0.15,3.1,"door")
    for t in (0.14,0.32,0.68,0.86): s.win(((-5.0,-5.0),(7.6,-5.0)),t,1.15,1.5,4.3,"arch")
    for t in (0.14,0.32,0.5,0.68,0.86): s.win(((-5.0,-5.0),(7.6,-5.0)),t,1.05,4.55,5.95)
    for t in (0.14,0.32,0.68,0.86):
        s.win(((-5.0,5.0),(7.6,5.0)),t,1.15,1.5,4.3,"arch"); s.win(((-5.0,5.0),(7.6,5.0)),t,1.05,4.55,5.95)
    for seg in [((-5.0,-5.0),(-5.0,5.0)),((7.6,-5.0),(7.6,5.0))]:
        for t in (0.3,0.7):
            s.win(seg,t,1.05,1.5,3.9); s.win(seg,t,1.05,4.55,5.95)
        s.win(seg,0.5,0.85,6.9,7.75,"disc")
    # stage-3 materials/refinement
    s.band(-5.0,7.6,-5.0,5.0,5.95,6.25,mat="trim",off=0.10); s.band(-5.0,7.6,-5.0,5.0,0,0.35,mat="accent",off=0.07)
    for u in (0.15,2.45): s.box(u-0.16,u+0.16,-5.28,-5.02,0.1,3.5,mat="trim")
    s.box(-0.15,2.75,-5.32,-5.0,3.5,3.78,mat="trim"); s.box(0.35,2.25,-5.30,-5.02,3.78,4.25,mat="trim")
    s.steps(((-5.0,-5.0),(7.6,-5.0)),0.5,w=2.4,top=0.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.2m/ridge 9.0m from 2.5 storeys and south photo; Overture height 6.24m corroborates eave.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
