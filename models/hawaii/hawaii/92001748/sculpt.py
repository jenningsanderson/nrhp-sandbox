#!/usr/bin/env python3
"""Volcano Block Building (92001748), 27-37 Waianuenue Ave, Hilo. Evidence: two-story reinforced
concrete Italian Renaissance (1914), approx 60x90 ft, three retail spaces + stair entry between
first/second retail at east side, large show windows over bulkhead with transoms between concrete
columns, pairs of tall glazed doors, five large round-arched second-floor windows, five-segment
upper cornice with arched centre name/date panel, two circular attic grilles, metal canopy on
wrought-iron brackets, lava-stone bulkhead veneer. Photos: front looking SW + canopy detail (1992)
viewed. REASSIGNED from queue top candidate 88b502a6 (28x6 m strip, contradicted) to 67cf8ab7:
30.5x17.2 m rectangle matching 90x60 ft, NE-end adjacency and SW corner in photo; OSM floors=1
contradicts two stories. Facade = NW long edge v=10.4. Anchor = ring vertex-mean. No args."""
import math, sys
from pathlib import Path
REF = "92001748"; NAME = "Volcano Block Building"
GERS = "67cf8ab7-3ba1-4890-875e-e49ccac3598b"
FOOTPRINTS=[
 {'gersId': '67cf8ab7-3ba1-4890-875e-e49ccac3598b', 'version': 2, 'outline': [[-155.087066, 19.7256586], [-155.086815, 19.7257968], [-155.0869009, 19.7259292], [-155.0871469, 19.7257901], [-155.087066, 19.7256586]]},
]
ANG = 30; EAVE = 8.6; TOTAL = 9.6
WALL = [0.8, 0.74, 0.64, 1]; ROOF = [0.38, 0.4, 0.42, 1]
ACCENT = [0.15, 0.19, 0.21, 1]; TEXTURE = "stucco"
ANCHOR = (-155.08699896, 19.725766659999998)
WKB = "01030000000100000005000000fed2a23ec96263c0a70f13c3c4b93340ac394030c76263c09d8aafd1cdb93340c66f65e4c76263c02136fd7ed6b9334054ae4be8c96263c0b5424761cdb93340fed2a23ec96263c0a70f13c3c4b93340"
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import (UVSculptor, footprint_from_wkb, uv_transform,
                        ModelSpec, write_model, Builder, install_panelization)
install_panelization(Builder, [True, 2.6])
PTS = footprint_from_wkb(WKB, *ANCHOR)
T, _th = uv_transform(ANG)

def massing(s):
    s.walls(-12.1,18.4,-6.8,10.4,0,8.6)                 # 30.5 x 17.2 m block
    s.roof_hip(-12.1,18.4,-6.8,10.4,8.55,8.95,inset=8.0,over=0.1)  # low roof behind parapet
    for u in (-6.0,9.0):                                 # round roof vents in photo
        s.cyl(u,1.5,0.85,9.0,9.6,mat="trim")

def openings(s):
    front=((-12.1,10.4),(18.4,10.4))                     # Waianuenue facade
    # five large arched windows, centre largest
    for u,w in ((-8.5,2.0),(-2.5,2.0),(3.2,2.7),(9.5,1.7),(14.5,1.7)):
        s.win(front,(u+12.1)/30.5,w,4.7,7.6,"arch")
    for u in (-5.5,11.8):                                # two circular attic grilles
        s.win(front,(u+12.1)/30.5,0.85,7.75,8.6,"disc")
    # three retail show windows + glazed door pairs; stair entry east of centre
    for u in (-8.0,0.5,13.5):
        s.win(front,(u+12.1)/30.5,5.2,0.75,3.7)
    for u in (-3.8,6.8,16.8):
        s.win(front,(u+12.1)/30.5,1.8,0.1,3.6,"door")
    s.win(front,(10.2+12.1)/30.5,1.3,0.1,3.6,"door")     # second-floor stair entry
    back=((18.4,-6.8),(-12.1,-6.8))
    for i in range(6):
        s.win(back,0.12+i*0.15,1.3,4.8,7.2)
        s.win(back,0.12+i*0.15,1.6,0.9,3.4)
    for seg in (((18.4,10.4),(18.4,-6.8)),((-12.1,-6.8),(-12.1,10.4))):
        for t in (0.3,0.62):
            s.win(seg,t,1.2,4.8,7.2)

def materials(s):
    # five-segment cornice + arched centre name/date panel (boxed relief)
    s.box(-12.1,18.4,10.15,10.65,8.05,8.6,"trim")
    s.box(0.6,5.8,10.2,10.7,8.6,9.15,"trim")
    s.box(1.6,4.8,10.25,10.72,9.15,9.45,"trim")
    for u in (-12.0,-5.6,0.4,6.6,12.2,18.2):             # facade columns/piers
        s.box(u-0.3,u+0.3,10.2,10.62,0,8.05,"trim")
    s.box(-12.1,18.4,10.25,10.6,3.95,4.45,"trim")        # canopy-level band
    s.box(-12.1,18.4,10.3,10.62,0,0.75,"accent")         # lava-stone bulkhead veneer
    # two-tone stucco: light panel band under arched windows
    s.box(-12.1,18.4,10.32,10.55,4.45,5.35,"trim")
    # metal canopy over sidewalk on wrought-iron brackets
    s.roof_shed_v(-12.1,18.4,10.4,13.3,4.15,3.65,over=0.05)
    s.brackets(((-12.1,10.55),(18.4,10.55)),3.75,n=14)

def build():
    s = UVSculptor(PTS, T, _th)
    massing(s); openings(s); materials(s)
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "Parapet/cornice 8.6 m, low roof/vents to 9.6 m; two tall commercial stories.")
if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      extras={"held": True, "heldReason": "pending independent judge; see README"}))
