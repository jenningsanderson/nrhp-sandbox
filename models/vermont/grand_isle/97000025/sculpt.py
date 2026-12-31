#!/usr/bin/env python3
"""South Stone School House (97000025), Isle LaMotte, Grand Isle County, VT.
Evidence: c.1842 one-room solid-masonry schoolhouse, 1.5-story vernacular, rectangular 2x2-bay eaves-front plan, 4-in-12 asphalt gable roof on wood trusses, shallow wood box cornice, no returns.
Evidence: Random-range ashlar quarry-faced stone walls with galleting, larger alternating corner stones, irregular stone lintels, no exterior window casings.
Evidence: Two 6/6 double-hung wood sash evenly spaced on each of north, west and south facades with peaked lintels.
Evidence: Windowless east facade with large 1925 stone chimney built onto its centre; only entry at north end of east facade, solid stone threshold/jambs/lintel, vertical-plank door, box light above.
Evidence: Photos: austere stone box, tall exterior chimney dominating east gable, plain sash, no porch (removed pre-1940).
Match: Chosen 0644bcb4 score62.8 name-sim 1.00 'South Stone School House', 2.2m, 81.5m2. Rejected b6fc249c 'Dube Blacksmith Shop' (22.2m, moved to site 1962, non-contributing) and cabin candidate.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 71 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement (candidate)."""
import sys
from pathlib import Path
REF="97000025"; NAME="South Stone School House"; GERS="0644bcb4-7374-4b38-981f-4b464affbd85"
ANG=71; EAVE=3.6; TOTAL=5.9
WALL=[0.55, 0.52, 0.46]; ROOF=[0.34, 0.32, 0.3]; ACCENT=[0.2, 0.24, 0.28]; TEXTURE="stone"
ANCHOR=(-73.343849575, 44.851884975)
FOOTPRINTS=[
 {'gersId': '0644bcb4-7374-4b38-981f-4b464affbd85', 'version': 1, 'outline': [[-73.3437798, 44.8519141], [-73.3438884, 44.8519353], [-73.3439193, 44.8518559], [-73.3438108, 44.8518346], [-73.3437798, 44.8519141]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000a081fd7c005652c02a406f850b6d464052de7d44025652c06be745370c6d4640a57d18c6025652c0cbb3379d096d4640be8003ff005652c0f54c8aea086d4640a081fd7c005652c02a406f850b6d4640",-73.343849575,44.851884975)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # stage-1 massing
    s.walls(-4.85,4.85,-4.2,4.2,0,3.6); s.roof_gable(-4.85,4.85,-4.2,4.2,3.6,5.9,axis="u")
    s.box(4.55,5.65,-0.85,0.85,0,6.6,mat="wall"); s.box(4.45,5.75,-0.95,0.95,6.6,7.0,mat="trim")
    # stage-2 identity/openings
    for v in (-4.2,4.2):
        seg=((-4.85,v),(4.85,v))
        for u in (-2.4,2.4): s.win(seg,(u+4.85)/9.7,1.0,1.15,2.95)
    seg=((-4.85,-4.2),(-4.85,4.2))
    for v in (-2.0,2.0): s.win(seg,(v+4.2)/8.4,1.0,1.15,2.95)
    s.win(((4.85,-4.2),(4.85,4.2)),0.78,1.15,0.1,2.5,"door")
    # stage-3 materials/refinement
    s.band(-4.85,4.85,-4.2,4.2,3.3,3.6,mat="trim",off=0.08)
    s.band(-4.85,4.85,-4.2,4.2,0,0.45,mat="accent",off=0.05)
    s.steps(((4.85,-4.2),(4.85,4.2)),0.78,w=1.7,top=0.3,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 3.6m/ridge 5.9m (1.5-story, 4-in-12 roof, photos); stone chimney to 7.0m. Overture height 5.9m equals ridge.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
