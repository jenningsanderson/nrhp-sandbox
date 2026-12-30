#!/usr/bin/env python3
"""Black, Alfred L., House (80004012) — manual bespoke sculpt, Whatcom County, Washington.
Evidence (S7+photos): Black 2.5st Queen Anne/Romanesque sandstone 1st clapboard upper light green 3st turret SW conical cross-gable.
Footprint: Overture 2026-12-16.0 GERS d67c3bc1-a9ed-47ea-9df4-5b285952faf3, 23.7 x 24.1 m in local u/v frame
(u at 50.8 deg from east), area 456.9 m2, rectangularity 0.8; sculpt
origin = footprint ring vertex-mean anchor (-122.4949949, 48.7352194), never NRHP point.
Footprint bounds lock plan/orientation/scale; form/features from nomination.
Clean standalone: `python sculpt.py` writes candidate.gltf beside this script.
No generator, no stage parameter, no photo textures."""
import json, math, struct, sys
from pathlib import Path
REF = "80004012"; NAME = 'Black, Alfred L., House'; GERS = "d67c3bc1-a9ed-47ea-9df4-5b285952faf3"
ANGLE = 50.8; EAVE = 7.4; TOTAL = 10.8
WALL = [0.72, 0.66, 0.56, 1]; ROOF = [0.38, 0.34, 0.3, 1]; ACCENT = [0.18, 0.22, 0.26, 1]; TEXTURE = "ashlar"
ANCHOR = (-122.4949949, 48.7352194)
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import UVSculptor, uv_transform, ModelSpec, write_model
import footprints
FOOTPRINTS=[
 {'gersId':'d67c3bc1-a9ed-47ea-9df4-5b285952faf3','version':2,
  'outline':[[-122.4950463,48.7352578],[-122.4950808,48.7352303],[-122.4951011,48.7352264],[-122.4951373,48.735196],[-122.4951302,48.7351547],[-122.4950851,48.7351309],[-122.4950547,48.7351331],[-122.4950429,48.7351427],[-122.4950136,48.7351271],[-122.4950245,48.7351181],[-122.494939,48.7350725],[-122.4947609,48.7352176],[-122.4948293,48.7352541],[-122.4948186,48.7352628],[-122.4948866,48.7352993],[-122.4948995,48.7352889],[-122.4949611,48.7353221],[-122.4949655,48.7353185],[-122.4950216,48.7353491],[-122.4950997,48.7352869],[-122.4950463,48.7352578]]},
]
footprints.use(FOOTPRINTS)

def footprint_pts():
    """Outline in metres from the mean of its points."""
    return footprints.metres()

PTS = footprint_pts()
T, _th = uv_transform(ANGLE)
_U = (math.cos(_th), math.sin(_th)); _V = (-math.sin(_th), math.cos(_th))
U0, U1 = -11.82, 11.89; V0, V1 = -13.45, 10.67   # footprint bounds in u/v (m)

def build():
    s = UVSculptor(PTS, T, _th)
    # --- massing: footprint-locked main block + roof form (S7/photo) ---
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_gable(U0+0*(U1-U0),U0+1*(U1-U0),V0+0*(V1-V0),V0+1*(V1-V0),EAVE,TOTAL,axis='u',over=0.35)
    s.roof_gable(U0+(U1-U0)*0.28,U0+(U1-U0)*0.72,V0,V1,EAVE,TOTAL-0.25,axis='v',over=0.35)  # cross gable
    # --- identity: openings / porch / tower from nomination + photo ---
    s.win(((U0,V0),(U1,V0)),0.125,0.95,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.875,0.95,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.125,0.95,3.81,5.41,'rect')
    s.win(((U0,V0),(U1,V0)),0.375,0.95,3.81,5.41,'rect')
    s.win(((U0,V0),(U1,V0)),0.625,0.95,3.81,5.41,'rect')
    s.win(((U0,V0),(U1,V0)),0.875,0.95,3.81,5.41,'rect')
    s.win(((U0,V0),(U1,V0)),0.5,1.15,0.12,2.45,'door')
    s.steps(((U0,V0),(U1,V0)),0.5,w=2.0,top=0.45,n=3)
    s.win(((U0,V1),(U0,V0)),0.125,0.95,0.85,2.45,'rect')
    s.win(((U0,V1),(U0,V0)),0.375,0.95,0.85,2.45,'rect')
    s.win(((U0,V1),(U0,V0)),0.625,0.95,0.85,2.45,'rect')
    s.win(((U0,V1),(U0,V0)),0.875,0.95,0.85,2.45,'rect')
    s.win(((U0,V1),(U0,V0)),0.125,0.95,3.81,5.41,'rect')
    s.win(((U0,V1),(U0,V0)),0.375,0.95,3.81,5.41,'rect')
    s.win(((U0,V1),(U0,V0)),0.625,0.95,3.81,5.41,'rect')
    s.win(((U0,V1),(U0,V0)),0.875,0.95,3.81,5.41,'rect')
    s.win(((U1,V0),(U1,V1)),0.125,0.95,0.85,2.45,'rect')
    s.win(((U1,V0),(U1,V1)),0.375,0.95,0.85,2.45,'rect')
    s.win(((U1,V0),(U1,V1)),0.625,0.95,0.85,2.45,'rect')
    s.win(((U1,V0),(U1,V1)),0.875,0.95,0.85,2.45,'rect')
    s.win(((U1,V0),(U1,V1)),0.125,0.95,3.81,5.41,'rect')
    s.win(((U1,V0),(U1,V1)),0.375,0.95,3.81,5.41,'rect')
    s.win(((U1,V0),(U1,V1)),0.625,0.95,3.81,5.41,'rect')
    s.win(((U1,V0),(U1,V1)),0.875,0.95,3.81,5.41,'rect')
    s.win(((U1,V1),(U0,V1)),0.167,0.95,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.5,0.95,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.833,0.95,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.167,0.95,3.81,5.41,'rect')
    s.win(((U1,V1),(U0,V1)),0.5,0.95,3.81,5.41,'rect')
    s.win(((U1,V1),(U0,V1)),0.833,0.95,3.81,5.41,'rect')
    _tc=(U0+0.9,V0+0.9)  # tower centre (uv)
    s.cyl(_tc[0],_tc[1],1.45,0,9.799999999999999,mat='wall',seg=14)  # round tower/turret
    s.cone(_tc[0],_tc[1],1.75,9.799999999999999,11.6,mat='roof',seg=14)  # conical tower roof
    s.win(((U0,V0),(U1,V0)), 0.08, 0.7, 5.2, 6.7, 'rect')  # tower window
    # --- materials / refinement: foundation, cornice, dormers, chimneys ---
    s.band(U0,U1,V0,V1,0,0.55,mat='trim',off=0.05)  # foundation/water table
    s.band(U0,U1,V0,V1,EAVE-0.32,EAVE,mat='trim',off=0.10)  # cornice/eave band
    s.band(U0,U1,V0,V1,2.96,3.14,mat='trim',off=0.04)  # story belt
    s.chimney(U0+(U1-U0)*0.72,(V0+V1)/2,TOTAL-1.6,TOTAL+0.85,w=0.78)
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave 7.4m/total 10.8m from stories+photo proportion; Overture height 7.144037246704102 noted.', photo_credit="NRHP nomination Photos PDF")
if __name__ == "__main__":
    res = write_model(SPEC, build().B.g, HERE, "candidate",
                      extras={"nrhpRef": REF, "overtureBuildingId": GERS,
                               "anchorLonLat": [ANCHOR[0], ANCHOR[1]],
                               "anchorMethod": "footprint vertex-mean (Overture 2026-12-16.0 WA cache)",
                               "overtureRelease": "2026-12-16.0"})
    print(REF, res)
