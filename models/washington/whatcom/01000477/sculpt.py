#!/usr/bin/env python3
"""Hotel Laube (01000477) — manual bespoke sculpt, Whatcom County, Washington.
Evidence (S7+photos): Hotel Laube 3st brick central bay paired tall windows sandstone lintels gabled parapet 18ft ground bays cast-iron columns.
Footprint: Overture 2026-12-16.0 GERS 4c9eaee4-a93e-4f3e-9b7f-dbfc517b2ee0, 33.1 x 34.3 m in local u/v frame
(u at 45.1 deg from east), area 1067.2 m2, rectangularity 0.94; sculpt
origin = footprint ring vertex-mean anchor (-122.4776684, 48.7475885), never NRHP point.
Footprint bounds lock plan/orientation/scale; form/features from nomination.
Clean standalone: `python sculpt.py` writes candidate.gltf beside this script.
No generator, no stage parameter, no photo textures."""
import json, math, struct, sys
from pathlib import Path
REF = "01000477"; NAME = 'Hotel Laube'; GERS = "4c9eaee4-a93e-4f3e-9b7f-dbfc517b2ee0"
ANGLE = 45.1; EAVE = 10.6; TOTAL = 11.4
WALL = [0.55, 0.34, 0.27, 1]; ROOF = [0.32, 0.3, 0.29, 1]; ACCENT = [0.18, 0.22, 0.26, 1]; TEXTURE = "brick"
ANCHOR = (-122.4776684, 48.7475885)
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import UVSculptor, uv_transform, ModelSpec, write_model
import footprints
FOOTPRINTS=[
 {'gersId':'4c9eaee4-a93e-4f3e-9b7f-dbfc517b2ee0','version':1,
  'outline':[[-122.4775711,48.7475085],[-122.4774277,48.7476064],[-122.4774703,48.7476335],[-122.4777631,48.74782],[-122.4780755,48.7476118],[-122.4777703,48.747413],[-122.477601,48.7475265],[-122.4775711,48.7475085]]},
]
footprints.use(FOOTPRINTS)

def footprint_pts():
    """Outline in metres from the mean of its points."""
    return footprints.metres()

PTS = footprint_pts()
T, _th = uv_transform(ANGLE)
_U = (math.cos(_th), math.sin(_th)); _V = (-math.sin(_th), math.cos(_th))
U0, U1 = -19.27, 13.87; V0, V1 = -11.3, 22.98   # footprint bounds in u/v (m)

def build():
    s = UVSculptor(PTS, T, _th)
    # --- massing: footprint-locked main block + roof form (S7/photo) ---
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.box(U0+0*(U1-U0),U0+1*(U1-U0),V0+0*(V1-V0),V0+1*(V1-V0),EAVE-0.12,EAVE+0.30,mat='roof')  # flat roof/parapet
    # --- identity: openings / porch / tower from nomination + photo ---
    s.win(((U0,V0),(U1,V0)),0.071,1.8,0.35,3.4,'rect')
    s.win(((U0,V0),(U1,V0)),0.214,1.8,0.35,3.4,'rect')
    s.win(((U0,V0),(U1,V0)),0.357,1.8,0.35,3.4,'rect')
    s.win(((U0,V0),(U1,V0)),0.5,1.8,0.35,3.4,'rect')
    s.win(((U0,V0),(U1,V0)),0.643,1.8,0.35,3.4,'rect')
    s.win(((U0,V0),(U1,V0)),0.786,1.8,0.35,3.4,'rect')
    s.win(((U0,V0),(U1,V0)),0.929,1.8,0.35,3.4,'rect')
    s.win(((U0,V0),(U1,V0)),0.071,0.95,4.38,5.98,'rect')
    s.win(((U0,V0),(U1,V0)),0.214,0.95,4.38,5.98,'rect')
    s.win(((U0,V0),(U1,V0)),0.357,0.95,4.38,5.98,'rect')
    s.win(((U0,V0),(U1,V0)),0.5,0.95,4.38,5.98,'rect')
    s.win(((U0,V0),(U1,V0)),0.643,0.95,4.38,5.98,'rect')
    s.win(((U0,V0),(U1,V0)),0.786,0.95,4.38,5.98,'rect')
    s.win(((U0,V0),(U1,V0)),0.929,0.95,4.38,5.98,'rect')
    s.win(((U0,V0),(U1,V0)),0.071,0.95,7.92,9.52,'rect')
    s.win(((U0,V0),(U1,V0)),0.214,0.95,7.92,9.52,'rect')
    s.win(((U0,V0),(U1,V0)),0.357,0.95,7.92,9.52,'rect')
    s.win(((U0,V0),(U1,V0)),0.5,0.95,7.92,9.52,'rect')
    s.win(((U0,V0),(U1,V0)),0.643,0.95,7.92,9.52,'rect')
    s.win(((U0,V0),(U1,V0)),0.786,0.95,7.92,9.52,'rect')
    s.win(((U0,V0),(U1,V0)),0.929,0.95,7.92,9.52,'rect')
    s.win(((U0,V0),(U1,V0)),0.5,1.15,0.12,2.45,'door')
    s.steps(((U0,V0),(U1,V0)),0.5,w=2.0,top=0.45,n=3)
    s.win(((U0,V1),(U0,V0)),0.071,0.95,0.35,3.4,'rect')
    s.win(((U0,V1),(U0,V0)),0.214,0.95,0.35,3.4,'rect')
    s.win(((U0,V1),(U0,V0)),0.357,0.95,0.35,3.4,'rect')
    s.win(((U0,V1),(U0,V0)),0.5,0.95,0.35,3.4,'rect')
    s.win(((U0,V1),(U0,V0)),0.643,0.95,0.35,3.4,'rect')
    s.win(((U0,V1),(U0,V0)),0.786,0.95,0.35,3.4,'rect')
    s.win(((U0,V1),(U0,V0)),0.929,0.95,0.35,3.4,'rect')
    s.win(((U0,V1),(U0,V0)),0.071,0.95,4.38,5.98,'rect')
    s.win(((U0,V1),(U0,V0)),0.214,0.95,4.38,5.98,'rect')
    s.win(((U0,V1),(U0,V0)),0.357,0.95,4.38,5.98,'rect')
    s.win(((U0,V1),(U0,V0)),0.5,0.95,4.38,5.98,'rect')
    s.win(((U0,V1),(U0,V0)),0.643,0.95,4.38,5.98,'rect')
    s.win(((U0,V1),(U0,V0)),0.786,0.95,4.38,5.98,'rect')
    s.win(((U0,V1),(U0,V0)),0.929,0.95,4.38,5.98,'rect')
    s.win(((U0,V1),(U0,V0)),0.071,0.95,7.92,9.52,'rect')
    s.win(((U0,V1),(U0,V0)),0.214,0.95,7.92,9.52,'rect')
    s.win(((U0,V1),(U0,V0)),0.357,0.95,7.92,9.52,'rect')
    s.win(((U0,V1),(U0,V0)),0.5,0.95,7.92,9.52,'rect')
    s.win(((U0,V1),(U0,V0)),0.643,0.95,7.92,9.52,'rect')
    s.win(((U0,V1),(U0,V0)),0.786,0.95,7.92,9.52,'rect')
    s.win(((U0,V1),(U0,V0)),0.929,0.95,7.92,9.52,'rect')
    s.win(((U1,V0),(U1,V1)),0.071,0.95,0.35,3.4,'rect')
    s.win(((U1,V0),(U1,V1)),0.214,0.95,0.35,3.4,'rect')
    s.win(((U1,V0),(U1,V1)),0.357,0.95,0.35,3.4,'rect')
    s.win(((U1,V0),(U1,V1)),0.5,0.95,0.35,3.4,'rect')
    s.win(((U1,V0),(U1,V1)),0.643,0.95,0.35,3.4,'rect')
    s.win(((U1,V0),(U1,V1)),0.786,0.95,0.35,3.4,'rect')
    s.win(((U1,V0),(U1,V1)),0.929,0.95,0.35,3.4,'rect')
    s.win(((U1,V0),(U1,V1)),0.071,0.95,4.38,5.98,'rect')
    s.win(((U1,V0),(U1,V1)),0.214,0.95,4.38,5.98,'rect')
    s.win(((U1,V0),(U1,V1)),0.357,0.95,4.38,5.98,'rect')
    s.win(((U1,V0),(U1,V1)),0.5,0.95,4.38,5.98,'rect')
    s.win(((U1,V0),(U1,V1)),0.643,0.95,4.38,5.98,'rect')
    s.win(((U1,V0),(U1,V1)),0.786,0.95,4.38,5.98,'rect')
    s.win(((U1,V0),(U1,V1)),0.929,0.95,4.38,5.98,'rect')
    s.win(((U1,V0),(U1,V1)),0.071,0.95,7.92,9.52,'rect')
    s.win(((U1,V0),(U1,V1)),0.214,0.95,7.92,9.52,'rect')
    s.win(((U1,V0),(U1,V1)),0.357,0.95,7.92,9.52,'rect')
    s.win(((U1,V0),(U1,V1)),0.5,0.95,7.92,9.52,'rect')
    s.win(((U1,V0),(U1,V1)),0.643,0.95,7.92,9.52,'rect')
    s.win(((U1,V0),(U1,V1)),0.786,0.95,7.92,9.52,'rect')
    s.win(((U1,V0),(U1,V1)),0.929,0.95,7.92,9.52,'rect')
    s.win(((U1,V1),(U0,V1)),0.083,0.95,0.35,3.4,'rect')
    s.win(((U1,V1),(U0,V1)),0.25,0.95,0.35,3.4,'rect')
    s.win(((U1,V1),(U0,V1)),0.417,0.95,0.35,3.4,'rect')
    s.win(((U1,V1),(U0,V1)),0.583,0.95,0.35,3.4,'rect')
    s.win(((U1,V1),(U0,V1)),0.75,0.95,0.35,3.4,'rect')
    s.win(((U1,V1),(U0,V1)),0.917,0.95,0.35,3.4,'rect')
    s.win(((U1,V1),(U0,V1)),0.083,0.95,4.38,5.98,'rect')
    s.win(((U1,V1),(U0,V1)),0.25,0.95,4.38,5.98,'rect')
    s.win(((U1,V1),(U0,V1)),0.417,0.95,4.38,5.98,'rect')
    s.win(((U1,V1),(U0,V1)),0.583,0.95,4.38,5.98,'rect')
    s.win(((U1,V1),(U0,V1)),0.75,0.95,4.38,5.98,'rect')
    s.win(((U1,V1),(U0,V1)),0.917,0.95,4.38,5.98,'rect')
    s.win(((U1,V1),(U0,V1)),0.083,0.95,7.92,9.52,'rect')
    s.win(((U1,V1),(U0,V1)),0.25,0.95,7.92,9.52,'rect')
    s.win(((U1,V1),(U0,V1)),0.417,0.95,7.92,9.52,'rect')
    s.win(((U1,V1),(U0,V1)),0.583,0.95,7.92,9.52,'rect')
    s.win(((U1,V1),(U0,V1)),0.75,0.95,7.92,9.52,'rect')
    s.win(((U1,V1),(U0,V1)),0.917,0.95,7.92,9.52,'rect')
    # --- materials / refinement: foundation, cornice, dormers, chimneys ---
    s.band(U0,U1,V0,V1,0,0.55,mat='trim',off=0.05)  # foundation/water table
    s.band(U0,U1,V0,V1,EAVE-0.32,EAVE,mat='trim',off=0.10)  # cornice/eave band
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave 10.6m/total 11.4m from stories+photo proportion; Overture height None noted.', photo_credit="NRHP nomination Photos PDF")
if __name__ == "__main__":
    res = write_model(SPEC, build().B.g, HERE, "candidate",
                      extras={"nrhpRef": REF, "overtureBuildingId": GERS,
                               "anchorLonLat": [ANCHOR[0], ANCHOR[1]],
                               "anchorMethod": "footprint vertex-mean (Overture 2026-12-16.0 WA cache)",
                               "overtureRelease": "2026-12-16.0"})
    print(REF, res)
