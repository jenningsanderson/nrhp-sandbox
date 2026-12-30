#!/usr/bin/env python3
"""Grandview High School (87000058) — manual bespoke sculpt, Yakima County, Washington.
Evidence (S7+photos): Grandview HS brick WPA 1937, 2st hip, regular classroom fenestration, central entry.
Footprint: Overture 2026-12-16.0 GERS 07808a84-66dc-4a86-b178-c12385a7ed7f, 62.7 x 58.6 m in local u/v frame
(u at 0.0 deg from east), area 2607.2 m2, rectangularity 0.71; sculpt
origin = footprint ring vertex-mean anchor (-119.9149393, 46.2552446), never NRHP point.
Footprint bounds lock plan/orientation/scale; form/features from nomination.
Clean standalone: `python sculpt.py` writes candidate.gltf beside this script.
No generator, no stage parameter, no photo textures."""
import json, math, struct, sys
from pathlib import Path
REF = "87000058"; NAME = 'Grandview High School'; GERS = "07808a84-66dc-4a86-b178-c12385a7ed7f"
ANGLE = 0.0; EAVE = 8.0; TOTAL = 8.7
WALL = [0.55, 0.34, 0.27, 1]; ROOF = [0.32, 0.3, 0.29, 1]; ACCENT = [0.18, 0.22, 0.26, 1]; TEXTURE = "brick"
ANCHOR = (-119.9149393, 46.2552446)
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import UVSculptor, uv_transform, ModelSpec, write_model
import footprints
FOOTPRINTS=[
 {'gersId':'07808a84-66dc-4a86-b178-c12385a7ed7f','version':4,
  'outline':[[-119.9150502,46.2554832],[-119.9153555,46.2554831],[-119.9153554,46.2552185],[-119.9153123,46.2552185],[-119.9153122,46.2549909],[-119.9151935,46.2549909],[-119.9151935,46.2550218],[-119.9146606,46.2550219],[-119.9146606,46.2549866],[-119.9145408,46.2549866],[-119.9145409,46.255203],[-119.9148149,46.255203],[-119.914815,46.2553645],[-119.9146798,46.2553645],[-119.9146798,46.2555167],[-119.9148463,46.2555167],[-119.9148463,46.2554165],[-119.9150502,46.2554165],[-119.9150502,46.2554832]]},
]
footprints.use(FOOTPRINTS)

def footprint_pts():
    """Outline in metres from the mean of its points."""
    return footprints.metres()

PTS = footprint_pts()
T, _th = uv_transform(ANGLE)
_U = (math.cos(_th), math.sin(_th)); _V = (-math.sin(_th), math.cos(_th))
U0, U1 = -24.19, 22.83; V0, V1 = -19.74, 21.28   # footprint bounds in u/v (m)

def build():
    s = UVSculptor(PTS, T, _th)
    # --- massing: footprint-locked main block + roof form (S7/photo) ---
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.box(U0+0*(U1-U0),U0+1*(U1-U0),V0+0*(V1-V0),V0+1*(V1-V0),EAVE-0.12,EAVE+0.30,mat='roof')  # flat roof/parapet
    # --- identity: openings / porch / tower from nomination + photo ---
    s.win(((U0,V0),(U1,V0)),0.056,0.95,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.167,0.95,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.278,0.95,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.389,0.95,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.611,0.95,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.722,0.95,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.833,0.95,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.944,0.95,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.056,0.95,4.85,6.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.167,0.95,4.85,6.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.278,0.95,4.85,6.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.389,0.95,4.85,6.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.5,0.95,4.85,6.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.611,0.95,4.85,6.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.722,0.95,4.85,6.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.833,0.95,4.85,6.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.944,0.95,4.85,6.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.5,1.15,0.12,2.45,'door')
    s.steps(((U0,V0),(U1,V0)),0.5,w=2.0,top=0.45,n=3)
    s.win(((U0,V1),(U0,V0)),0.071,0.95,0.85,2.45,'rect')
    s.win(((U0,V1),(U0,V0)),0.214,0.95,0.85,2.45,'rect')
    s.win(((U0,V1),(U0,V0)),0.357,0.95,0.85,2.45,'rect')
    s.win(((U0,V1),(U0,V0)),0.5,0.95,0.85,2.45,'rect')
    s.win(((U0,V1),(U0,V0)),0.643,0.95,0.85,2.45,'rect')
    s.win(((U0,V1),(U0,V0)),0.786,0.95,0.85,2.45,'rect')
    s.win(((U0,V1),(U0,V0)),0.929,0.95,0.85,2.45,'rect')
    s.win(((U0,V1),(U0,V0)),0.071,0.95,4.85,6.45,'rect')
    s.win(((U0,V1),(U0,V0)),0.214,0.95,4.85,6.45,'rect')
    s.win(((U0,V1),(U0,V0)),0.357,0.95,4.85,6.45,'rect')
    s.win(((U0,V1),(U0,V0)),0.5,0.95,4.85,6.45,'rect')
    s.win(((U0,V1),(U0,V0)),0.643,0.95,4.85,6.45,'rect')
    s.win(((U0,V1),(U0,V0)),0.786,0.95,4.85,6.45,'rect')
    s.win(((U0,V1),(U0,V0)),0.929,0.95,4.85,6.45,'rect')
    s.win(((U1,V0),(U1,V1)),0.071,0.95,0.85,2.45,'rect')
    s.win(((U1,V0),(U1,V1)),0.214,0.95,0.85,2.45,'rect')
    s.win(((U1,V0),(U1,V1)),0.357,0.95,0.85,2.45,'rect')
    s.win(((U1,V0),(U1,V1)),0.5,0.95,0.85,2.45,'rect')
    s.win(((U1,V0),(U1,V1)),0.643,0.95,0.85,2.45,'rect')
    s.win(((U1,V0),(U1,V1)),0.786,0.95,0.85,2.45,'rect')
    s.win(((U1,V0),(U1,V1)),0.929,0.95,0.85,2.45,'rect')
    s.win(((U1,V0),(U1,V1)),0.071,0.95,4.85,6.45,'rect')
    s.win(((U1,V0),(U1,V1)),0.214,0.95,4.85,6.45,'rect')
    s.win(((U1,V0),(U1,V1)),0.357,0.95,4.85,6.45,'rect')
    s.win(((U1,V0),(U1,V1)),0.5,0.95,4.85,6.45,'rect')
    s.win(((U1,V0),(U1,V1)),0.643,0.95,4.85,6.45,'rect')
    s.win(((U1,V0),(U1,V1)),0.786,0.95,4.85,6.45,'rect')
    s.win(((U1,V0),(U1,V1)),0.929,0.95,4.85,6.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.062,0.95,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.188,0.95,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.312,0.95,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.438,0.95,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.562,0.95,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.688,0.95,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.812,0.95,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.938,0.95,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.062,0.95,4.85,6.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.188,0.95,4.85,6.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.312,0.95,4.85,6.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.438,0.95,4.85,6.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.562,0.95,4.85,6.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.688,0.95,4.85,6.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.812,0.95,4.85,6.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.938,0.95,4.85,6.45,'rect')
    # --- materials / refinement: foundation, cornice, dormers, chimneys ---
    s.band(U0,U1,V0,V1,0,0.55,mat='trim',off=0.05)  # foundation/water table
    s.band(U0,U1,V0,V1,EAVE-0.32,EAVE,mat='trim',off=0.10)  # cornice/eave band
    s.band(U0,U1,V0,V1,4.0,4.18,mat='trim',off=0.04)  # story belt
    s.chimney(U0+(U1-U0)*0.72,(V0+V1)/2,TOTAL-1.6,TOTAL+0.85,w=0.78)
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave 8.0m/total 8.7m from stories+photo proportion; Overture height 5.386189937591553 noted.', photo_credit="NRHP nomination Photos PDF")
if __name__ == "__main__":
    res = write_model(SPEC, build().B.g, HERE, "candidate",
                      extras={"nrhpRef": REF, "overtureBuildingId": GERS,
                               "anchorLonLat": [ANCHOR[0], ANCHOR[1]],
                               "anchorMethod": "footprint vertex-mean (Overture 2026-12-16.0 WA cache)",
                               "overtureRelease": "2026-12-16.0"})
    print(REF, res)
