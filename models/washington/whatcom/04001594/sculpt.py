#!/usr/bin/env python3
"""Morse Hardware Company Building (04001594) — manual bespoke sculpt, Whatcom County, Washington.
Evidence (S7+photos): Morse Hardware 2st sandstone/dark red brick flat corbelled cornice parapet 55ft front/115 broad 2-bay storefront.
Footprint: Overture 2026-12-16.0 GERS 513b4cd9-7ab5-4ee3-91fc-92d9366777e0, 34.6 x 8.3 m in local u/v frame
(u at -44.2 deg from east), area 283.8 m2, rectangularity 0.99; sculpt
origin = footprint ring vertex-mean anchor (-122.4814093, 48.7459157), never NRHP point.
Footprint bounds lock plan/orientation/scale; form/features from nomination.
Clean standalone: `python sculpt.py` writes candidate.gltf beside this script.
No generator, no stage parameter, no photo textures."""
import json, math, struct, sys
from pathlib import Path
REF = "04001594"; NAME = 'Morse Hardware Company Building'; GERS = "513b4cd9-7ab5-4ee3-91fc-92d9366777e0"
ANGLE = -44.2; EAVE = 7.8; TOTAL = 8.6
WALL = [0.74, 0.66, 0.54, 1]; ROOF = [0.4, 0.38, 0.36, 1]; ACCENT = [0.18, 0.22, 0.26, 1]; TEXTURE = "ashlar"
ANCHOR = (-122.4814093, 48.7459157)
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import UVSculptor, uv_transform, ModelSpec, write_model
import footprints
FOOTPRINTS=[
 {'gersId':'513b4cd9-7ab5-4ee3-91fc-92d9366777e0','version':1,
  'outline':[[-122.4811863,48.745834],[-122.4815233,48.7460517],[-122.4816019,48.7459988],[-122.4814687,48.7459129],[-122.4812662,48.745781],[-122.4811863,48.745834]]},
]
footprints.use(FOOTPRINTS)

def footprint_pts():
    """Outline in metres from the mean of its points."""
    return footprints.metres()

PTS = footprint_pts()
T, _th = uv_transform(ANGLE)
_U = (math.cos(_th), math.sin(_th)); _V = (-math.sin(_th), math.cos(_th))
U0, U1 = -16.54, 18.03; V0, V1 = -3.35, 4.94   # footprint bounds in u/v (m)

def build():
    s = UVSculptor(PTS, T, _th)
    # --- massing: footprint-locked main block + roof form (S7/photo) ---
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.box(U0+0*(U1-U0),U0+1*(U1-U0),V0+0*(V1-V0),V0+1*(V1-V0),EAVE-0.12,EAVE+0.30,mat='roof')  # flat roof/parapet
    # --- identity: openings / porch / tower from nomination + photo ---
    s.win(((U0,V0),(U1,V0)),0.25,4.56,0.35,3.4,'rect')
    s.win(((U0,V0),(U1,V0)),0.75,4.56,0.35,3.4,'rect')
    s.win(((U0,V0),(U1,V0)),0.25,2.4,4.75,6.35,'rect')
    s.win(((U0,V0),(U1,V0)),0.75,2.4,4.75,6.35,'rect')
    s.win(((U0,V0),(U1,V0)),0.5,1.15,0.12,2.45,'door')
    s.steps(((U0,V0),(U1,V0)),0.5,w=2.0,top=0.45,n=3)
    s.win(((U0,V1),(U0,V0)),0.071,2.4,0.35,3.4,'rect')
    s.win(((U0,V1),(U0,V0)),0.214,2.4,0.35,3.4,'rect')
    s.win(((U0,V1),(U0,V0)),0.357,2.4,0.35,3.4,'rect')
    s.win(((U0,V1),(U0,V0)),0.5,2.4,0.35,3.4,'rect')
    s.win(((U0,V1),(U0,V0)),0.643,2.4,0.35,3.4,'rect')
    s.win(((U0,V1),(U0,V0)),0.786,2.4,0.35,3.4,'rect')
    s.win(((U0,V1),(U0,V0)),0.929,2.4,0.35,3.4,'rect')
    s.win(((U0,V1),(U0,V0)),0.071,2.4,4.75,6.35,'rect')
    s.win(((U0,V1),(U0,V0)),0.214,2.4,4.75,6.35,'rect')
    s.win(((U0,V1),(U0,V0)),0.357,2.4,4.75,6.35,'rect')
    s.win(((U0,V1),(U0,V0)),0.5,2.4,4.75,6.35,'rect')
    s.win(((U0,V1),(U0,V0)),0.643,2.4,4.75,6.35,'rect')
    s.win(((U0,V1),(U0,V0)),0.786,2.4,4.75,6.35,'rect')
    s.win(((U0,V1),(U0,V0)),0.929,2.4,4.75,6.35,'rect')
    s.win(((U1,V0),(U1,V1)),0.071,2.4,0.35,3.4,'rect')
    s.win(((U1,V0),(U1,V1)),0.214,2.4,0.35,3.4,'rect')
    s.win(((U1,V0),(U1,V1)),0.357,2.4,0.35,3.4,'rect')
    s.win(((U1,V0),(U1,V1)),0.5,2.4,0.35,3.4,'rect')
    s.win(((U1,V0),(U1,V1)),0.643,2.4,0.35,3.4,'rect')
    s.win(((U1,V0),(U1,V1)),0.786,2.4,0.35,3.4,'rect')
    s.win(((U1,V0),(U1,V1)),0.929,2.4,0.35,3.4,'rect')
    s.win(((U1,V0),(U1,V1)),0.071,2.4,4.75,6.35,'rect')
    s.win(((U1,V0),(U1,V1)),0.214,2.4,4.75,6.35,'rect')
    s.win(((U1,V0),(U1,V1)),0.357,2.4,4.75,6.35,'rect')
    s.win(((U1,V0),(U1,V1)),0.5,2.4,4.75,6.35,'rect')
    s.win(((U1,V0),(U1,V1)),0.643,2.4,4.75,6.35,'rect')
    s.win(((U1,V0),(U1,V1)),0.786,2.4,4.75,6.35,'rect')
    s.win(((U1,V0),(U1,V1)),0.929,2.4,4.75,6.35,'rect')
    s.win(((U1,V1),(U0,V1)),0.25,2.4,0.35,3.4,'rect')
    s.win(((U1,V1),(U0,V1)),0.75,2.4,0.35,3.4,'rect')
    s.win(((U1,V1),(U0,V1)),0.25,2.4,4.75,6.35,'rect')
    s.win(((U1,V1),(U0,V1)),0.75,2.4,4.75,6.35,'rect')
    # --- materials / refinement: foundation, cornice, dormers, chimneys ---
    s.band(U0,U1,V0,V1,0,0.55,mat='trim',off=0.05)  # foundation/water table
    s.band(U0,U1,V0,V1,EAVE-0.32,EAVE,mat='trim',off=0.10)  # cornice/eave band
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave 7.8m/total 8.6m from stories+photo proportion; Overture height None noted.', photo_credit="NRHP nomination Photos PDF")
if __name__ == "__main__":
    res = write_model(SPEC, build().B.g, HERE, "candidate",
                      extras={"nrhpRef": REF, "overtureBuildingId": GERS,
                               "anchorLonLat": [ANCHOR[0], ANCHOR[1]],
                               "anchorMethod": "footprint vertex-mean (Overture 2026-12-16.0 WA cache)",
                               "overtureRelease": "2026-12-16.0"})
    print(REF, res)
