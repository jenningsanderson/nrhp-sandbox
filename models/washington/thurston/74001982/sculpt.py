#!/usr/bin/env python3
"""Tenino Depot (74001982) — manual bespoke sculpt, Thurston County, Washington.
Evidence (S7+photos): Tenino Depot 1st 40x80ft native gray sandstone rectangle agent bay track facade gabled hip bellcast wide eaves exposed rafters 2 sandstone chimneys.
Footprint: Overture 2026-12-16.0 GERS eac6b020-7bdd-4637-8e4b-c3f81890e339, 29.2 x 22.0 m in local u/v frame
(u at 90.0 deg from east), area 467.2 m2, rectangularity 0.73; sculpt
origin = footprint ring vertex-mean anchor (-122.8603969, 46.8530214), never NRHP point.
Footprint bounds lock plan/orientation/scale; form/features from nomination.
Clean standalone: `python sculpt.py` writes candidate.gltf beside this script.
No generator, no stage parameter, no photo textures."""
import json, math, struct, sys
from pathlib import Path
REF = "74001982"; NAME = 'Tenino Depot'; GERS = "eac6b020-7bdd-4637-8e4b-c3f81890e339"
ANGLE = 90.0; EAVE = 4.2; TOTAL = 7.2
WALL = [0.72, 0.68, 0.6, 1]; ROOF = [0.36, 0.34, 0.32, 1]; ACCENT = [0.18, 0.22, 0.26, 1]; TEXTURE = "ashlar"
ANCHOR = (-122.8603969, 46.8530214)
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import UVSculptor, uv_transform, ModelSpec, write_model
import footprints
FOOTPRINTS=[
 {'gersId':'eac6b020-7bdd-4637-8e4b-c3f81890e339','version':2,
  'outline':[[-122.8605608,46.8531592],[-122.8605608,46.8528947],[-122.8602719,46.8528947],[-122.8602719,46.8529892],[-122.860331,46.8529892],[-122.860331,46.8530424],[-122.8604239,46.8530424],[-122.8604239,46.8531592],[-122.8605608,46.8531592]]},
]
footprints.use(FOOTPRINTS)

def footprint_pts():
    """Outline in metres from the mean of its points."""
    return footprints.metres()

PTS = footprint_pts()
T, _th = uv_transform(ANGLE)
_U = (math.cos(_th), math.sin(_th)); _V = (-math.sin(_th), math.cos(_th))
U0, U1 = -14.0, 15.24; V0, V1 = -9.52, 12.48   # footprint bounds in u/v (m)

def build():
    s = UVSculptor(PTS, T, _th)
    # --- massing: footprint-locked main block + roof form (S7/photo) ---
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_hip(U0+0*(U1-U0),U0+1*(U1-U0),V0+0*(V1-V0),V0+1*(V1-V0),EAVE,TOTAL,inset=2.6,over=0.35)
    # --- identity: openings / porch / tower from nomination + photo ---
    s.win(((U0,V0),(U1,V0)),0.083,0.95,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.25,0.95,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.75,0.95,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.917,0.95,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.5,1.15,0.12,2.45,'door')
    s.steps(((U0,V0),(U1,V0)),0.5,w=2.0,top=0.45,n=3)
    s.win(((U0,V1),(U0,V0)),0.167,0.95,0.85,2.45,'rect')
    s.win(((U0,V1),(U0,V0)),0.5,0.95,0.85,2.45,'rect')
    s.win(((U0,V1),(U0,V0)),0.833,0.95,0.85,2.45,'rect')
    s.win(((U1,V0),(U1,V1)),0.167,0.95,0.85,2.45,'rect')
    s.win(((U1,V0),(U1,V1)),0.5,0.95,0.85,2.45,'rect')
    s.win(((U1,V0),(U1,V1)),0.833,0.95,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.1,0.95,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.3,0.95,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.5,0.95,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.7,0.95,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.9,0.95,0.85,2.45,'rect')
    s.box((U0+U1)/2+1.6,(U0+U1)/2+4.0,V0-0.85,V0,0.45,EAVE-0.5,mat='wall')  # projecting bay
    s.box((U0+U1)/2+1.5,(U0+U1)/2+4.1,V0-0.95,V0,EAVE-0.5,EAVE-0.28,mat='roof')
    # --- materials / refinement: foundation, cornice, dormers, chimneys ---
    s.band(U0,U1,V0,V1,0,0.55,mat='trim',off=0.05)  # foundation/water table
    s.band(U0,U1,V0,V1,EAVE-0.32,EAVE,mat='trim',off=0.10)  # cornice/eave band
    s.chimney(U0+(U1-U0)*0.3,(V0+V1)/2,TOTAL-1.6,TOTAL+0.85,w=0.78)
    s.chimney(U0+(U1-U0)*0.57,(V0+V1)/2,TOTAL-1.6,TOTAL+0.85,w=0.78)
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave 4.2m/total 7.2m from stories+photo proportion; Overture height 4.176950931549072 noted.', photo_credit="NRHP nomination Photos PDF")
if __name__ == "__main__":
    res = write_model(SPEC, build().B.g, HERE, "candidate",
                      extras={"nrhpRef": REF, "overtureBuildingId": GERS,
                               "anchorLonLat": [ANCHOR[0], ANCHOR[1]],
                               "anchorMethod": "footprint vertex-mean (Overture 2026-12-16.0 WA cache)",
                               "overtureRelease": "2026-12-16.0"})
    print(REF, res)
