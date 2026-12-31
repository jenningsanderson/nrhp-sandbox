#!/usr/bin/env python3
"""Andrade Property (100011893). NPS PDFs placeholder; no state nomination PDF found. REASSIGNED from queue-top 8aa31886 (north secondary building, 1.4m from parcel point) to 57fac888: the Andrade Building itself, east of/abutting Ikeuchi hardware store per Ikeuchi nomination ('Hilo-side wall abuts the Andrade Building'), 22.6m Mamane front matching photo of 2-story clapboard ANDRADE BLDG 1924, cavetto cornice, corrugated awning, 6 paired upstairs windows, storefronts, shingle east gable. SAH Archipedia + Historic Hawaii summary corroborate. Other property buildings (incl. Ohia Lanai, 8aa31886) not modeled. Front v=-10.9 Mamane."""
import math, sys
from pathlib import Path
REF = "100011893"; NAME = "John J., Sr. and Rose Andrade Property"
GERS = "57fac888-ad89-4ed3-a26b-30678f3fe476"
FOOTPRINTS=[
 {'gersId': '57fac888-ad89-4ed3-a26b-30678f3fe476', 'version': 1, 'outline': [[-155.469305, 20.0796286], [-155.4693314, 20.0795099], [-155.4691209, 20.0794629], [-155.4690909, 20.0795843], [-155.4691569, 20.0795982], [-155.4691509, 20.0796236], [-155.4692291, 20.07964], [-155.4692358, 20.0796117], [-155.469305, 20.0796286]]},
]
ANG = -13.3; EAVE = 7.0; TOTAL = 8.1
WALL = [0.50, 0.66, 0.50, 1]; ROOF = [0.50, 0.52, 0.50, 1]  # pale-green clapboard, corrugated grey roof
ACCENT = [0.38, 0.30, 0.22, 1]; TEXTURE = "clapboard"  # accent: weathered shingle / dark wood
ANCHOR = (-155.4692026125, 20.0795824)
WKB = "010300000001000000090000002d5beb8b046f63c086d3388a621434408cbf48c3046f63c04f35c4c25a143440d86bd509036f63c0cdbe3cae571434403d4bebca026f63c06ac6fda25f1434402bc65455036f63c00ad2318c60143440728cbf48036f63c063fd5536621434409cdabeec036f63c015747b496314344099e3cbfa036f63c004e1af6e611434402d5beb8b046f63c086d3388a62143440"
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import (UVSculptor, footprint_from_wkb, uv_transform,
                        ModelSpec, write_model, Builder, install_panelization)
install_panelization(Builder, [True, 0.8])  # finer panels: paired windows read as rectangles
PTS = footprint_from_wkb(WKB, *ANCHOR)
T, _th = uv_transform(ANG)

def build():
    s = UVSculptor(PTS, T, _th); s.shed_v_step = 999  # continuous awning plane, no sawtooth
    # Massing: 2-story Andrade Building + rear appendage in footprint notch
    # Rectangles fitted to the 332.9 m2 footprint outline (uv pts: main
    # u -11.3..11.35, v -10.9..2.65; appendage u -4.16..4.21, v 2.65..5.62;
    # modelled plan ~333 m2, notch corners respected).
    s.walls(-11.3,11.35,-10.9,2.65,0,7.0)
    s.walls(-4.16,4.21,2.65,5.62,0,4.6)           # rear one-story appendage
    s.walls(-11.45,11.5,-11.1,-10.75,7.0,7.9)     # false-front parapet (panelized walls)
    s.box(-6.0,6.0,-11.22,-11.08,7.18,7.72,"trim")  # name-board zone on parapet (lettering not modelled)
    s.roof_gable(-11.3,11.35,-10.9,2.65,7.0,8.1,axis="u",over=0.35,gable="accent")  # ridge along Mamane, shingle gable ends
    s.roof_shed_v(-4.16,4.21,2.65,5.62,4.85,4.35,over=0.25)
    # ==OPENINGS==
    front=((-11.3,-10.9),(11.35,-10.9))
    for u in (-8.8,-5.3,-1.8,1.8,5.3,8.8):  # six paired upstairs windows (photo)
        for du in (-0.55,0.55):
            s.win(front,(u+du+11.3)/22.65,0.95,4.35,6.35)
    for u in (-8.8,-5.3,1.8,5.3,8.8):       # storefront display windows
        s.win(front,(u+11.3)/22.65,2.6,0.65,3.15)
    for u in (-1.8,-3.6):                   # cafe/store entries
        s.win(front,(u+11.3)/22.65,1.4,0.1,3.15,"door")
    # Rear/east fenestration has no photo evidence: reduced to a sparse
    # estimated set, labelled estimated here and in README (judge fix).
    back=((11.35,2.65),(-11.3,2.65))
    for u in (-6.0,0.0,6.0):
        s.win(back,(11.35-u)/22.65,1.1,4.35,6.2)
    east=((11.35,-10.9),(11.35,2.65))
    for v in (-6.0,-1.0):
        s.win(east,(v+10.9)/13.55,1.1,4.3,6.1)
    # ==MATERIALS==
    s.roof_shed_v(-11.3,11.35,-12.7,-10.9,3.5,4.15,over=0.05)  # corrugated sidewalk awning, one continuous plane clear of storefronts
    s.brackets(((-11.3,-11.17),(11.35,-11.17)),7.75,n=18)       # cavetto cornice brackets, proud of parapet
    s.band(-11.3,11.35,-10.9,2.65,3.85,4.1,mat="trim",off=0.06)  # floor band
    s.band(-11.3,11.35,-10.9,2.65,0,0.35,mat="trim",off=0.05)

    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "Eave 7.0, parapet/gable total 8.1 m (photo proportions; 8aa31886 Overture height 3.03 is the other building).")

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate", stage=5,
                      texture_from_stage=5, wall_color_from_stage=5,
                      extras={"held": True, "heldReason": "pending independent judge; reassigned to Andrade Building footprint; nomination not digitized"}))
