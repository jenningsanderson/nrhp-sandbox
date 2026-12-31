#!/usr/bin/env python3
"""B. Ikeuchi & Sons (100007882). NPS PDFs placeholder; state nomination PDF Section 7 + Photos 1-2 viewed. Matched footprint is the 1927 Hardware Store only (OSM name, point-in, 11.3x13.4m vs nomination 34x38ft=10.4x11.6m plus awning/sidewalk enclosure): single story, shiplap, parapet+bracketed cornice obscuring hip roof, totan pent awning wrapping Mamane+Lehua, 4 bays, recessed entry. Residence/orchid/paint warehouse are separate footprints north, not modeled. Front v=-6.7 Mamane, west u=-5.65 Lehua."""
import math, sys
from pathlib import Path
REF = "100007882"; NAME = "B. Ikeuchi & Sons, Inc. Property"
GERS = "0ddee238-8c9e-42a5-94b8-7f84f339c1b7"
FOOTPRINTS=[
 {'gersId': '0ddee238-8c9e-42a5-94b8-7f84f339c1b7', 'version': 2, 'outline': [[-155.469305, 20.0796286], [-155.4694108, 20.0796494], [-155.4694372, 20.0795307], [-155.4693314, 20.0795099], [-155.469305, 20.0796286]]},
]
ANG = -11.7; EAVE = 5.0; TOTAL = 6.4
WALL = [0.55, 0.74, 0.62, 1]; ROOF = [0.52, 0.53, 0.50, 1]  # mint-green shiplap, grey totan (not sage)
ACCENT = [0.13, 0.2, 0.18, 1]; TEXTURE = "clapboard"
ANCHOR = (-155.4693711, 20.07957965)
WKB = "010300000001000000050000002d5beb8b046f63c086d3388a62143440744ccc69056f63c0622530e763143440d3b029a1056f63c02a87bb1f5c1434408cbf48c3046f63c04f35c4c25a1434402d5beb8b046f63c086d3388a62143440"
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import (UVSculptor, footprint_from_wkb, uv_transform,
                        ModelSpec, write_model, Builder, install_panelization)
install_panelization(Builder, [True, 0.8])  # finer panels: openings read as rectangles
PTS = footprint_from_wkb(WKB, *ANCHOR)
T, _th = uv_transform(ANG)

def build():
    s = UVSculptor(PTS, T, _th); s.shed_v_step = 999  # continuous awning planes, no sawtooth
    # Massing: rectangular hardware store, parapet front, hip behind
    s.walls(-5.65,5.65,-6.7,6.7,0,5.0)
    s.walls(-5.8,5.8,-6.9,-6.55,5.0,6.4)    # Mamane false-front parapet (panelized walls)
    s.walls(-5.9,-5.55,-6.7,6.7,5.0,6.4)     # Lehua parapet wrap (street faces only; rear wrap unverified, no photo in cache)
    s.roof_hip(-5.65,5.65,-6.7,6.7,5.0,6.0,inset=4.5,over=0.25)  # hip parallel to Mamane
    # ==OPENINGS==
    front=((-5.65,-6.7),(5.65,-6.7))
    for u in (-4.0,-1.3,3.9):  # three 4-pane display windows, kick plates below
        s.win(front,(u+5.65)/11.3,2.1,0.75,3.3)
    s.win(front,(1.4+5.65)/11.3,1.8,0.1,3.3,"door")  # recessed double entry, right of center
    for u in (-4.0,-1.3,1.4,3.9):  # transom bank above the awning line, legible
        s.win(front,(u+5.65)/11.3,2.0,4.3,4.85)
    west=((-5.65,6.7),(-5.65,-6.7))
    s.win(west,0.62,1.7,0.1,2.9)          # sliding barn door leaf, Lehua storage enclosure
    s.box(-5.85,-5.68,-2.55,-0.68,2.98,3.14,"trim")  # barn-door track
    s.win(west,0.62,1.8,3.15,3.85)        # wire-screen vent above door
    for t in (0.28,0.40):
        s.win(west,t,1.0,3.2,3.95)        # louvered vents, regular rectangles
    back=((5.65,6.7),(-5.65,6.7))
    s.win(back,0.25,1.0,0.4,2.7,"door")
    for u in (1.5,3.0):
        s.win(back,(5.65-u)/11.3,1.1,1.5,3.1)  # jalousies, makai office
    for u in (-2.5,-1.2,0.1):
        s.win(back,(5.65-u)/11.3,1.0,4.0,4.7)  # 6-pane awning windows under eave
    # ==MATERIALS==
    s.roof_shed_v(-5.65,5.65,-8.3,-6.7,3.6,4.2,over=0.05)  # totan pent awning, Mamane, one continuous plane below transom bank
    # Lehua awning wrap as a single quad (roof_shed_u segments overlap into sawtooth)
    s.B.roof_quad("roof",(s.T(-7.25,6.7),3.6),(s.T(-7.25,-6.7),3.6),
                  (s.T(-5.65,-6.7),4.2),(s.T(-5.65,6.7),4.2))
    s.brackets(((-5.65,-6.97),(5.65,-6.97)),6.25,n=10)       # modillion cornice brackets, proud of parapet
    s.brackets(((-5.97,6.7),(-5.97,-6.7)),6.25,n=12)
    s.band(-5.65,5.65,-6.7,6.7,0,0.3,mat="trim",off=0.05)

    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "Parapet total 6.4 m, hip ridge 6.0 behind parapet (photo proportions).")

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate", stage=5,
                      texture_from_stage=5, wall_color_from_stage=5,
                      extras={"held": True, "heldReason": "pending independent judge; hardware store only of 4-building property; state nomination substitute"}))
