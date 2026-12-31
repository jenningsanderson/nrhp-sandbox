#!/usr/bin/env python3
"""Aliiolani Hale (72000414). Evidence: Two-story concrete-block Italian Renaissance judiciary building, 35'5in high, 173'8in front x 118'4in deep, four-story central clock tower 81'4in, King St lanais with coupled Ionic columns in three bays each side of axial arched entrance, arched first-floor windows between piers, belt course at second-floor sills, dentil/egg-and-dart cornice with cast balustrade between paneled pedestals, slight-slope built-up roof. Photos viewed: clock tower close, interior stair hall, full King St facade with Kamehameha statue (B/W).
Match: Score 90 point-in-footprint, candidate named Ali'iolani Hale, area 3249.8 m2. Frontage in UV frame (u=NE depth, v=NW-SE frontage) 53.7 m = 173'8in nomination front; depth 75.5 m vs 118'4in (36.1 m) original because footprint merges the 1941 makai addition and courtyard wings. Modelled whole footprint: original King St block + side wings + rear addition around open courtyard (u -22.7..-1.1, v -10.8..11.7), tower at King St front (u=34.5).
Local frame u at 35 deg from east. Sculpt origin = footprint ring
vertex-mean anchor. No arguments; writes candidate.gltf beside itself.
No generator, no photo textures."""
import math, sys
from pathlib import Path

REF = "72000414"; NAME = "Aliiolani Hale"
GERS = "e50ece31-f310-4639-ba08-62a916d4cb84"
FOOTPRINTS=[
 {'gersId': 'e50ece31-f310-4639-ba08-62a916d4cb84', 'version': 3, 'outline': [[-157.8599405, 21.3057011], [-157.8600059, 21.3057895], [-157.8602958, 21.3056034], [-157.8602269, 21.3055102], [-157.860217, 21.3055166], [-157.8602103, 21.3055076], [-157.8603831, 21.3053972], [-157.8604581, 21.3054991], [-157.8606066, 21.3054041], [-157.8605359, 21.3053081], [-157.8605219, 21.305317], [-157.8603686, 21.305108], [-157.8603759, 21.3051033], [-157.860311, 21.3050143], [-157.8601708, 21.3051031], [-157.8602644, 21.3052315], [-157.8600916, 21.3053409], [-157.8600007, 21.3052163], [-157.8597158, 21.3053966], [-157.859783, 21.3054888], [-157.8597971, 21.3054798], [-157.8598551, 21.305559], [-157.8598419, 21.3055674], [-157.8598807, 21.3056202], [-157.8598941, 21.3056116], [-157.8599537, 21.3056926], [-157.8599405, 21.3057011]]},
]
ANG = 35; EAVE = 10.8; TOTAL = 24.8
WALL = [0.72, 0.66, 0.56, 1]; ROOF = [0.45, 0.44, 0.42, 1]
ACCENT = [0.16, 0.18, 0.2, 1]; TEXTURE = "ashlar"
ANCHOR = (-157.86014255384617, 21.305426434615388)
WKB = "0103000000010000001b0000003080f0a184bb63c0ead9626d424e3540bfdb172b85bb63c0cff57d38484e35405bbc0e8b87bb63c0e18b40063c4e3540765490fa86bb63c02c989dea354e3540d34ecde586bb63c09762fd55364e3540d645c0d786bb63c0f0adfebe354e3540ff90234288bb63c03c4aca822e4e354081e26cdf88bb63c01a756330354e35401937da168abb63c077908df62e4e35401671958289bb63c033b4f0ab284e3540bd3f396589bb63c0afe94141294e35402bf0ba2388bb63c07bbfd18e1b4e354088180a3388bb63c0d466f73f1b4e3540732cefaa87bb63c0f54fcb6a154e35402cdfe98486bb63c081689c3c1b4e354038fd344987bb63c08335cea6234e35400fb2d1de85bb63c097a13bd22a4e35403021302085bb63c0c5b4caa7224e3540589bb5ca82bb63c0424fb9782e4e35400455a35783bb63c0564b9583344e35404336357583bb63c0b09696ec334e354090b9d7ee83bb63c09bff571d394e3540600729d383bb63c048b945aa394e3540c59e872484bb63c03aff1b203d4e3540bfb0a14084bb63c03a47d38f3c4e354060329fbd84bb63c014a1c7de414e35403080f0a184bb63c0ead9626d424e3540"
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import (UVSculptor, footprint_from_wkb, uv_transform,
                        ModelSpec, write_model, Builder, install_panelization)

install_panelization(Builder, [True, 2.6])
PTS = footprint_from_wkb(WKB, *ANCHOR)
T, _th = uv_transform(ANG)

def massing(s):
    # Original King St block (u -1..34.5), side wings, 1941 rear addition
    # (u -41..-22) around open courtyard u -22.7..-1.1, v -10.8..11.7.
    s.walls(-1,34.5,-28,25.6,0,EAVE)
    s.box(-1,34.5,-28,25.6,EAVE,EAVE+0.25,"roof")
    s.walls(-41,-22,-28,25.6,0,10.2)
    s.box(-41,-22,-28,25.6,10.2,10.45,"roof")
    s.walls(-22,-1,-28,-10.8,0,10.2); s.box(-22,-1,-28,-10.8,10.2,10.45,"roof")
    s.walls(-22,-1,11.7,25.6,0,10.2); s.box(-22,-1,11.7,25.6,10.2,10.45,"roof")
    # Four-story central clock tower at King St front, centre v=-1.2.
    s.box(27.5,34.9,-6.0,3.6,0,17.5,"wall")
    s.box(28.3,34.9,-5.4,3.0,17.5,22.6,"wall")
    s.box(27.9,35.1,-5.8,3.4,22.6,23.3,"trim")   # tower cornice
    s.box(28.6,34.6,-5.0,2.6,23.3,24.0,"wall")  # balustrade stage
    s.box(31.4,31.8,-1.4,-1.0,24.0,TOTAL,"trim") # flagpole base/staff

def openings(s):
    front=((34.5,-28),(34.5,25.6))
    # Arched windows: solid end bays + behind lanais, two floors.
    for t in (0.045,0.115,0.885,0.955):
        s.win(front,t,1.7,1.3,4.4,"arch"); s.win(front,t,1.7,6.2,9.3,"arch")
    for t in (0.22,0.30,0.38,0.62,0.70,0.78):
        s.win(front,t,1.6,1.4,4.3,"arch"); s.win(front,t,1.6,6.3,9.2,"arch")
    # Axial arched entrance at tower base + tower windows/clock.
    s.win(front,0.5,3.2,0,4.6,"arch")
    tfront=((34.9,-6.0),(34.9,3.6))
    for t in (0.32,0.68):
        s.win(tfront,t,1.3,12.0,15.8,"arch"); s.win(tfront,t,1.3,18.3,21.6,"arch")
    s.win(((34.9,-5.4),(34.9,3.0)),0.5,3.0,19.2,22.2,"disc")
    # Side elevations (Punchbowl / Mililani ends) arched rhythm.
    for seg in (((-41,-28),(34.5,-28)),((34.5,25.6),(-41,25.6))):
        for i in range(9):
            t=(i+0.5)/9
            s.win(seg,t,1.6,1.4,4.3,"arch"); s.win(seg,t,1.6,6.3,9.2,"arch")
    # Rear addition windows, regular.
    rear=((-41,25.6),(-41,-28))
    for i in range(8):
        t=(i+0.5)/8; s.win(rear,t,1.5,1.5,4.2,"arch"); s.win(rear,t,1.5,6.2,9.0,"arch")

def materials(s):
    # King St lanais: coupled Ionic columns, two levels, each side of tower.
    for v in (-19,-15.5,-12,-8.5,6,9.5,13,16.5):
        s.column(35.3,v,0,5.2,0.22,"trim"); s.column(35.3,v,5.2,10.2,0.20,"trim")
    s.box(34.9,35.7,-20,17.5,5.0,5.45,"trim")   # lanai entablature 1
    s.box(34.9,35.7,-20,17.5,9.9,10.45,"trim")  # lanai entablature 2
    # Belt course + crowning cornice/balustrade on original block.
    s.band(-1,34.5,-28,25.6,5.35,5.7,mat="trim",off=0.09)
    s.band(-1,34.5,-28,25.6,10.15,10.8,mat="trim",off=0.12)
    s.band(-41,-22,-28,25.6,9.7,10.2,mat="trim",off=0.10)
    for i in range(14):  # balustrade pedestals along King St parapet
        v=-26+i*3.9; s.box(34.2,34.8,v-0.35,v+0.35,10.8,11.55,"trim")
    for v in (-6.2,3.8):  # tower corner urn pedestals
        s.box(34.3,35.0,v-0.4,v+0.4,23.3,24.3,"trim")
    s.band(27.5,34.9,-6.0,3.6,16.9,17.5,mat="trim",off=0.10)
    s.steps(((34.5,-6),(34.5,3.6)),0.5,w=4.5,top=0.5,n=3)

def build():
    s = UVSculptor(PTS, T, _th)
    massing(s); openings(s); materials(s)
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "Eave 10.8 m / total 24.8 m; see README.")

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      extras={"held": True, "heldReason": "pending independent judge; see README"}))
