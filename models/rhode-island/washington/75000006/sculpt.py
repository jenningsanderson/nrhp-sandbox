#!/usr/bin/env python3
"""Douglas, George, House (75000006), North Kingstown, Washington County, RI.
Evidence: 1738 compact timber-framed clapboarded (later shingled over) 2.5-storey gable-roofed house, end chimney, mortared fieldstone foundation, three bays wide and deep, nearly square plan; massive fieldstone north-end chimney with exterior beehive oven protruding at first floor, stepped/sloped topping, dated stone 1738.
Evidence: Pilastered pedimented doorway at northern end of west elevation, plain corner/fascia boards, protruded six-over-nine windows with flat enframements; rear/south-east one-storey ells and later woodshed/garage extensions. Photos p.1 (general, dark shingled gable front, low east ell) and p.3 (stone chimney/oven detail) viewed.
Match: Chosen 43c33bda score 37.8 (>=34) dist 2.2m area 116.7m2; rejected cbc8bd25 (17.1, 22.9m, 51.7m2) as neighbour/outbuilding. Footprint includes rear ells, modelled subordinate.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 0 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement (candidate)."""
import sys
from pathlib import Path
REF="75000006"; NAME="Douglas, George, House"; GERS="43c33bda-e09f-4f3d-beb5-e2b302c916d4"
ANG=0; EAVE=6.0; TOTAL=9.2
WALL=[0.45, 0.4, 0.34]; ROOF=[0.3, 0.28, 0.25]; ACCENT=[0.52, 0.48, 0.42]; TEXTURE="shingle"
ANCHOR=(-71.46232487, 41.52173118)
FOOTPRINTS=[
 {'gersId': '43c33bda-e09f-4f3d-beb5-e2b302c916d4', 'version': 1, 'outline': [[-71.4624415, 41.5217208], [-71.4624065, 41.5216629], [-71.4623233, 41.521691], [-71.4623105, 41.5216697], [-71.4622779, 41.5216808], [-71.4622979, 41.5217138], [-71.4622244, 41.5217387], [-71.4622472, 41.5217766], [-71.4622594, 41.5217725], [-71.4622623, 41.5217774], [-71.4623145, 41.5217598], [-71.4623115, 41.5217549], [-71.4623507, 41.5217416], [-71.4623616, 41.5217597], [-71.4624073, 41.5217443], [-71.4624014, 41.5217344], [-71.4624415, 41.5217208]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000110000000bb43ba498dd51c04cd246bfc7c244404dbd6e1198dd51c0ad8493d9c5c24440716b77b496dd51c00bcf4bc5c6c244403c86c77e96dd51c035689e12c6c24440788a0bf695dd51c0be79bb6fc6c244409b60ee4996dd51c09a6f8e84c7c24440725aa61595dd51c05ec76e55c8c24440b9aa477595dd51c0b7685c93c9c24440305173a895dd51c0e0b9f770c9c244401f2b9db495dd51c05d65129ac9c24440dd7d8e8f96dd51c00aaf6e06c9c244402444f98296dd51c08d0354ddc8c2444018f2632797dd51c03a7bc26dc8c2444047bb1b5597dd51c075ef9705c9c24440a0bbc91498dd51c0edaf6884c8c24440faa70afc97dd51c05e995c31c8c244400bb43ba498dd51c04cd246bfc7c24440",-71.46232487,41.52173118)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # stage-1 massing
    s.walls(-9.0,-0.5,-5.0,5.0,0,6.0); s.roof_gable(-9.0,-0.5,-5.0,5.0,6.0,8.8,axis="v")
    s.box(-6.4,-3.6,4.6,6.1,0,9.2,mat="accent"); s.box(-5.9,-4.1,5.9,6.7,0.4,2.2,mat="accent")
    s.walls(-0.5,7.8,-4.0,1.8,0,3.2); s.roof_gable(-0.5,7.8,-4.0,1.8,3.2,5.0,axis="u")
    s.chimney(2.5,-1.0,3.6,5.8,w=0.8,mat="accent")
    # stage-2 identity/openings
    s.win(((-9.0,-5.0),(-9.0,5.0)),0.82,1.05,0.15,2.75,"door")
    for t in (0.22,0.5):
        s.win(((-9.0,-5.0),(-9.0,5.0)),t,0.9,1.2,3.2); s.win(((-9.0,-5.0),(-9.0,5.0)),t,0.9,3.9,5.7)
    s.win(((-9.0,-5.0),(-9.0,5.0)),0.82,0.75,4.1,5.6)
    for t in (0.2,0.5,0.8):
        s.win(((-9.0,-5.0),(-0.5,-5.0)),t,0.9,1.2,3.2); s.win(((-9.0,-5.0),(-0.5,-5.0)),t,0.9,3.9,5.7)
    s.win(((-9.0,-5.0),(-0.5,-5.0)),0.5,0.8,6.6,7.7)
    for t in (0.3,0.7): s.win(((-0.5,5.0),(-0.5,-5.0)),t,0.9,1.2,3.2)
    for t in (0.25,0.55,0.85): s.win(((-0.5,-4.0),(7.8,-4.0)),t,0.95,1.0,2.7)
    s.win(((7.8,-4.0),(7.8,1.8)),0.5,0.95,1.0,2.7)
    # stage-3 materials/refinement
    s.band(-9.0,-0.5,-5.0,5.0,0,0.5,mat="accent",off=0.08); s.band(-9.0,-0.5,-5.0,5.0,5.75,6.02,mat="trim",off=0.07)
    for v in (3.35,4.95): s.box(-9.25,-9.02,v-0.14,v+0.14,0.1,3.1,mat="trim")
    s.box(-9.3,-9.0,3.2,5.1,3.1,3.38,mat="trim"); s.box(-6.65,-3.35,4.45,6.25,8.95,9.22,mat="trim")
    s.cone(-5.0,6.3,0.85,2.0,2.75,mat="accent",seg=10)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Main eave 6.0m/ridge 8.8m, chimney 9.2m from 2.5 storeys and photo; no Overture height.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
