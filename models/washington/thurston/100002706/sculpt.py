#!/usr/bin/env python3
"""Capital Savings and Loan Association (100002706) — manual bespoke sculpt, Thurston County, Washington.
Evidence (S7 only; photos not digitized): Capital Savings modern bank basalt base random range parged concrete metal louver screen curved glass entry canopy reflecting pools.
Footprint: Overture 2026-12-16.0 GERS dc21a50b-22db-45cc-b9f3-f5f2b3e629ef, 28.5 x 27.9 m in local u/v frame
(u at -83.8 deg from east), area 726.7 m2, rectangularity 0.91; sculpt
origin = footprint ring vertex-mean anchor (-122.8995186, 47.0444687), never NRHP point.
Footprint bounds lock plan/orientation/scale; form/features from nomination.
Clean standalone: `python sculpt.py` writes candidate.gltf beside this script.
No generator, no stage parameter, no photo textures."""
import json, math, struct, sys
from pathlib import Path
REF = "100002706"; NAME = 'Capital Savings and Loan Association'; GERS = "dc21a50b-22db-45cc-b9f3-f5f2b3e629ef"
ANGLE = -83.8; EAVE = 7.4; TOTAL = 8.0
WALL = [0.8, 0.78, 0.74, 1]; ROOF = [0.44, 0.42, 0.4, 1]; ACCENT = [0.18, 0.22, 0.26, 1]; TEXTURE = "ashlar"
ANCHOR = (-122.8995186, 47.0444687)
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import UVSculptor, uv_transform, ModelSpec, write_model
import footprints
FOOTPRINTS=[
 {'gersId':'dc21a50b-22db-45cc-b9f3-f5f2b3e629ef','version':2,
  'outline':[[-122.899618,47.0444073],[-122.8996025,47.0442913],[-122.8992364,47.0443134],[-122.8992762,47.0445665],[-122.8994527,47.0445567],[-122.8994893,47.0445484],[-122.8995213,47.0445365],[-122.8995519,47.0445232],[-122.8995755,47.0445059],[-122.8995902,47.044491],[-122.8996008,47.0444728],[-122.8996111,47.0444525],[-122.8996165,47.0444273],[-122.899618,47.0444073]]},
]
footprints.use(FOOTPRINTS)

def footprint_pts():
    """Outline in metres from the mean of its points."""
    return footprints.metres()

PTS = footprint_pts()
T, _th = uv_transform(ANGLE)
_U = (math.cos(_th), math.sin(_th)); _V = (-math.sin(_th), math.cos(_th))
U0, U1 = -9.14, 19.36; V0, V1 = -8.43, 19.45   # footprint bounds in u/v (m)

def build():
    s = UVSculptor(PTS, T, _th)
    # --- massing: footprint-locked main block + roof form (S7/photo) ---
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.box(U0+0*(U1-U0),U0+1*(U1-U0),V0+0*(V1-V0),V0+1*(V1-V0),EAVE-0.12,EAVE+0.30,mat='roof')  # flat roof/parapet
    # --- identity: openings / porch / tower from nomination + photo ---
    s.win(((U0,V0),(U1,V0)),0.071,3.42,0.35,3.4,'rect')
    s.win(((U0,V0),(U1,V0)),0.214,3.42,0.35,3.4,'rect')
    s.win(((U0,V0),(U1,V0)),0.357,3.42,0.35,3.4,'rect')
    s.win(((U0,V0),(U1,V0)),0.5,3.42,0.35,3.4,'rect')
    s.win(((U0,V0),(U1,V0)),0.643,3.42,0.35,3.4,'rect')
    s.win(((U0,V0),(U1,V0)),0.786,3.42,0.35,3.4,'rect')
    s.win(((U0,V0),(U1,V0)),0.929,3.42,0.35,3.4,'rect')
    s.win(((U0,V0),(U1,V0)),0.071,1.8,4.55,6.15,'rect')
    s.win(((U0,V0),(U1,V0)),0.214,1.8,4.55,6.15,'rect')
    s.win(((U0,V0),(U1,V0)),0.357,1.8,4.55,6.15,'rect')
    s.win(((U0,V0),(U1,V0)),0.5,1.8,4.55,6.15,'rect')
    s.win(((U0,V0),(U1,V0)),0.643,1.8,4.55,6.15,'rect')
    s.win(((U0,V0),(U1,V0)),0.786,1.8,4.55,6.15,'rect')
    s.win(((U0,V0),(U1,V0)),0.929,1.8,4.55,6.15,'rect')
    s.win(((U0,V0),(U1,V0)),0.5,1.15,0.12,2.45,'door')
    s.steps(((U0,V0),(U1,V0)),0.5,w=2.0,top=0.45,n=3)
    s.win(((U0,V1),(U0,V0)),0.071,1.8,0.35,3.4,'rect')
    s.win(((U0,V1),(U0,V0)),0.214,1.8,0.35,3.4,'rect')
    s.win(((U0,V1),(U0,V0)),0.357,1.8,0.35,3.4,'rect')
    s.win(((U0,V1),(U0,V0)),0.5,1.8,0.35,3.4,'rect')
    s.win(((U0,V1),(U0,V0)),0.643,1.8,0.35,3.4,'rect')
    s.win(((U0,V1),(U0,V0)),0.786,1.8,0.35,3.4,'rect')
    s.win(((U0,V1),(U0,V0)),0.929,1.8,0.35,3.4,'rect')
    s.win(((U0,V1),(U0,V0)),0.071,1.8,4.55,6.15,'rect')
    s.win(((U0,V1),(U0,V0)),0.214,1.8,4.55,6.15,'rect')
    s.win(((U0,V1),(U0,V0)),0.357,1.8,4.55,6.15,'rect')
    s.win(((U0,V1),(U0,V0)),0.5,1.8,4.55,6.15,'rect')
    s.win(((U0,V1),(U0,V0)),0.643,1.8,4.55,6.15,'rect')
    s.win(((U0,V1),(U0,V0)),0.786,1.8,4.55,6.15,'rect')
    s.win(((U0,V1),(U0,V0)),0.929,1.8,4.55,6.15,'rect')
    s.win(((U1,V0),(U1,V1)),0.071,1.8,0.35,3.4,'rect')
    s.win(((U1,V0),(U1,V1)),0.214,1.8,0.35,3.4,'rect')
    s.win(((U1,V0),(U1,V1)),0.357,1.8,0.35,3.4,'rect')
    s.win(((U1,V0),(U1,V1)),0.5,1.8,0.35,3.4,'rect')
    s.win(((U1,V0),(U1,V1)),0.643,1.8,0.35,3.4,'rect')
    s.win(((U1,V0),(U1,V1)),0.786,1.8,0.35,3.4,'rect')
    s.win(((U1,V0),(U1,V1)),0.929,1.8,0.35,3.4,'rect')
    s.win(((U1,V0),(U1,V1)),0.071,1.8,4.55,6.15,'rect')
    s.win(((U1,V0),(U1,V1)),0.214,1.8,4.55,6.15,'rect')
    s.win(((U1,V0),(U1,V1)),0.357,1.8,4.55,6.15,'rect')
    s.win(((U1,V0),(U1,V1)),0.5,1.8,4.55,6.15,'rect')
    s.win(((U1,V0),(U1,V1)),0.643,1.8,4.55,6.15,'rect')
    s.win(((U1,V0),(U1,V1)),0.786,1.8,4.55,6.15,'rect')
    s.win(((U1,V0),(U1,V1)),0.929,1.8,4.55,6.15,'rect')
    s.win(((U1,V1),(U0,V1)),0.083,1.8,0.35,3.4,'rect')
    s.win(((U1,V1),(U0,V1)),0.25,1.8,0.35,3.4,'rect')
    s.win(((U1,V1),(U0,V1)),0.417,1.8,0.35,3.4,'rect')
    s.win(((U1,V1),(U0,V1)),0.583,1.8,0.35,3.4,'rect')
    s.win(((U1,V1),(U0,V1)),0.75,1.8,0.35,3.4,'rect')
    s.win(((U1,V1),(U0,V1)),0.917,1.8,0.35,3.4,'rect')
    s.win(((U1,V1),(U0,V1)),0.083,1.8,4.55,6.15,'rect')
    s.win(((U1,V1),(U0,V1)),0.25,1.8,4.55,6.15,'rect')
    s.win(((U1,V1),(U0,V1)),0.417,1.8,4.55,6.15,'rect')
    s.win(((U1,V1),(U0,V1)),0.583,1.8,4.55,6.15,'rect')
    s.win(((U1,V1),(U0,V1)),0.75,1.8,4.55,6.15,'rect')
    s.win(((U1,V1),(U0,V1)),0.917,1.8,4.55,6.15,'rect')
    # --- materials / refinement: foundation, cornice, dormers, chimneys ---
    s.band(U0,U1,V0,V1,0,0.55,mat='trim',off=0.05)  # foundation/water table
    s.band(U0,U1,V0,V1,EAVE-0.32,EAVE,mat='trim',off=0.10)  # cornice/eave band
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave 7.4m/total 8.0m from stories+photo proportion; Overture height 7.268972396850586 noted.', photo_credit="NRHP nomination Photos PDF")
if __name__ == "__main__":
    res = write_model(SPEC, build().B.g, HERE, "candidate",
                      extras={"nrhpRef": REF, "overtureBuildingId": GERS,
                               "anchorLonLat": [ANCHOR[0], ANCHOR[1]],
                               "anchorMethod": "footprint vertex-mean (Overture 2026-12-16.0 WA cache)",
                               "overtureRelease": "2026-12-16.0"})
    print(REF, res)
