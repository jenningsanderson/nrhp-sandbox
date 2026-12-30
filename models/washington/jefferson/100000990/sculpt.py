#!/usr/bin/env python3
"""F/V WESTERN FLYER (purse seiner) (100000990) — manual bespoke sculpt, Jefferson County, Washington.
Evidence (S7 only; photos not digitized): F/V Western Flyer purse seiner boat 71ft waterline 19.3ft beam wood hull/deckhouse/mast; footprint is commercial building polygon, wrong identity. Vessel form inset held.
Footprint: Overture 2026-12-16.0 GERS 9dd2ce49-6af6-4b07-baa1-755005c82a3f, 40.7 x 20.1 m in local u/v frame
(u at -89.3 deg from east), area 815.5 m2, rectangularity 1.0; sculpt
origin = footprint ring vertex-mean anchor (-122.7809961, 48.1065418), never NRHP point.
Footprint bounds lock plan/orientation/scale; form/features from nomination.
Clean standalone: `python sculpt.py` writes candidate.gltf beside this script.
No generator, no stage parameter, no photo textures."""
import json, math, struct, sys
from pathlib import Path
REF = "100000990"; NAME = 'F/V WESTERN FLYER (purse seiner)'; GERS = "9dd2ce49-6af6-4b07-baa1-755005c82a3f"
ANGLE = -89.3; EAVE = 2.2; TOTAL = 3.2
WALL = [0.3, 0.34, 0.38, 1]; ROOF = [0.82, 0.8, 0.74, 1]; ACCENT = [0.18, 0.22, 0.26, 1]; TEXTURE = "clapboard"
ANCHOR = (-122.7809961, 48.1065418)
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import UVSculptor, uv_transform, ModelSpec, write_model
import footprints
FOOTPRINTS=[
 {'gersId':'9dd2ce49-6af6-4b07-baa1-755005c82a3f','version':2,
  'outline':[[-122.7808373,48.1067131],[-122.7811071,48.1067109],[-122.781105,48.1065966],[-122.7811004,48.1063431],[-122.7808306,48.1063453],[-122.7808373,48.1067131]]},
]
footprints.use(FOOTPRINTS)

def footprint_pts():
    """Outline in metres from the mean of its points."""
    return footprints.metres()

PTS = footprint_pts()
T, _th = uv_transform(ANGLE)
_U = (math.cos(_th), math.sin(_th)); _V = (-math.sin(_th), math.cos(_th))
U0, U1 = -8.62, 11.71; V0, V1 = -0.8, 4.81   # footprint bounds in u/v (m)

def build():
    s = UVSculptor(PTS, T, _th)
    # --- massing: footprint-locked main block + roof form (S7/photo) ---
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.box(U0+0*(U1-U0),U0+1*(U1-U0),V0+0*(V1-V0),V0+1*(V1-V0),EAVE-0.12,EAVE+0.30,mat='roof')  # flat roof/parapet
    # --- identity: openings / porch / tower from nomination + photo ---
    s.win(((U1,V1),(U0,V1)),0.25,0.95,0.85,1.85,'rect')
    s.win(((U1,V1),(U0,V1)),0.75,0.95,0.85,1.85,'rect')
    # --- materials / refinement: foundation, cornice, dormers, chimneys ---
    s.box(U0,U1,(V0+V1)/2-2.6,(V0+V1)/2+2.6,0,2.2,mat='wall')  # hull
    s.box(U0+(U1-U0)*0.55,U0+(U1-U0)*0.85,(V0+V1)/2-1.9,(V0+V1)/2+1.9,2.2,4.6,mat='roof')  # deckhouse
    s.box(U0+(U1-U0)*0.68,U0+(U1-U0)*0.70,(V0+V1)/2-0.08,(V0+V1)/2+0.08,4.6,11.0,mat='accent')  # mast
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave 2.2m/total 3.2m from stories+photo proportion; Overture height None noted.', photo_credit="NRHP nomination Photos PDF")
if __name__ == "__main__":
    res = write_model(SPEC, build().B.g, HERE, "candidate",
                      extras={"nrhpRef": REF, "overtureBuildingId": GERS,
                               "anchorLonLat": [ANCHOR[0], ANCHOR[1]],
                               "anchorMethod": "footprint vertex-mean (Overture 2026-12-16.0 WA cache)",
                               "overtureRelease": "2026-12-16.0"})
    print(REF, res)
