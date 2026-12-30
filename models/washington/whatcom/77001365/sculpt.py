#!/usr/bin/env python3
"""Old Main, Western Washington State College (77001365) — manual bespoke sculpt, Whatcom County, Washington.
Evidence (S7+photos): Old Main brick/sandstone hip roofs round-arch upper windows; complex/campus matched building.
Footprint: Overture 2026-12-16.0 GERS 149fedfb-93bc-4140-a554-79f3ab454549, 136.9 x 55.0 m in local u/v frame
(u at 45.4 deg from east), area 3988.7 m2, rectangularity 0.53; sculpt
origin = footprint ring vertex-mean anchor (-122.48402, 48.7380186), never NRHP point.
Footprint bounds lock plan/orientation/scale; form/features from nomination.
Clean standalone: `python sculpt.py` writes candidate.gltf beside this script.
No generator, no stage parameter, no photo textures."""
import json, math, struct, sys
from pathlib import Path
REF = "77001365"; NAME = 'Old Main, Western Washington State College'; GERS = "149fedfb-93bc-4140-a554-79f3ab454549"
ANGLE = 45.4; EAVE = 12.0; TOTAL = 15.5
WALL = [0.55, 0.34, 0.27, 1]; ROOF = [0.32, 0.3, 0.29, 1]; ACCENT = [0.18, 0.22, 0.26, 1]; TEXTURE = "brick"
ANCHOR = (-122.48402, 48.7380186)
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import UVSculptor, uv_transform, ModelSpec, write_model
import footprints
FOOTPRINTS=[
 {'gersId':'149fedfb-93bc-4140-a554-79f3ab454549','version':2,
  'outline':[[-122.4847021,48.7377567],[-122.4846542,48.7377257],[-122.4847233,48.7376792],[-122.4845018,48.7375362],[-122.48459,48.7374792],[-122.4843576,48.7373327],[-122.4843121,48.7373634],[-122.484007,48.7375688],[-122.4841766,48.7376784],[-122.4841964,48.737665],[-122.4842497,48.7376995],[-122.4840994,48.7378006],[-122.4840491,48.7377681],[-122.4839466,48.7378371],[-122.4839735,48.7378545],[-122.483612,48.7380977],[-122.4836743,48.738138],[-122.4835558,48.7382176],[-122.4834052,48.7383191],[-122.4834745,48.7383636],[-122.4834391,48.7383876],[-122.4834232,48.7384269],[-122.4834403,48.7384658],[-122.4834821,48.7384934],[-122.4835443,48.7385035],[-122.4836065,48.7384901],[-122.4836387,48.7384692],[-122.4836808,48.7384962],[-122.4839024,48.7383472],[-122.4837981,48.7382801],[-122.4837596,48.7382549],[-122.4837785,48.7382417],[-122.4838026,48.7382255],[-122.4838179,48.7382157],[-122.483864,48.7382456],[-122.4839677,48.7381757],[-122.4839411,48.7381585],[-122.4840616,48.7380771],[-122.4841856,48.7379939],[-122.4842154,48.7380132],[-122.4843213,48.7379419],[-122.4842702,48.7379088],[-122.4842813,48.7379004],[-122.4843133,48.7378768],[-122.4843337,48.7378619],[-122.4844808,48.737958],[-122.4846951,48.7378142],[-122.4846551,48.7377884],[-122.4847021,48.7377567]]},
]
footprints.use(FOOTPRINTS)

def footprint_pts():
    """Outline in metres from the mean of its points."""
    return footprints.metres()

PTS = footprint_pts()
T, _th = uv_transform(ANGLE)
_U = (math.cos(_th), math.sin(_th)); _V = (-math.sin(_th), math.cos(_th))
U0, U1 = -47.87, 41.13; V0, V1 = -30.13, 13.89   # footprint bounds in u/v (m)

def build():
    s = UVSculptor(PTS, T, _th)
    # --- massing: footprint-locked main block + roof form (S7/photo) ---
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_hip(U0+0*(U1-U0),U0+1*(U1-U0),V0+0*(V1-V0),V0+1*(V1-V0),EAVE,TOTAL,inset=2.6,over=0.35)
    # --- identity: openings / porch / tower from nomination + photo ---
    s.win(((U0,V0),(U1,V0)),0.045,0.95,0.85,2.45,'arch')
    s.win(((U0,V0),(U1,V0)),0.136,0.95,0.85,2.45,'arch')
    s.win(((U0,V0),(U1,V0)),0.227,0.95,0.85,2.45,'arch')
    s.win(((U0,V0),(U1,V0)),0.318,0.95,0.85,2.45,'arch')
    s.win(((U0,V0),(U1,V0)),0.409,0.95,0.85,2.45,'arch')
    s.win(((U0,V0),(U1,V0)),0.591,0.95,0.85,2.45,'arch')
    s.win(((U0,V0),(U1,V0)),0.682,0.95,0.85,2.45,'arch')
    s.win(((U0,V0),(U1,V0)),0.773,0.95,0.85,2.45,'arch')
    s.win(((U0,V0),(U1,V0)),0.864,0.95,0.85,2.45,'arch')
    s.win(((U0,V0),(U1,V0)),0.955,0.95,0.85,2.45,'arch')
    s.win(((U0,V0),(U1,V0)),0.045,0.95,4.85,6.45,'arch')
    s.win(((U0,V0),(U1,V0)),0.136,0.95,4.85,6.45,'arch')
    s.win(((U0,V0),(U1,V0)),0.227,0.95,4.85,6.45,'arch')
    s.win(((U0,V0),(U1,V0)),0.318,0.95,4.85,6.45,'arch')
    s.win(((U0,V0),(U1,V0)),0.409,0.95,4.85,6.45,'arch')
    s.win(((U0,V0),(U1,V0)),0.5,0.95,4.85,6.45,'arch')
    s.win(((U0,V0),(U1,V0)),0.591,0.95,4.85,6.45,'arch')
    s.win(((U0,V0),(U1,V0)),0.682,0.95,4.85,6.45,'arch')
    s.win(((U0,V0),(U1,V0)),0.773,0.95,4.85,6.45,'arch')
    s.win(((U0,V0),(U1,V0)),0.864,0.95,4.85,6.45,'arch')
    s.win(((U0,V0),(U1,V0)),0.955,0.95,4.85,6.45,'arch')
    s.win(((U0,V0),(U1,V0)),0.045,0.95,8.85,10.45,'arch')
    s.win(((U0,V0),(U1,V0)),0.136,0.95,8.85,10.45,'arch')
    s.win(((U0,V0),(U1,V0)),0.227,0.95,8.85,10.45,'arch')
    s.win(((U0,V0),(U1,V0)),0.318,0.95,8.85,10.45,'arch')
    s.win(((U0,V0),(U1,V0)),0.409,0.95,8.85,10.45,'arch')
    s.win(((U0,V0),(U1,V0)),0.5,0.95,8.85,10.45,'arch')
    s.win(((U0,V0),(U1,V0)),0.591,0.95,8.85,10.45,'arch')
    s.win(((U0,V0),(U1,V0)),0.682,0.95,8.85,10.45,'arch')
    s.win(((U0,V0),(U1,V0)),0.773,0.95,8.85,10.45,'arch')
    s.win(((U0,V0),(U1,V0)),0.864,0.95,8.85,10.45,'arch')
    s.win(((U0,V0),(U1,V0)),0.955,0.95,8.85,10.45,'arch')
    s.win(((U0,V0),(U1,V0)),0.5,1.15,0.12,2.45,'door')
    s.steps(((U0,V0),(U1,V0)),0.5,w=2.0,top=0.45,n=3)
    s.win(((U0,V1),(U0,V0)),0.1,0.95,0.85,2.45,'arch')
    s.win(((U0,V1),(U0,V0)),0.3,0.95,0.85,2.45,'arch')
    s.win(((U0,V1),(U0,V0)),0.5,0.95,0.85,2.45,'arch')
    s.win(((U0,V1),(U0,V0)),0.7,0.95,0.85,2.45,'arch')
    s.win(((U0,V1),(U0,V0)),0.9,0.95,0.85,2.45,'arch')
    s.win(((U0,V1),(U0,V0)),0.1,0.95,4.85,6.45,'arch')
    s.win(((U0,V1),(U0,V0)),0.3,0.95,4.85,6.45,'arch')
    s.win(((U0,V1),(U0,V0)),0.5,0.95,4.85,6.45,'arch')
    s.win(((U0,V1),(U0,V0)),0.7,0.95,4.85,6.45,'arch')
    s.win(((U0,V1),(U0,V0)),0.9,0.95,4.85,6.45,'arch')
    s.win(((U0,V1),(U0,V0)),0.1,0.95,8.85,10.45,'arch')
    s.win(((U0,V1),(U0,V0)),0.3,0.95,8.85,10.45,'arch')
    s.win(((U0,V1),(U0,V0)),0.5,0.95,8.85,10.45,'arch')
    s.win(((U0,V1),(U0,V0)),0.7,0.95,8.85,10.45,'arch')
    s.win(((U0,V1),(U0,V0)),0.9,0.95,8.85,10.45,'arch')
    s.win(((U1,V0),(U1,V1)),0.1,0.95,0.85,2.45,'arch')
    s.win(((U1,V0),(U1,V1)),0.3,0.95,0.85,2.45,'arch')
    s.win(((U1,V0),(U1,V1)),0.5,0.95,0.85,2.45,'arch')
    s.win(((U1,V0),(U1,V1)),0.7,0.95,0.85,2.45,'arch')
    s.win(((U1,V0),(U1,V1)),0.9,0.95,0.85,2.45,'arch')
    s.win(((U1,V0),(U1,V1)),0.1,0.95,4.85,6.45,'arch')
    s.win(((U1,V0),(U1,V1)),0.3,0.95,4.85,6.45,'arch')
    s.win(((U1,V0),(U1,V1)),0.5,0.95,4.85,6.45,'arch')
    s.win(((U1,V0),(U1,V1)),0.7,0.95,4.85,6.45,'arch')
    s.win(((U1,V0),(U1,V1)),0.9,0.95,4.85,6.45,'arch')
    s.win(((U1,V0),(U1,V1)),0.1,0.95,8.85,10.45,'arch')
    s.win(((U1,V0),(U1,V1)),0.3,0.95,8.85,10.45,'arch')
    s.win(((U1,V0),(U1,V1)),0.5,0.95,8.85,10.45,'arch')
    s.win(((U1,V0),(U1,V1)),0.7,0.95,8.85,10.45,'arch')
    s.win(((U1,V0),(U1,V1)),0.9,0.95,8.85,10.45,'arch')
    s.win(((U1,V1),(U0,V1)),0.05,0.95,0.85,2.45,'arch')
    s.win(((U1,V1),(U0,V1)),0.15,0.95,0.85,2.45,'arch')
    s.win(((U1,V1),(U0,V1)),0.25,0.95,0.85,2.45,'arch')
    s.win(((U1,V1),(U0,V1)),0.35,0.95,0.85,2.45,'arch')
    s.win(((U1,V1),(U0,V1)),0.45,0.95,0.85,2.45,'arch')
    s.win(((U1,V1),(U0,V1)),0.55,0.95,0.85,2.45,'arch')
    s.win(((U1,V1),(U0,V1)),0.65,0.95,0.85,2.45,'arch')
    s.win(((U1,V1),(U0,V1)),0.75,0.95,0.85,2.45,'arch')
    s.win(((U1,V1),(U0,V1)),0.85,0.95,0.85,2.45,'arch')
    s.win(((U1,V1),(U0,V1)),0.95,0.95,0.85,2.45,'arch')
    s.win(((U1,V1),(U0,V1)),0.05,0.95,4.85,6.45,'arch')
    s.win(((U1,V1),(U0,V1)),0.15,0.95,4.85,6.45,'arch')
    s.win(((U1,V1),(U0,V1)),0.25,0.95,4.85,6.45,'arch')
    s.win(((U1,V1),(U0,V1)),0.35,0.95,4.85,6.45,'arch')
    s.win(((U1,V1),(U0,V1)),0.45,0.95,4.85,6.45,'arch')
    s.win(((U1,V1),(U0,V1)),0.55,0.95,4.85,6.45,'arch')
    s.win(((U1,V1),(U0,V1)),0.65,0.95,4.85,6.45,'arch')
    s.win(((U1,V1),(U0,V1)),0.75,0.95,4.85,6.45,'arch')
    s.win(((U1,V1),(U0,V1)),0.85,0.95,4.85,6.45,'arch')
    s.win(((U1,V1),(U0,V1)),0.95,0.95,4.85,6.45,'arch')
    s.win(((U1,V1),(U0,V1)),0.05,0.95,8.85,10.45,'arch')
    s.win(((U1,V1),(U0,V1)),0.15,0.95,8.85,10.45,'arch')
    s.win(((U1,V1),(U0,V1)),0.25,0.95,8.85,10.45,'arch')
    s.win(((U1,V1),(U0,V1)),0.35,0.95,8.85,10.45,'arch')
    s.win(((U1,V1),(U0,V1)),0.45,0.95,8.85,10.45,'arch')
    s.win(((U1,V1),(U0,V1)),0.55,0.95,8.85,10.45,'arch')
    s.win(((U1,V1),(U0,V1)),0.65,0.95,8.85,10.45,'arch')
    s.win(((U1,V1),(U0,V1)),0.75,0.95,8.85,10.45,'arch')
    s.win(((U1,V1),(U0,V1)),0.85,0.95,8.85,10.45,'arch')
    s.win(((U1,V1),(U0,V1)),0.95,0.95,8.85,10.45,'arch')
    # --- materials / refinement: foundation, cornice, dormers, chimneys ---
    s.band(U0,U1,V0,V1,0,0.55,mat='trim',off=0.05)  # foundation/water table
    s.band(U0,U1,V0,V1,EAVE-0.32,EAVE,mat='trim',off=0.10)  # cornice/eave band
    s.band(U0,U1,V0,V1,4.0,4.18,mat='trim',off=0.04)  # story belt
    s.chimney(U0+(U1-U0)*0.3,(V0+V1)/2,TOTAL-1.6,TOTAL+0.85,w=0.78)
    s.chimney(U0+(U1-U0)*0.57,(V0+V1)/2,TOTAL-1.6,TOTAL+0.85,w=0.78)
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave 12.0m/total 15.5m from stories+photo proportion; Overture height 13.744685173034668 noted.', photo_credit="NRHP nomination Photos PDF")
if __name__ == "__main__":
    res = write_model(SPEC, build().B.g, HERE, "candidate",
                      extras={"nrhpRef": REF, "overtureBuildingId": GERS,
                               "anchorLonLat": [ANCHOR[0], ANCHOR[1]],
                               "anchorMethod": "footprint vertex-mean (Overture 2026-12-16.0 WA cache)",
                               "overtureRelease": "2026-12-16.0"})
    print(REF, res)
